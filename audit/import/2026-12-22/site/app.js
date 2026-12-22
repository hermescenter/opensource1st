"use strict";
const D = window.AUDIT_DATA;
const $ = id=>document.getElementById(id);
const esc = v=>String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function fmt(v){if(v===null||v===undefined||v==="")return "Non verificato in questa versione.";if(Array.isArray(v))return v.map(fmt).join(" · ");if(typeof v==="object")return Object.entries(v).map(([k,x])=>k.replaceAll("_"," ")+": "+fmt(x)).join("\n");return String(v);}
function url(u){try{let x=new URL(u);return ["https:","http:"].includes(x.protocol)?esc(x.href):""}catch{return ""}}
const link=(u,t,cls="btn")=>url(u)?'<a class="'+cls+'" href="'+url(u)+'" target="_blank" rel="noopener noreferrer">'+esc(t)+'</a>':"";
const catnames={direct_oss:"OSS / riferimento esplicito",oss_adoption:"Adozione / progetto OSS",local_provider:"Fornitori locali",alternatives:"Alternative / prezzi / pre-market",bigtech:"Big Tech / cloud / licenze",ict:"Audit ICT",lead:"Da verificare"};
const classes={direct_oss:"oss",oss_adoption:"oss",local_provider:"oss",alternatives:"alternatives",bigtech:"bigtech",ict:"ict",lead:"unknown"};
const countries=D.countries, cases=D.audit_cases, allSources=D.sources, institutions=D.institutions;
const flag=v=>v===true?"Sì":v===false?"No":"Non verificato";
const byCode=Object.fromEntries(countries.map(c=>[c.code,c]));
const countryCases=c=>cases.filter(x=>x.country_code===c);
const tag=(s,cl="")=>'<span class="tag '+esc(cl)+'">'+esc(s)+'</span>';
const ctags=x=>(x.categories||["ict"]).map(c=>tag(catnames[c]||c,classes[c]||"")).join("");
const search=(v,q)=>!q||JSON.stringify(v).toLocaleLowerCase().includes(q.toLocaleLowerCase());
function field(t,v,full=false){return '<div class="field'+(full?' full':'')+'"><h3>'+esc(t)+'</h3><p>'+esc(fmt(v))+'</p></div>'}
function renderStats(){
 $("stats").innerHTML=[
 [countries.filter(c=>c.scope==="EU27").length,"Stati membri UE"],
 [countries.length,"Ordinamenti mappati"],
 [cases.length,"Precedenti e piste ICT"],
 [institutions.length,"Record istituzionali"],
 [allSources.length+D.research.length,"Fonti e studi registrati"]
 ].map(([n,l])=>'<div class="stat"><strong>'+n+'</strong><span>'+esc(l)+'</span></div>').join("");
 const best=cases.filter(x=>x.featured).sort((a,b)=>(a.featured_rank||999)-(b.featured_rank||999)).slice(0,6);
 $("featured").innerHTML=(best.length?best:cases.slice(0,6)).map(caseCard).join("");
}
function countryCard(c){let cs=countryCases(c.code);return '<article class="countrycard"><div class="countryhead"><span class="codeflag">'+esc(c.code)+'</span>'+tag(c.scope==="benchmark"?"Extra UE":c.scope==="EU"?"Livello UE":"Stato UE")+'</div><h3>'+esc(c.country)+'</h3><div class="institution">'+esc(c.institution)+'</div><p>'+esc(fmt(c.territorial))+'</p><div class="taglist">'+tag(cs.length+" precedenti",cs.length?"ict":"unknown")+tag(c.model_label||"Mandato da verificare")+ (c.itwg_member===true?tag("EUROSAI ITWG"):"")+'</div><div class="actions"><a class="btn primary" href="#country/'+esc(c.code)+'">Scheda completa</a>'+link(c.website,"Sito ufficiale")+link(c.contact_url,"Contatti")+'</div></article>'}
function caseCard(x){
 const c=byCode[x.country_code];let cats=x.categories||["ict"];return '<article class="casecard"><div class="meta"><span>'+esc(c?.country||x.country_code)+' · '+esc(x.body||"")+'</span><strong>'+esc(x.year||"s.d.")+'</strong></div><h3>'+esc(x.title)+'</h3><div class="taglist">'+ctags(x)+'</div><p>'+esc(fmt(x.summary))+'</p><details><summary>Valutazione delle evidenze</summary><p><strong>Confronto OSS / fornitori locali:</strong> '+esc(fmt(x.oss_evidence))+'</p><p><strong>Pre-market evaluation:</strong> '+esc(fmt(x.premarket_evidence))+'</p>'+(x.technical_evidence?'<p><strong>Capacità tecnica osservata:</strong> '+esc(fmt(x.technical_evidence))+'</p>':"")+'<p><strong>Classificazione:</strong> '+esc(fmt(x.evidence_note))+'</p></details><div class="actions">'+link(x.url,"Fonte del caso","btn primary")+'<a class="btn" href="#country/'+esc(x.country_code)+'">Paese</a></div></article>'
}
function options(sel,opts){$(sel).innerHTML='<option value="">Tutti</option>'+opts.map(([id,n])=>'<option value="'+esc(id)+'">'+esc(n)+'</option>').join("")}
function renderCountries(){
 const q=$("countrySearch").value.trim(),scope=$("scope").value,h=$("hasCase").value;
 const out=countries.filter(c=>search(c,q)&&(!scope||c.scope===scope)&&(!h||(h==="yes"?countryCases(c.code).length>0:countryCases(c.code).length===0)));
 $("countryCount").textContent=out.length+" di "+countries.length+" ordinamenti";
 $("countryGrid").innerHTML=out.length?out.map(countryCard).join(""):'<div class="empty">Nessun paese soddisfa i filtri.</div>';
}
function renderInstitutions(){
 let q=$("institutionSearch").value.trim(),code=$("institutionCountry").value,level=$("institutionLevel").value;
 let out=institutions.filter(i=>search(i,q)&&(!code||i.country_code===code)&&(!level||i.level===level));
 $("institutionCount").textContent=out.length+" di "+institutions.length+" record (organismi e directory)";
 $("institutionGrid").innerHTML=out.map(i=>'<article class="countrycard"><div class="countryhead"><span class="codeflag">'+esc(i.country_code)+'</span>'+tag(i.level)+'</div><h3>'+esc(i.name)+'</h3><div class="institution">'+esc(i.territory)+'</div><p>'+esc(i.mandate_note)+'</p><p><strong>Accesso civico:</strong> '+esc(i.citizen_route)+'</p><p class="muted">'+esc(i.source_status)+'</p><div class="actions">'+link(i.website,"Sito ufficiale","btn primary")+link(i.contact_url,"Contatti")+link(i.source_url,"Fonte")+ '<a class="btn" href="#country/'+esc(i.country_code)+'">Paese</a></div></article>').join("")||'<div class="empty">Nessun record corrispondente.</div>';
}
function renderCases(){
 let q=$("caseSearch").value.trim(),c=$("caseCountry").value,t=$("caseType").value,y=$("caseYear").value;
 let out=cases.filter(x=>search(x,q)&&(!c||x.country_code===c)&&(!t||(x.categories||[]).includes(t))&&(!y||String(x.year)===y));
 $("caseCount").textContent=out.length+" di "+cases.length+" record · la presenza di un record non dimostra l'illiceità";
 $("caseGrid").innerHTML=out.length?out.map(caseCard).join(""):'<div class="empty">Nessun caso trovato. L’assenza di risultati non dimostra l’assenza di audit.</div>';
}
function renderProfile(code){
 let c=byCode[code];if(!c){$("countryDetail").innerHTML='<div class="empty">Paese non presente.</div>';return;}
 let cs=countryCases(code), ss=allSources.filter(s=>s.country_code===code);
 $("countryDetail").innerHTML='<div class="detail-top"><a class="btn" href="#countries">Torna ai paesi</a><span class="codeflag">'+esc(c.code)+'</span></div><div class="eyebrow">'+esc(c.scope==="EU27"?"STATO MEMBRO UE":c.scope==="EU"?"ISTITUZIONI UE":"BENCHMARK EXTRA UE")+'</div><h1 class="detail-title">'+esc(c.country)+'</h1><p class="detail-inst">'+esc(c.institution)+'</p><div class="actions">'+link(c.website,"Sito ufficiale","btn primary")+link(c.contact_url,"Contatti")+(c.directory_url?link(c.directory_url,"Organismi territoriali"):"")+'</div><div class="taglist">'+tag(c.model_label||"Mandato da verificare")+tag(cs.length+" precedenti",cs.length?"ict":"unknown")+ (c.itwg_member===true?tag("EUROSAI ITWG"):tag("ITWG: non confermato","unknown"))+'</div>'+
 '<div class="detailgrid">'+field("Assetto territoriale e livelli di controllo",c.territorial)+field("Mandato e poteri giurisdizionali",c.mandate)+field("Come può contattarlo un cittadino",c.citizen_route)+(c.contact_details?field("Recapiti rilevati",c.contact_details):"")+field("Matrice ECA 2024: perimetro del SAI", "Centrale: "+flag(c.national_sai_central)+" · Regionale: "+flag(c.national_sai_regional)+" · Locale: "+flag(c.national_sai_local)+" · Municipale: "+flag(c.national_sai_municipalities)+" · Giurisdizionale: "+flag(c.jurisdictional_function)+" · Audit preventivo: "+flag(c.ex_ante_audit)+"\n"+c.territorial_matrix_note,true)+field("Misure, azioni e follow-up",c.intervention)+field("Rapporto con il procurement",c.procurement)+field("Valutazione preliminare: normativa e policy",c.premarket_legal)+field("Competenze tecniche documentate",c.technical_capabilities)+field("Evidenza tecnica: ciò che il caso prova",c.technical_observed)+field("Rete di competenze",c.itwg_note)+field("Lacune da verificare / priorità di ricerca",c.gaps)+
 '</div><h2>Precedenti ICT ('+cs.length+')</h2><div class="casegrid">'+(cs.length?cs.map(caseCard).join(""):'<div class="empty">Nessun precedente specifico individuato in questa ricognizione. Non equivale alla prova che non esista.</div>')+'</div><h2>Fonti della scheda</h2><div class="source-list">'+(ss.length?ss.map(s=>'<div class="source-item"><div><strong>'+esc(s.title)+'</strong><small>'+esc(s.kind)+'</small></div>'+link(s.url,"Apri fonte")+'</div>').join(""):'<div class="empty">Nessuna fonte specifica registrata.</div>')+'</div>';
}
function renderMatrix(){
 let mode=$("matrixMode").value,q=$("matrixSearch").value.trim();
 let defs=mode==="institution"?[["Mandato / modello","mandate"],["Territorialità","territorial"],["Contatto del cittadino","citizen_route"],["Intervento e conseguenze","intervention"]]:mode==="procurement"?[["Procurement","procurement"],["Pre-market evaluation","premarket_legal"],["Azioni / follow-up","intervention"],["Casi ICT","count"]]:mode==="flags"?[["Giurisdizione","jurisdictional_function"],["Audit preventivo","ex_ante_audit"],["SAI: regionale","national_sai_regional"],["SAI: locale","national_sai_local"],["SAI: municipale","national_sai_municipalities"]]:[["Competenze documentate","technical_capabilities"],["Evidenza esercitata","technical_observed"],["Rete ITWG","itwg_note"],["Casi ICT","count"]];
 $("matrixHead").innerHTML='<tr><th>Paese</th>'+defs.map(([label])=>'<th>'+esc(label)+'</th>').join("")+'</tr>';
 $("matrixBody").innerHTML=countries.filter(c=>search(c,q)).map(c=>'<tr><td><a href="#country/'+esc(c.code)+'"><strong>'+esc(c.country)+'</strong></a><br><span class="muted">'+esc(c.code)+'</span></td>'+defs.map(([_,k])=>'<td>'+esc(k==="count"?countryCases(c.code).length:mode==="flags"?flag(c[k]):fmt(c[k]))+'</td>').join("")+'</tr>').join("");
}
function renderTech(){
 let q=$("techSearch").value.trim(),out=countries.filter(c=>search(c,q));
 $("techGrid").innerHTML=out.map(c=>'<article class="countrycard"><div class="countryhead"><span class="codeflag">'+esc(c.code)+'</span>'+tag(c.itwg_member===true?"EUROSAI ITWG":"ITWG non confermato",c.itwg_member===true?"ict":"unknown")+'</div><h3>'+esc(c.country)+'</h3><p><strong>Capacità dichiarata:</strong> '+esc(fmt(c.technical_capabilities))+'</p><p><strong>Capacità esercitata:</strong> '+esc(fmt(c.technical_observed))+'</p><div class="actions"><a class="btn" href="#country/'+esc(c.code)+'">Fonti e scheda</a></div></article>').join("")||'<div class="empty">Nessuna corrispondenza.</div>';
}
function renderResearch(){
 $("researchList").innerHTML=D.research.map(r=>'<article class="researchitem"><div class="taglist">'+tag(r.kind)+tag(String(r.year||"s.d."))+'</div><h3>'+esc(r.title)+'</h3><p>'+esc(r.summary)+'</p>'+link(r.url,"Leggi la fonte")+'</article>').join("");
}
function renderMethod(){
 $("methodContent").innerHTML=D.methodology.sections.map(s=>'<article class="methodblock"><h2>'+esc(s.title)+'</h2><p>'+esc(s.text)+'</p>'+(s.items?.length?'<ul>'+s.items.map(i=>'<li>'+esc(i)+'</li>').join("")+'</ul>':"")+'</article>').join("");
 $("techChecklist").innerHTML=D.methodology.technical_checklist.map(x=>'<article><h3>'+esc(x.title)+'</h3><p>'+esc(x.text)+'</p></article>').join("");
}
function route(){
 let hash=decodeURIComponent(location.hash.slice(1)||"overview"),id=hash.startsWith("country/")?"profile":hash;
 if(!document.getElementById(id)||!["overview","countries","institutions","profile","cases","matrix","technical","research","method","export"].includes(id))id="overview";
 document.querySelectorAll(".view").forEach(e=>e.hidden=e.id!==id);
 document.querySelectorAll("[data-nav]").forEach(e=>{let active=e.dataset.nav===(id==="profile"?"countries":id);e.classList.toggle("active",active);if(active)e.setAttribute("aria-current","page");else e.removeAttribute("aria-current")});
 if(id==="profile")renderProfile(hash.split("/")[1]);if(id==="matrix")renderMatrix();if(id==="technical")renderTech();
 window.scrollTo({top:0,behavior:"instant"});
}
options("caseCountry",countries.map(c=>[c.code,c.country]));
options("institutionCountry",countries.map(c=>[c.code,c.country]));
options("institutionLevel",[...new Set(institutions.map(i=>i.level))].sort().map(v=>[v,v]));
["institutionSearch","institutionCountry","institutionLevel"].forEach(id=>$(id).addEventListener("input",renderInstitutions));
options("caseYear",[...new Set(cases.map(c=>c.year).filter(Boolean))].sort((a,b)=>b-a).map(y=>[y,y]));
["countrySearch","scope","hasCase"].forEach(id=>$(id).addEventListener("input",renderCountries));
["caseSearch","caseCountry","caseType","caseYear"].forEach(id=>$(id).addEventListener("input",renderCases));
["matrixSearch","matrixMode"].forEach(id=>$(id).addEventListener("input",renderMatrix));
$("techSearch").addEventListener("input",renderTech);
window.addEventListener("hashchange",route);
if(location.protocol==="file:")$("zipExport").hidden=true;
renderStats();renderCountries();renderInstitutions();renderCases();renderResearch();renderMethod();route();
