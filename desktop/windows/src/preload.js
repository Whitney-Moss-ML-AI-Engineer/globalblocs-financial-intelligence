const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("globalblocs", {
  health: () => ipcRenderer.invoke("gb:health"),
  dashboard: () => ipcRenderer.invoke("gb:dashboard"),
  project: (payload) => ipcRenderer.invoke("gb:project", payload),
  dailyBrief: () => ipcRenderer.invoke("gb:daily-brief"),
  distributionCatalog: () => ipcRenderer.invoke("gb:distribution-catalog"),
  bayesianReturn: (payload) => ipcRenderer.invoke("gb:bayesian-return", payload),
  bayesianEvent: (payload) => ipcRenderer.invoke("gb:bayesian-event", payload),
  evaluateDistribution: (payload) => ipcRenderer.invoke("gb:distribution-evaluate", payload),
  onBackendDown: (callback) => {
    if (typeof callback === "function") ipcRenderer.on("gb:backend-down", callback);
  }
});