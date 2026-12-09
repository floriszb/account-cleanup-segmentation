"""Round-3 edits to the TAM Explorer page (phase7/tam_app/index.html)."""
fn = '/home/user/account-cleanup-segmentation/phase7/tam_app/index.html'
s = open(fn).read()
R = [
    # remove sidebar footer text and ARR wording
    ('      <div class="sb-foot" id="sbfoot">Firmographic data only. No ARR, contract values or opportunity details.</div>\n', ''),
    (' It holds no ARR, contract values or opportunity details.', ''),
    ('"annual revenue, not ARR"', '"annual company revenue"'),
    # strategy page
    ('      <section class="page" id="pg-accounts" hidden></section>',
     '      <section class="page" id="pg-strategy" hidden></section>\n      <section class="page" id="pg-accounts" hidden></section>'),
    ('             ["accounts","Account list",',
     '             ["strategy","Strategy",\'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>\'],\n             ["accounts","Account list",'),
    ('{overview:"Overview",accounts:"Accounts",notes:"About"}[k]',
     '{overview:"Overview",strategy:"Strategy",accounts:"Accounts",notes:"About"}[k]'),
    ('  if (PAGE==="accounts") renderAccounts();',
     '  if (PAGE==="strategy") renderStrategy();\n  if (PAGE==="accounts") renderAccounts();'),
    # Account Type label
    ('{k:"type",  label:"Type",', '{k:"type",  label:"Account Type",'),
    ('{k:"type",l:"Type"}', '{k:"type",l:"Account Type"}'),
    ('"Salesforce Id","Account","Type",', '"Salesforce Id","Account","Account Type",'),
    ('Every Salesforce account whose Type is', 'Every Salesforce account whose Account Type is'),
    ('Type is Prospect, Customer or Former Customer</span>', 'Account Type is Prospect, Customer or Former Customer</span>'),
    # strategy values
    ('{k:"strat", label:"Strategy",      order:["Surround","Replace","No focus","None","Out of scope"]},',
     '{k:"strat", label:"Strategy",      order:["Surround","Replace","No focus"]},'),
    # revenue source
    ('{k:"revsrc",label:"Revenue source",order:["Reported","Estimate","Unknown","Not labelled"], more:true},',
     '{k:"revsrc",label:"Revenue source",order:["Reported","Estimate","Source not recorded","No revenue figure"], more:true},'),
    ('revsrc:r.revsrc||"Not labelled"', 'revsrc:srcLabel(r)'),
    ('function ownerLabel(o){',
     'function srcLabel(r){ if(!(r.rev>0)) return "No revenue figure"; return (r.revsrc==="Reported"||r.revsrc==="Estimate") ? r.revsrc : "Source not recorded"; }\n'
     'function ownerName(o){ return o==="Floris Bakker" ? "Not assigned" : ownerLabel(o); }\nfunction ownerLabel(o){'),
    # owner = Floris -> Not assigned
    ('owner:ownerLabel(r.owner),', 'owner:ownerName(r.owner),'),
    ('row.append(h("td",null,r.owner?ownerLabel(r.owner):"—"));', 'row.append(h("td",null,r.owner?ownerName(r.owner):"—"));'),
    ('r.tam,r.tl,r.owner?ownerLabel(r.owner):"",', 'r.tam,r.tl,r.owner?ownerName(r.owner):"",'),
    ('r.rev>0?Math.round(r.rev):"",r.revsrc,', 'r.rev>0?Math.round(r.rev):"",srcLabel(r),'),
    ('else if (c.k==="revsrc") row.append(h("td",null,v?h("span",{class:"pill"+(v==="Reported"?" pill--ok":v==="Estimate"?" pill--warn":"")},v):"—"));',
     'else if (c.k==="revsrc"){ const L=r._v.revsrc; row.append(h("td",null,(L==="Reported"||L==="Estimate")?h("span",{class:"pill"+(L==="Reported"?" pill--ok":" pill--warn")},L):(L==="Source not recorded"?L:"—"))); }'),
    ('widget("w--6","Account owner","“(left)” marks owners who have left Lyric", bars("owner",R,{limit:15})),',
     'widget("w--6","Account owner","“Not assigned” = no owner yet", bars("owner",R,{limit:15})),'),
    # notes
    ('Strategy follows tier: Whale and Orca are Surround, Swordfish is Replace, Plankton is None; retail under $5B is No focus; Out of ICP is Out of scope; strategy stays blank while revenue is missing.',
     'Strategy follows tier: Whale and Orca are Surround, Swordfish is Replace, and everything else is No focus (Plankton, retail under $5B, Out of ICP, and accounts with no revenue yet). See the Strategy page.'),
    ('    h("p",null,"Retail companies under $5B revenue carry the strategy “No focus”. The Coca-Cola bottler universe is parked and keeps its current values."),\n',
     '    h("p",null,"The Coca-Cola bottler universe is parked and keeps its current values."),\n'),
    ('h("p",null,"Reported: taken from a filing or the company\'s own published figure ("+fmtN(src.get("Reported")||0)+"). Estimate: a researched estimate ("+fmtN(src.get("Estimate")||0)+"). Unknown: a figure exists but its origin could not be traced ("+fmtN(src.get("Unknown")||0)+"). Not labelled: the source has not been recorded yet ("+fmtN(src.get("Not labelled")||0)+"); treat these figures as indicative."),',
     'h("p",null,"Reported: taken from a filing or the company\'s own published figure ("+fmtN(src.get("Reported")||0)+"). Estimate: a researched estimate ("+fmtN(src.get("Estimate")||0)+"). Source not recorded: the account has a revenue figure, mostly from older bulk imports, but where it came from was never written down ("+fmtN(src.get("Source not recorded")||0)+"); treat these figures as indicative. No revenue figure: no revenue in Salesforce yet ("+fmtN(src.get("No revenue figure")||0)+")."),'),
    ('h("p",null,"Owners and growth strategists marked “(left)” have left Lyric; their accounts need reassigning."),',
     'h("p",null,"“Not assigned” means the account sits with Floris Bakker as holding owner and has no account owner yet. “None assigned” under growth strategist means no strategist."),'),
]
for a, b in R:
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)

# KPI tiles: tiers then strategies, smaller
a = s[s.index('  g.append(\n    kpi("Accounts"'):s.index('  g.append(\n    widget("w--8","Tier by industry"')]
b = '''  const stile=(name,meta)=>tile(name, fmtN(sc.get(name)||0), meta, ()=>toggle("strat",name,true), "st");
  g.append(h("div",{class:"kpis"},
    tile("Accounts", fmtN(n), TOP? fmtN(hidden)+" units folded into groups" : "groups and units"),
    tile("Whale", fmtN(tc.get(TL.Whale)||0), "$10B+ · "+pct(tc.get(TL.Whale)||0,n), ()=>toggle("tier",TL.Whale,true)),
    tile("Orca", fmtN(tc.get(TL.Orca)||0), "$5–10B · "+pct(tc.get(TL.Orca)||0,n), ()=>toggle("tier",TL.Orca,true)),
    tile("Swordfish", fmtN(tc.get(TL.Swordfish)||0), "$1–5B · "+pct(tc.get(TL.Swordfish)||0,n), ()=>toggle("tier",TL.Swordfish,true)),
    tile("Plankton", fmtN(tc.get(TL.Plankton)||0), "<$1B · "+pct(tc.get(TL.Plankton)||0,n), ()=>toggle("tier",TL.Plankton,true)),
    stile("Surround","Whale + Orca"),
    stile("Replace","Swordfish"),
    stile("No focus","Plankton, small retail, out of ICP")
  ));
'''
s = s.replace(a, b)
s = s.replace('function kpi(label, val, meta, onclick){', '''function tile(label, val, meta, onclick, cls){
  return h("div",{class:"w kt"+(cls?" "+cls:"")},h("div",{class:"kpi"+(onclick?" click":""),onclick,title:onclick?"Click to filter":null},
    h("div",{class:"kpi-lbl"},label),h("div",{class:"kpi-val"},val),h("div",{class:"kpi-meta"},meta)));
}
function kpi(label, val, meta, onclick){''', 1)
css = '''.kpi-meta{font-size:12px;color:var(--text-subtle)}
.kpis{grid-column:span 12;display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:10px}
.kpis .kpi{padding:10px 12px;gap:2px}
.kpis .kpi-lbl{font-size:12px;font-weight:500}
.kpis .kpi-val{font-size:20px}
.kpis .kpi-meta{font-size:11px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kpis .st{border-top:2px solid var(--primary)}
.scard ul{margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55;color:var(--text-helper)}
.scard .big{font-size:24px;font-weight:600;color:var(--text-default)}
.scard .rule{font-size:13px;color:var(--text-default);font-weight:500;margin-top:8px}
.sx{border-collapse:collapse;font-size:13px;width:100%}
.sx th,.sx td{border:1px solid var(--border-default);padding:6px 10px;text-align:right;color:var(--text-helper)}
.sx th:first-child,.sx td:first-child{text-align:left}
.sx th{background:var(--surface-elevated);font-weight:500}'''
assert s.count('.kpi-meta{font-size:12px;color:var(--text-subtle)}') == 1
s = s.replace('.kpi-meta{font-size:12px;color:var(--text-subtle)}', css)
s = s.replace('@media (max-width:1100px){', '@media (max-width:1100px){\n  .kpis{grid-template-columns:repeat(4,minmax(0,1fr))}', 1)
s = s.replace('@media (max-width:640px){', '@media (max-width:640px){\n  .kpis{grid-template-columns:repeat(2,minmax(0,1fr))}', 1)

strategy_js = '''/* ---------- strategy page (Sean's board memo, Aug 2026; retail note 3 Dec 2026) ---------- */
function renderStrategy(){
  const pg=document.getElementById("pg-strategy"); pg.textContent="";
  const R=VIEW, sc=counts(R,"strat");
  const rev=new Map(); for(const r of R){ const k=r._v.strat; rev.set(k,(rev.get(k)||0)+(r.rev>0?r.rev:0)); }
  const card=(name,rule,items)=>widget("w--4 scard",name,"",h("div",null,
    h("div",{class:"big"},fmtN(sc.get(name)||0)+" accounts"),
    h("div",{class:"kpi-meta"},"combined annual revenue "+fmtRev(rev.get(name)||0)),
    h("div",{class:"rule"},rule),
    h("ul",null,items.map(t=>h("li",null,t))),
    h("button",{class:"fbtn",style:"margin-top:10px",onclick:()=>{F.strat.clear();F.strat.add(name);pageNo=0;go("accounts");}},"Show these accounts")));
  const g=h("div",{class:"grid"});
  g.append(widget("","Account strategy","from Sean's board memo (August 2026)",h("div",{class:"notes"},
    h("p",null,"Tier comes from the account's own revenue, and tier picks the strategy. Every proposal and every list should fit this. Counts follow the filters at the top."))));
  g.append(
    card("Surround","Whale ($10B+) and Orca ($5–10B)",[
      "Network modeling outbound runs at Whale and Orca only.",
      "Coverage of Whales and Orcas should be close to 100%, and for each account we want to know what it runs today.",
      "When a surround use case lands, it is taken to the rest of that industry (an industry wave)."]),
    card("Replace","Swordfish ($1–5B)",[
      "Replace play for mid-size companies.",
      "Network modeling: no outbound here; smaller modeling accounts are taken when they come inbound."]),
    card("No focus","Plankton (<$1B), retail under $5B, Out of ICP",[
      "Plankton: no outbound strategy.",
      "Retail under $5B is not a focus, but not a hard no: no outbound and no enrichment spend, inbound interest is welcome. Many of these retailers want merchandise, assortment and demand planning plus supply chain planning in one deal, and Lyric is not strong there yet.",
      "Retail means Grocery & Food Retail; Fashion, Apparel & Footwear; Hardlines & Home Improvement; E-commerce & Marketplace; Restaurants/QSR. Distributors and Food Distribution are not retail.",
      "Out of ICP accounts and accounts without a revenue figure also show as No focus."])
  );
  const tiers=Object.values(TL), strats=["Surround","Replace","No focus"];
  const m=new Map(); for(const r of R){ const k=r._v.tier+"|"+r._v.strat; m.set(k,(m.get(k)||0)+1); }
  const t=h("table",{class:"sx"},h("tr",null,h("th",null,"Tier"),strats.map(x=>h("th",null,x)),h("th",null,"Total")));
  for(const ti of tiers){ const tot=strats.reduce((a,x)=>a+(m.get(ti+"|"+x)||0),0); if(!tot) continue;
    t.append(h("tr",null,h("td",null,ti),strats.map(x=>h("td",null,fmtN(m.get(ti+"|"+x)||0))),h("td",null,fmtN(tot)))); }
  g.append(widget("w--6","Tier by strategy","accounts in view",h("div",{class:"mxwrap"},t)),
           widget("w--6","Surround and Replace by region","accounts in view",bars("region",R.filter(r=>r._v.strat!=="No focus"))));
  pg.append(g);
}

/* ---------- notes ---------- */'''
assert s.count('/* ---------- notes ---------- */') == 1
s = s.replace('/* ---------- notes ---------- */', strategy_js)
open(fn, 'w').write(s)
print('ok')
