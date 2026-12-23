"use strict";
/* Territory plan tab: fixed snapshot of 22 Dec 2026.
   Sources: Salesforce (accounts, open opportunities), Territory Review 2027 (AE accounts), Growth Strategist Account Mapping sheet (GS accounts). */
/* The plan's data is NOT in this file. It is read from the page's database (doc plan/v1), whose rule lets only
   the page's Editors and its owner read it (locked down 23 Dec 2026 at Floris Bakker's request). */
let TP_STEPS=null,TP_AES=null,TP_COKE=null,TP_GS=null,TP_MIX=null,TP_SEG=null,TP_NOTE=null,TP_STATE="idle";
async function tpLoad(){
  if (TP_STATE==="loading"||TP_STATE==="ok") return; TP_STATE="loading";
  const done=(st)=>{ TP_STATE=st; if (typeof PAGE!=="undefined" && PAGE==="plan") renderPlan(); if (typeof PAGE!=="undefined" && PAGE==="notes" && typeof renderNotes==="function") renderNotes(); };
  const timer=setTimeout(()=>{ if (TP_STATE==="loading") done("timeout"); },15000);
  try{
    const db = (window.claude && typeof claude.use==="function") ? await claude.use("db") : null;
    if (!db){ clearTimeout(timer); done("denied"); return; }
    const snap = await db.doc("plan/v1").get();
    clearTimeout(timer);
    if (!snap.exists){ done("denied"); return; }
    const d=JSON.parse(snap.data().json);
    TP_STEPS=d.steps; TP_AES=d.aes; TP_COKE=d.coke; TP_GS=d.gs; TP_MIX=d.mix; TP_SEG=d.seg; TP_NOTE=d.note||null;
    done("ok");
  }catch(e){ clearTimeout(timer); done("denied"); }
}
const TP_OPEN={coke:false,gs:{},seg:null};
function renderPlan(){
  const pg=document.getElementById("pg-plan"); pg.textContent="";
  if (TP_STATE!=="ok"){
    if (TP_STATE==="idle") setTimeout(tpLoad,0);
    const msg = (TP_STATE==="loading"||TP_STATE==="idle") ? ["Loading the territory plan…",""]
      : TP_STATE==="timeout" ? ["The territory plan did not load","Reload the page to try again."]
      : ["The territory plan is restricted","It is visible to a small group of reviewers only. Ask Floris Bakker if you need access."];
    pg.append(h("div",{class:"empty",style:"padding:48px 24px;text-align:center"},h("div",{style:"font-size:16px;font-weight:600;margin-bottom:6px"},msg[0]),msg[1]?h("div",null,msg[1]):null));
    return;
  }
  const names=s=>h("div",{class:"tp-names"},s.split("|").map(x=>{ const deal=x.endsWith("*"); return h("span",null,deal?h("i",{role:"img","aria-label":"Open deal",title:"Open deal"}):null,deal?x.slice(0,-1):x); }));
  const box=h("div",{class:"tp"});
  box.append(h("section",null,
    h("div",null,h("h1",null,"Who works which accounts?"),h("p",{class:"tp-lead"},"We start with our 5k focus accounts and take out what sales and growth strategists already work. Everything left is marketing’s to warm up.")),
    h("div",{class:"tp-eq"},TP_STEPS.map(([n,t,d],i)=>h("div",{class:i===5?"hi":null},h("span",{class:"n"},n),h("strong",null,t),h("span",{class:"d"},d)))),
    h("p",{class:"tp-note"},"Each account is counted once, in this order. An AE account with an open deal is counted under open deals. Another 32 accounts have a deal in Nurture and nothing else open: 5 sit with AEs and 27 with marketing. Business units count separately here, so this page is not affected by the filters or “Count groups once”. Snapshot of 22 Dec 2026.")));
  const cokeBtn=h("button",{type:"button",id:"tp-coke",class:"tp-coke","aria-expanded":String(TP_OPEN.coke),onclick:()=>{ TP_OPEN.coke=!TP_OPEN.coke; renderPlan(); document.getElementById("tp-coke").focus({preventScroll:true}); }},
    "Coke Ecosystem",h("span",{class:"m"},"40 accounts"),h("span",{class:"s"},TP_OPEN.coke?"Hide":"Show"));
  box.append(h("section",null,
    h("div",{class:"tp-hd"},h("h2",null,"AE accounts for 2027"),h("span",{class:"tp-key"},h("i",{"aria-hidden":"true"}),"Open deal today")),
    h("div",{class:"tp-led"},TP_AES.map(([name,count,list,coke])=>h("div",{class:"tp-row"},
      h("div",{class:"who"},h("strong",null,name),h("span",null,String(count))),
      h("div",{class:"what"},coke?[cokeBtn,TP_OPEN.coke?h("div",{class:"tp-cl"},names(TP_COKE)):null,h("span",{class:"tp-note"},"Plus 5 accounts outside Coke")]:null,names(list))))),
    h("p",{class:"tp-note"},"160 accounts in total. 87 are counted under open deals and 22 sit outside the 5k, which leaves 51. Proposed plan, not yet approved.")));
  box.append(h("section",null,h("h2",null,"Growth strategist accounts"),
    h("div",{class:"tp-gs"},TP_GS.map(([name,buddy,a,o],i)=>{ const open=!!TP_OPEN.gs[name], A=a.split("|"), O=o.split("|"), id="tp-gs-"+i;
      const col=(label,L)=>h("div",{class:"col"},h("div",{class:"ch"},h("span",null,String(L.length)),h("b",null,label)),(open?L:L.slice(0,6)).map(x=>h("div",null,x)));
      return h("article",null,h("div",null,h("h3",null,name),h("span",{class:"tp-note"},"Works with "+buddy)),h("div",{class:"cols"},col("AE-aligned",A),col("Outbound",O)),
        h("button",{type:"button",id,class:"tp-btn","aria-expanded":String(open),onclick:()=>{ TP_OPEN.gs[name]=!open; renderPlan(); document.getElementById(id).focus({preventScroll:true}); }},open?"Show fewer":"Show all "+(A.length+O.length)+" accounts")); })),
    h("p",{class:"tp-note"},"209 accounts in total. 160 are counted here, 9 are already counted under open deals or AEs, and 40 sit outside the 5k.")));
  box.append(h("section",null,
    h("div",null,h("h2",null,"Marketing’s opportunity: 4,651 accounts to win"),h("p",{class:"tp-lead"},"Most have no open, lost or dead deal in Salesforce. The rest are split by where things stand.")),
    h("div",{class:"tp-seg"},TP_SEG.map(([k,n,t,d,list])=>{ const on=TP_OPEN.seg===k, body=[h("span",{class:"n"},n),h("strong",null,t),h("span",{class:"d"},d)];
      return list? h("button",{type:"button",id:"tp-seg-"+k,class:on?"on":null,"aria-expanded":String(on),onclick:()=>{ TP_OPEN.seg=on?null:k; renderPlan(); document.getElementById("tp-seg-"+k).focus({preventScroll:true}); }},body,h("span",{class:"go"},on?"Hide accounts":"Show accounts")) : h("div",null,body); })),
    TP_OPEN.seg? h("div",{class:"tp-cl"},names(TP_SEG.find(x=>x[0]===TP_OPEN.seg)[4])) : null,
    h("p",{class:"tp-note"},"Each account is counted once here too: nurture first, then no buying intent, closed lost and dead. 37 accounts carry the no buying intent flag; 11 of them also have a deal in Nurture and are counted there."),
    h("div",{class:"tp-mix"},TP_MIX.map(groups=>h("div",null,groups.map(([title,rows,max])=>h("div",{class:"g"},h("h3",null,title),rows.map(([l,v])=>h("div",{class:"b"},h("span",null,l),h("span",null,h("i",{style:"width:"+(100*v/max).toFixed(1)+"%"})),h("span",{class:"v"},fmtN(v)))))))))));
  pg.append(box);
}
