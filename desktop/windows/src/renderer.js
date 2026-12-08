const el=(id)=>document.getElementById(id);
async function refresh(){
  try{
    const health=await window.globalblocs.health();
    if(!health.online) throw new Error("API unavailable");
    el("connection").textContent="Local engine online";
    el("engine").textContent="Online";
    const d=await window.globalblocs.dashboard();
    el("models").textContent=String(d.active_models??0);
    el("portfolio").textContent=d.portfolio_value_label||"Not connected";
    el("summary").textContent=d.message||"Research engine is ready.";
    el("data").textContent=d.data_status||"No brokerage connection is configured.";
  }catch(e){
    el("connection").textContent="Engine unavailable";
    el("engine").textContent="Offline";
    el("summary").textContent="The local analysis service is not responding. Restart the application or review the installation.";
    el("data").textContent="No data loaded. The application remains read-only.";
  }
}
el("refresh").addEventListener("click",refresh);
window.globalblocs.onBackendDown(()=>{el("connection").textContent="Engine unavailable";el("engine").textContent="Offline";});
refresh();