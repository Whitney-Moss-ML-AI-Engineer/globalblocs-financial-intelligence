const { app, BrowserWindow, ipcMain } = require("electron");
const path = require("node:path");
const { spawn } = require("node:child_process");
const http = require("node:http");

let win;
let backend;
const dev = !app.isPackaged;
const api = process.env.GB_API_URL || "http://127.0.0.1:8765";
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

function checkHealth() {
  return new Promise((resolve) => {
    const req = http.get(new URL("/health", api), (res) => {
      res.resume();
      resolve(res.statusCode >= 200 && res.statusCode < 300);
    });
    req.setTimeout(1000, () => req.destroy());
    req.on("error", () => resolve(false));
  });
}

async function waitForApi() {
  for (let i = 0; i < 40; i++) {
    if (await checkHealth()) return true;
    await sleep(500);
  }
  return false;
}

function launchBackend() {
  if (dev) return;
  const exe = path.join(process.resourcesPath, "backend", "gb-investment-api.exe");
  backend = spawn(exe, [], {
    windowsHide: true, stdio: "ignore",
    env: { ...process.env, GB_HOST: "127.0.0.1", GB_PORT: "8765" }
  });
  backend.on("error", (e) => console.error("Local API startup failed:", e.message));
}

function createWindow() {
  win = new BrowserWindow({
    width: 1440, height: 920, minWidth: 1050, minHeight: 700,
    backgroundColor: "#0b1220",
    webPreferences: {
      preload: path.join(__dirname, "preload.js"),
      contextIsolation: true, nodeIntegration: false, sandbox: true
    }
  });
  win.loadFile(path.join(__dirname, "index.html"));
}

ipcMain.handle("gb:health", async () => ({ online: await checkHealth() }));
ipcMain.handle("gb:project", async (_event, payload) => {
  const response = await fetch(new URL("/api/v1/expected-return/projection", api), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
  if (!response.ok) throw new Error("Projection service error");
  return response.json();
});
ipcMain.handle("gb:daily-brief", async () => {
  const response = await fetch(new URL("/api/v1/daily-brief", api));
  if (!response.ok) throw new Error("Daily brief service error");
  return response.json();
});
ipcMain.handle("gb:bayesian-return", async (_event, payload) => {
  const response = await fetch(new URL("/api/v1/bayesian/return-update", api), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
  if (!response.ok) throw new Error("Bayesian return update error");
  return response.json();
});
ipcMain.handle("gb:bayesian-event", async (_event, payload) => {
  const response = await fetch(new URL("/api/v1/bayesian/beta-binomial", api), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
  if (!response.ok) throw new Error("Bayesian event update error");
  return response.json();
});
ipcMain.handle("gb:distribution-catalog", async () => {
  const response = await fetch(new URL("/api/v1/probability-distributions/catalog", api));
  if (!response.ok) throw new Error("Distribution catalog service error");
  return response.json();
});
ipcMain.handle("gb:distribution-evaluate", async (_event, payload) => {
  const response = await fetch(new URL("/api/v1/probability-distributions/evaluate", api), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
  if (!response.ok) throw new Error("Distribution evaluation error");
  return response.json();
});
ipcMain.handle("gb:dashboard", async () => {
  const response = await fetch(new URL("/api/v1/dashboard", api));
  if (!response.ok) throw new Error("Local research service error");
  return response.json();
});

app.whenReady().then(async () => {
  launchBackend();
  const online = await waitForApi();
  createWindow();
  if (!online && win) win.webContents.once("did-finish-load", () => win.webContents.send("gb:backend-down"));
});
app.on("before-quit", () => { if (backend && !backend.killed) backend.kill(); });
app.on("window-all-closed", () => { if (process.platform !== "darwin") app.quit(); });