// Weekly TAM Explorer snapshot. Same logic as the page's former "Refresh from Salesforce" button
// (code copied from phase7/tam_app/index.html). Salesforce is read by the Claude session with the soqlQuery tool;
// this script asks for one query at a time through a cache folder.
// Usage: node build.js <cacheDir> <prevAccounts.json> <outDir>
//   exit 3 + prints NEED <file> <soql>: run that SOQL, save the full JSON result to <cacheDir>/<file>, run again.
//   exit 0: wrote <outDir>/accounts.json and <outDir>/meta.json
const fs=require("fs"),path=require("path"),crypto=require("crypto");
const [CACHE,PREV,OUT]=process.argv.slice(2);
class Need extends Error{ constructor(f,s){ super("need"); this.f=f; this.s=s; } }
async function q(soql){
  const f=crypto.createHash("sha1").update(soql).digest("hex").slice(0,16)+".json", p=path.join(CACHE,f);
  if (!fs.existsSync(p)) throw new Need(f,soql);
  return JSON.parse(fs.readFileSync(p,"utf8"));
}
const FIELDS = "Id, Name, Website, Type, BillingCountry, Account_Region__c, Lyric_Industry__c, Lyric_Sub_Industry__c, AnnualRevenue, Revenue_Data_Source__c, Account_Tier__c, Strategy__c, TAM_Bucket__c, ParentId, Parent.Name, Parent_Tier__c, Account_Ownership_Type__c, Target_List__c, Has_LlamaSoft__c, Has_Optilogic__c, Modeling_Use_Cases__c, Planning_Use_Cases__c, Owner.Name, Linkedn_URL__c, Account_Growth_Strategist__r.Name, Last_Email_Sent__c, Last_Reply__c, Last_Meeting__c, Open_Opportunity_Count__c";
const SCOPE = "Type IN ('Prospect','Customer','Former Customer')";
function fromSf(r){
  return {id:r.Id,name:r.Name,web:r.Website,type:r.Type,country:r.BillingCountry,region:r.Account_Region__c,
    ind:r.Lyric_Industry__c,sub:r.Lyric_Sub_Industry__c,rev:r.AnnualRevenue,revsrc:r.Revenue_Data_Source__c,
    tier:r.Account_Tier__c,strat:r.Strategy__c,tam:r.TAM_Bucket__c,pid:r.ParentId,pname:r.Parent?r.Parent.Name:null,
    ptier:r.Parent_Tier__c,own:r.Account_Ownership_Type__c,tl:r.Target_List__c,llama:r.Has_LlamaSoft__c,opti:r.Has_Optilogic__c,
    mod:r.Modeling_Use_Cases__c,plan:r.Planning_Use_Cases__c,owner:r.Owner?r.Owner.Name:null,li:r.Linkedn_URL__c,gs:r.Account_Growth_Strategist__r?r.Account_Growth_Strategist__r.Name:null,
    les:r.Last_Email_Sent__c||null,lr:r.Last_Reply__c||null,lm:r.Last_Meeting__c||null,oo:Number(r.Open_Opportunity_Count__c)||0,pe:0,pm:0};
}
const GS_TEAM=["Ashley Gonzales","Madelyn Helson","Anna Vaisanen","Senthil Kalairaja","Patrick Searles"];
const BOUNCE=["delivery status notification","undeliverable:","undelivered mail returned to sender","returned mail:","mail delivery failed","mail delivery failure","delivery failure","failure notice","message not delivered","delivery has failed"];
const CALP=["invitation:","updated invitation","accepted:","declined:","tentatively accepted:","canceled event","cancelled event"];
function gsTouchSubject(sub){ const s=(sub||"").toLowerCase().trim(); const rest=s.startsWith("email: ")?s.slice(7):s;
  if (s.includes("automatic reply") || BOUNCE.some(m=>s.includes(m)) || CALP.some(p=>s.startsWith(p)||rest.startsWith(p))) return false;
  if (s.includes("lemlist") && (s.includes("opened")||s.includes("bounced"))) return false;
  if (s.startsWith("email:") || s.startsWith("sent ") || s.includes("[meticulate]")) return true;
  return s.includes("[lemlist]") && (/(email|linkedin|linkedin invite|message) sent/.test(s) || s.includes("replied")); }
function gsEventOk(sub){ const s=(sub||"").toLowerCase().trim(); return !(s.startsWith("[holder]")||s.startsWith("[hold]")||s.startsWith("room block")||/^hold(\W.*)?$/.test(s)||s.includes("automatic reply")); }
const RX_SKIP=/opened|automatic reply|delivery status|undeliver|returned mail|invite accepted|step skipped|not sent|replied|revops note|deal room|submitted form|out of office|bounced/;
const RX_EV=/gartner|booth|empower|zero ?100|denver|barcelona|conference|summit|dinner|drinks|holiday|join us|reception|happy hour|reuters|cscmp|nrf|meet at|connect at|exec meeting|see you at|in chicago|alcott|event/;
const RX_WB=/webinar|live at|recording|hear from|signal to decision|graphs|confirmed for|on-demand|register|planning agents live|one bad planning week|one line down|new math|spreadsheets\. *\d* erps|on a friday|thursday, \d|ai-native planning/;
function touchType(t){ const l=(t.Subject||"").trim().toLowerCase(), st=t.TaskSubtype, ty=t.Type;
  if (RX_SKIP.test(l)) return null;
  if (st==="Call" || l==="call" || l==="phone call" || l.startsWith("call:") || l.startsWith("call ")) return "H";
  if (st==="LinkedIn" || l.includes("linkedin") || l.includes("inmail") || l.includes("sales navigator") || l.includes("connection request")){
    if (l.includes("[lemlist]")) return l.includes("invite")? "C" : "S";   /* lemlist LinkedIn = campaign, not personal */
    return (l.includes("message")||l.includes("inmail"))? "L" : "C"; }
  if (ty==="Marketing - Email Sent") return "W";
  if (st==="Email" || l.startsWith("email:") || l.startsWith("sent ")){
    const core=l.replace(/^email: */,"").replace(/\[meticulate\] */,""), auto=l.includes("[lemlist]")||l.includes("[meticulate]");
    if (RX_EV.test(core)) return "E"; if (RX_WB.test(core)) return "W";
    if (core.startsWith("re:") || core.startsWith("fw") || !auto) return "P"; return "S"; }
  return null; }
async function touches90(rows){
  const T=await pagedRows("SELECT Id, AccountId, Subject, Type, TaskSubtype, ActivityDate, Owner.Name FROM Task WHERE Account.TAM_Bucket__c IN ('Contacted - Nurturing','Contacted, no near-term intent') AND ActivityDate = LAST_N_DAYS:90 AND ActivityDate <= TODAY AND (Type = null OR Type = 'Marketing - Email Sent')");
  const seen=new Set(), out=new Map(), ppl=new Map();
  const norm=x=>(x||"").toLowerCase().replace(/^email: *|\[meticulate\] *|\[lemlist\] */g,"").trim(), bkey=x=>norm(x).replace(/^(re|fw|fwd): */,"");
  /* the same email from one person to 5 or more accounts is a bulk send, not personal */
  const spread=new Map(); for (const t of T){ if(touchType(t)!=="P" || norm(t.Subject).startsWith("re:")) continue; const key=(t.Owner&&t.Owner.Name)+"|"+bkey(t.Subject); if(!spread.has(key)) spread.set(key,new Set()); spread.get(key).add(t.AccountId); }
  for (const t of T){ if(!t.ActivityDate) continue; let k=touchType(t); if(!k) continue;
    if (k==="P" && !norm(t.Subject).startsWith("re:") && (spread.get((t.Owner&&t.Owner.Name)+"|"+bkey(t.Subject))||new Set()).size>=5) k="S";
    const key=[t.AccountId,t.ActivityDate,t.Owner&&t.Owner.Name,(t.Subject||"").toLowerCase().replace(/^email: *|\[meticulate\] *|\[lemlist\] */g,"").trim(),k].join("|");
    if (seen.has(key)) continue; seen.add(key); const m=out.get(t.AccountId)||{}; m[k]=(m[k]||0)+1; out.set(t.AccountId,m);
    if ((k==="P"||k==="H"||k==="L") && t.Owner && t.Owner.Name){ const pp=ppl.get(t.AccountId)||{}; pp[t.Owner.Name]=(pp[t.Owner.Name]||0)+1; ppl.set(t.AccountId,pp); } }
  return {out,ppl}; }
function asObj(p){ if (typeof p==="string"){ try{ return JSON.parse(p); }catch(e){ return null; } } return p; }
/* people per account from Contact (fields readable by Salesforce admins only; others keep the snapshot counts) */
async function contactCounts(where){
  const m=new Map(); let last="";
  for(;;){
    const p=asObj(await q("SELECT AccountId, COUNT(Id) n FROM Contact WHERE AccountId != null AND ("+where+")"+(last?" AND AccountId > '"+last+"'":"")+" GROUP BY AccountId ORDER BY AccountId LIMIT 2000"));
    if (!p || !Array.isArray(p.records)) throw {code:"upstream_error",message:"unexpected answer from Salesforce"};
    for (const r of p.records) m.set(r.AccountId, Number(r.n)||0);
    if (p.records.length<2000) break;
    last=p.records[p.records.length-1].AccountId;
    if (!/^[a-zA-Z0-9]{15,18}$/.test(last)) throw {code:"upstream_error",message:"unexpected record id"};
  }
  return m;
}
/* when the account's opportunity moved to Nurture (stage history) or was lost / died (close date) */
async function pagedRows(soql){
  const out=[]; let last="";
  for(;;){
    const p=asObj(await q(soql+(last?" AND Id > '"+last+"'":"")+" ORDER BY Id LIMIT 2000"));
    if (!p || !Array.isArray(p.records)) throw {code:"upstream_error",message:"unexpected answer from Salesforce"};
    out.push(...p.records); if (p.records.length<2000) break;
    last=p.records[p.records.length-1].Id; if (!/^[a-zA-Z0-9]{15,18}$/.test(last)) throw {code:"upstream_error",message:"unexpected record id"};
  }
  return out;
}
async function oppDates(){
  const opps=await pagedRows("SELECT Id, AccountId, Name, StageName, CloseDate, LastStageChangeDate, Owner.Name, Owner.IsActive FROM Opportunity WHERE StageName IN ('Nurture','Dead','Closed Lost','Not Renewed')");
  const hist=await pagedRows("SELECT Id, OpportunityId, StageName, CreatedDate FROM OpportunityHistory WHERE Opportunity.StageName = 'Nurture'");
  const H=new Map(); for(const r of hist){ if(!H.has(r.OpportunityId)) H.set(r.OpportunityId,[]); H.get(r.OpportunityId).push(r); }
  const A=new Map();
  for (const o of opps){
    const a=A.get(o.AccountId)||{}; A.set(o.AccountId,a);
    if (o.StageName==="Nurture"){
      const rows=(H.get(o.Id)||[]).sort((x,y)=>x.CreatedDate.localeCompare(y.CreatedDate)); let d=null;
      for (let i=rows.length-1;i>=0;i--){ if(rows[i].StageName==="Nurture") d=rows[i].CreatedDate; else break; }
      d=(d||o.LastStageChangeDate||"").slice(0,10)||null;
      if (d && (!a.nd || d>a.nd)){ a.nd=d; a.ndn=o.Name; a.nOw=o.Owner&&o.Owner.Name; a.nOa=!!(o.Owner&&o.Owner.IsActive); }
    } else if (o.CloseDate && (!a.dd || o.CloseDate>a.dd)){ a.dd=o.CloseDate; a.ds=o.StageName; a.ddn=o.Name; a.dOw=o.Owner&&o.Owner.Name; a.dOa=!!(o.Owner&&o.Owner.IsActive); }
  }
  return A;
}
async function gsAssignments(){
  const w="Account.TAM_Bucket__c IN ('Contacted - Nurturing','Contacted, no near-term intent')";
  const C=asObj(await q("SELECT AccountId, Growth_Strategist__r.Name gname FROM Contact WHERE "+w+" AND Growth_Strategist__c != null GROUP BY AccountId, Growth_Strategist__r.Name LIMIT 2000"));
  const T=asObj(await q("SELECT AccountId, User.Name FROM AccountTeamMember WHERE "+w+" LIMIT 2000"));
  const FU=asObj(await q("SELECT AccountId, Follow_up_Growth_Strategist__c fu FROM Contact WHERE "+w+" AND Follow_up_Growth_Strategist__c != null GROUP BY AccountId, Follow_up_Growth_Strategist__c LIMIT 2000"));
  const gc=new Map(), tm=new Map(), gf=new Map();
  const full=v=>GS_TEAM.find(n=>n===v||n.split(" ")[0]===v)||v; const put=(m,a,n)=>{ if(!a||!n) return; if(!m.has(a)) m.set(a,[]); if(!m.get(a).includes(n)) m.get(a).push(n); };
  for (const r of (C&&C.records)||[]) put(gc,r.AccountId,r.gname);
  for (const r of (T&&T.records)||[]) put(tm,r.AccountId,r.User&&r.User.Name);
  for (const r of (FU&&FU.records)||[]) put(gf,r.AccountId,full(r.fu));
  return {gc,tm,gf};
}
async function gsTouches(){
  const names=GS_TEAM.map(n=>"'"+n.replace(/'/g,"\\'")+"'").join(",");
  const w="Account.TAM_Bucket__c IN ('Contacted - Nurturing','Contacted, no near-term intent') AND Owner.Name IN ("+names+") AND ActivityDate = LAST_N_DAYS:90 AND ActivityDate <= TODAY";
  const T=await pagedRows("SELECT Id, AccountId, Owner.Name, ActivityDate, Subject FROM Task WHERE "+w);
  const E=await pagedRows("SELECT Id, AccountId, Owner.Name, ActivityDate, Subject FROM Event WHERE "+w);
  const A=new Map();
  const add=(a,n,d)=>{ if(!a||!n||!d) return; const m=A.get(a)||new Map(); A.set(a,m); if(!m.has(n)||d>m.get(n)) m.set(n,d); };
  for (const t of T) if (gsTouchSubject(t.Subject)) add(t.AccountId,t.Owner&&t.Owner.Name,t.ActivityDate);
  for (const e of E) if (gsEventOk(e.Subject)) add(e.AccountId,e.Owner&&e.Owner.Name,e.ActivityDate);
  const out=new Map(); for (const [a,m] of A) out.set(a,[...m.entries()].sort((x,y)=>y[1].localeCompare(x[1])).map(([n,d])=>({n,d}))); return out;
}
async function run(){
  const ALL=JSON.parse(fs.readFileSync(PREV,"utf8")); const old=new Map(ALL.map(r=>[r.id,r]));
  const rows=[]; let last=""; const size=2000; const notes=[];
  for(;;){
    const p=asObj(await q("SELECT "+FIELDS+" FROM Account WHERE "+SCOPE+(last?" AND Id > '"+last+"'":"")+" ORDER BY Id LIMIT "+size));
    if (!p || !Array.isArray(p.records)) throw new Error("unexpected answer for accounts");
    for (const r of p.records) rows.push(fromSf(r));
    if (p.records.length<size) break;
    last=p.records[p.records.length-1].Id;
  }
  const keep=(keys,why)=>{ for (const r of rows){ const o=old.get(r.id)||{}; for (const k of keys) r[k]= (o[k]!==undefined? o[k] : (k==="pe"||k==="pm"?0:null)); } notes.push(why); };
  const step=async (fn,keys,why)=>{ try{ await fn(); }catch(e){ if (e instanceof Need) throw e; keep(keys,why+": "+e.message); } };
  await step(async()=>{ const pe=await contactCounts("Last_Reply__c = LAST_N_DAYS:90 OR Last_Meeting__c = LAST_N_DAYS:90");
      const pm=await contactCounts("Last_Email_Sent__c = LAST_N_DAYS:90"); for (const r of rows){ r.pe=pe.get(r.id)||0; r.pm=pm.get(r.id)||0; } },["pe","pm"],"people per account kept from previous snapshot");
  await step(async()=>{ const A=await oppDates(); for (const r of rows){ const a=A.get(r.id)||{}; r.nd=a.nd||null; r.ndn=a.ndn||null; r.dd=a.dd||null; r.ds=a.ds||null; r.ddn=a.ddn||null;
      const own=a.nOw?[a.nOw,a.nOa]:a.dOw?[a.dOw,a.dOa]:[null,null]; r.dow=own[0]; r.doa=own[1]; } },["nd","ndn","dd","ds","ddn","dow","doa"],"opportunity stage dates kept");
  await step(async()=>{ const CE=await pagedRows("SELECT Id, AccountId, Last_Reply__c, Last_Meeting__c FROM Contact WHERE AccountId != null AND Account.TAM_Bucket__c IN ('Contacted - Nurturing','Contacted, no near-term intent') AND (Last_Reply__c != null OR Last_Meeting__c != null)");
      const m=new Map(); for(const c of CE){ const d=[c.Last_Reply__c,c.Last_Meeting__c].filter(Boolean).sort().pop(); if(!m.has(c.AccountId)) m.set(c.AccountId,[]); m.get(c.AccountId).push(d); }
      for (const r of rows) r.ced=(m.get(r.id)||[]).sort(); },["ced"],"contact engagement dates kept");
  await step(async()=>{ const TM=await touches90(rows); for (const r of rows){ r.ptc=TM.out.get(r.id)||{}; r.ptp=TM.ppl.get(r.id)||{}; } },["ptc","ptp"],"outreach breakdown kept");
  await step(async()=>{ const G=await gsTouches(); for (const r of rows) r.gst=G.get(r.id)||null; },["gst"],"growth strategist activity kept");
  await step(async()=>{ const {gc,tm,gf}=await gsAssignments(); for (const r of rows){ r.gsc=gc.get(r.id)||null; r.gtm=tm.get(r.id)||null; r.gsf=gf.get(r.id)||null; } },["gsc","gtm","gsf"],"growth strategist assignments kept");
  fs.mkdirSync(OUT,{recursive:true});
  fs.writeFileSync(path.join(OUT,"accounts.json"),"[\n"+rows.map(r=>JSON.stringify(r)).join(",\n")+"\n]\n");
  const meta={snapshot_at:new Date().toISOString().slice(0,16)+":00Z",accounts:rows.length,notes};
  fs.writeFileSync(path.join(OUT,"meta.json"),JSON.stringify(meta)+"\n");
  console.log("DONE "+JSON.stringify(meta));
}
run().catch(e=>{ if (e instanceof Need){ console.log("NEED "+e.f+" "+e.s); process.exit(3); } console.error(e); process.exit(1); });
