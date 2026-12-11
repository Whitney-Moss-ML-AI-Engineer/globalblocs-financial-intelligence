const el=(id)=>document.getElementById(id);
const money=(n)=>new Intl.NumberFormat("en-US",{style:"currency",currency:"USD",maximumFractionDigits:0}).format(n);
async function refresh(){
 try{
  const health=await window.globalblocs.health();
  if(!health.online) throw new Error("offline");
  el("connection").textContent="Local engine online";el("engine").textContent="Online";
  const d=await window.globalblocs.dashboard();el("portfolio").textContent=d.portfolio_value_label||"Not connected";
 }catch(e){el("connection").textContent="Engine unavailable";el("engine").textContent="Offline";}
}
async function calculate(){
 const status=el("projection-status");status.textContent="Calculating scenario projections…";
 try{
  const r=await window.globalblocs.project({initial_value:Number(el("initial").value),contribution_amount:Number(el("contribution").value),contributions_per_year:Number(el("frequency").value),contribution_years:Number(el("years").value),target_value:Number(el("target").value)});
  const tbody=el("projection-table").querySelector("tbody");tbody.innerHTML="";
  ["1","3","5"].forEach(h=>{
   const vals=["downside","base","upside"].map(n=>{const s=r.scenario_results.find(x=>x.scenario===n);return s?s.portfolio_values[h]:0;});
   const row=[h+" year",money(vals[0]),money(vals[1]),money(vals[2]),money(r.expected_portfolio_values[h]),money(Math.max(0,r.target_value-r.expected_portfolio_values[h]))];
   const tr=document.createElement("tr");row.forEach(v=>{const td=document.createElement("td");td.textContent=v;tr.appendChild(td);});tbody.appendChild(tr);
  });
  status.textContent="Planned deposits: "+money(r.total_planned_contributions)+" · Probability-weighted annual scenario return: "+(r.probability_weighted_annual_return*100).toFixed(2)+"%. "+r.assumption_note;
 }catch(e){status.textContent="Projection unavailable. Check inputs and ensure scenario probabilities sum to 100%.";}
}
async function dailyBrief(){
 try{const d=await window.globalblocs.dailyBrief();el("daily-message").textContent=d.message;el("daily-status").textContent="Status: "+d.status.replaceAll("_"," ")+" · Mobile push: "+d.mobile_push.replaceAll("_"," ")+". No opportunities will be invented without verified market data.";}
 catch(e){el("daily-message").textContent="Daily brief service unavailable.";}
}
el("calculate").addEventListener("click",calculate);el("daily-refresh").addEventListener("click",dailyBrief);
window.globalblocs.onBackendDown(()=>{el("connection").textContent="Engine unavailable";el("engine").textContent="Offline";});
refresh();dailyBrief();calculate();