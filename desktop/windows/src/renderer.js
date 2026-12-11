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
const distNames={binom:"n, p",geom:"p",nbinom:"n, p",hypergeom:"M, n, N",randint:"low, high",poisson:"mu",beta:"a, b",cauchy:"none",expon:"none",gamma:"a",laplace:"none",gumbel_r:"none",logistic:"none",fisk:"c",lognorm:"s",gumbel_l:"none",triang:"c (mode fraction)"};
function parseNumbers(id){const value=el(id).value.trim();return value?value.split(",").map(x=>Number(x.trim())):[];}
async function loadDistributionCatalog(){
 try{
  const c=await window.globalblocs.distributionCatalog();
  const select=el("dist-id");select.innerHTML="";
  c.items.forEach(d=>{const o=document.createElement("option");o.value=d.id;o.textContent=d.name+" ("+d.kind+")";select.appendChild(o);});
  const body=el("dist-catalog").querySelector("tbody");body.innerHTML="";
  c.items.forEach(d=>{
   const tr=document.createElement("tr");
   const resources='<a href="'+d.theory+'" target="_blank" rel="noreferrer">Theory</a> <a href="'+d.python+'" target="_blank" rel="noreferrer">SciPy docs</a>';
   [d.name,d.kind+" · "+d.scipy+" · "+d.shape,d.summary+" Use: "+d.use,resources].forEach((v,i)=>{const td=document.createElement("td");if(i===3)td.innerHTML=v;else td.textContent=v;tr.appendChild(td);});
   body.appendChild(tr);
  });
  select.addEventListener("change",()=>{el("dist-shape").placeholder=distNames[select.value]||"shape parameters";el("dist-params").textContent="SciPy shape parameters: "+(distNames[select.value]||"none")+". Location defaults to 0; scale defaults to 1.";});
  select.dispatchEvent(new Event("change"));
 }catch(e){el("dist-params").textContent="Distribution catalog unavailable. Check backend status.";}
}
async function evaluateDistribution(){
 const out=el("dist-result");out.textContent="Evaluating distribution…";
 try{
  const payload={distribution:el("dist-id").value,shape_args:parseNumbers("dist-shape"),loc:0,scale:1,x_values:parseNumbers("dist-x"),probabilities:parseNumbers("dist-p")};
  const result=await window.globalblocs.evaluateDistribution(payload);
  out.textContent=JSON.stringify(result,null,2);
 }catch(e){out.textContent="Unable to evaluate. Check shape parameters, x values and quantile probabilities against the selected SciPy distribution.";}
}
el("dist-run").addEventListener("click",evaluateDistribution);
loadDistributionCatalog();

function parseBayesReturns(){const s=el("bayes-returns").value.trim();return s?s.split(",").map(v=>Number(v.trim())):[];}
async function runBayesianReturn(){
 const out=el("bayes-result");out.textContent="Updating posterior…";
 try{
  const payload={observations:parseBayesReturns(),hurdle_return:Number(el("bayes-hurdle").value),prior_mu:Number(el("bayes-mu").value),prior_kappa:Number(el("bayes-kappa").value),prior_alpha:Number(el("bayes-alpha").value),prior_beta:Number(el("bayes-beta").value)};
  const r=await window.globalblocs.bayesianReturn(payload);out.textContent=JSON.stringify(r,null,2);
 }catch(e){out.textContent="Bayesian update failed. Provide at least two valid decimal returns and positive prior parameters.";}
}
async function runBayesianEvent(){
 const out=el("event-result");out.textContent="Updating event posterior…";
 try{
  const payload={prior_alpha:Number(el("event-alpha").value),prior_beta:Number(el("event-beta").value),successes:Number(el("event-success").value),failures:Number(el("event-failure").value),threshold:Number(el("event-threshold").value)};
  const r=await window.globalblocs.bayesianEvent(payload);out.textContent=JSON.stringify(r,null,2);
 }catch(e){out.textContent="Event update failed. Check positive prior parameters, non-negative integer counts and threshold between zero and one.";}
}
el("bayes-run").addEventListener("click",runBayesianReturn);
el("event-run").addEventListener("click",runBayesianEvent);
