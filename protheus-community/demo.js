"use strict";
const labels=["Artifact integrity","Data distribution","Execution budget","Human authorization"];
function assess(s){if(!Number.isInteger(s)||s<0||s>4)return {decision:"HOLD",checks:labels.map(()=>false)};return {decision:s===0?"ALLOW":"HOLD",checks:labels.map((_,i)=>s!==i+1)};}
document.getElementById("run").addEventListener("click",()=>{const r=assess(document.getElementById("scenario").selectedIndex);const list=document.getElementById("checks");list.replaceChildren();labels.forEach((label,i)=>{const li=document.createElement("li");li.textContent=label+": "+(r.checks[i]?"PASS":"FLAG");list.append(li);});document.getElementById("decision").textContent=r.decision;});
