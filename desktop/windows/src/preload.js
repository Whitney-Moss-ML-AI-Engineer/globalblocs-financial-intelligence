const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("globalblocs", {
  health: () => ipcRenderer.invoke("gb:health"),
  dashboard: () => ipcRenderer.invoke("gb:dashboard"),
  onBackendDown: (callback) => {
    if (typeof callback === "function") ipcRenderer.on("gb:backend-down", callback);
  }
});