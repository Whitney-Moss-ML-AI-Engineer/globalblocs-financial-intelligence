const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("globalblocs", {
  health: () => ipcRenderer.invoke("gb:health"),
  dashboard: () => ipcRenderer.invoke("gb:dashboard"),
  project: (payload) => ipcRenderer.invoke("gb:project", payload),
  dailyBrief: () => ipcRenderer.invoke("gb:daily-brief"),
  onBackendDown: (callback) => {
    if (typeof callback === "function") ipcRenderer.on("gb:backend-down", callback);
  }
});