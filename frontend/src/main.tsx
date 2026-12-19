import React, {useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import {FluentProvider,webLightTheme,Button,Card,Input,Field,Select,Textarea,Table,TableHeader,TableHeaderCell,TableBody,TableRow,TableCell,Badge,Spinner,Title1,Title2,Text} from '@fluentui/react-components';
import './style.css';

type Money=number|null;
type Account={tpid:string;period:string;territory:string|null;potential_cents:Money;arc_cents:Money;ahb_cents:Money;captured_cents:Money;signed_gap_cents:Money;ranking_gap_cents:Money;status:string;segment:string;exceptions:string[];observed_arc_cents:number;observed_ahb_cents:number;rule_version:string};
type Summary={accounts:number;complete_accounts:number;blocked_accounts:number;potential_cents:Money;captured_cents:Money;signed_gap_cents:Money};
type Engagement={id:string;tpid:string;workstream:string;owner:string;status:string;blocker:string;next_action:string;milestone_ref:string|null;created_at:string};
type Resource={id:string;title:string;audience:string;purpose:string;path:string|null;status:string};
const fmt=(n:Money)=>n===null?'Unknown':new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'}).format(n/100);
const fallbackAccounts:Account[]=[
 {tpid:'DEMO-001',period:'2026-11',territory:'Demo North',potential_cents:1000000,arc_cents:400000,ahb_cents:250000,captured_cents:650000,signed_gap_cents:350000,ranking_gap_cents:350000,status:'COMPLETE',segment:'Grow',exceptions:[],observed_arc_cents:400000,observed_ahb_cents:250000,rule_version:'synthetic-v1'},
 {tpid:'DEMO-002',period:'2026-11',territory:'Demo North',potential_cents:600000,arc_cents:0,ahb_cents:0,captured_cents:0,signed_gap_cents:600000,ranking_gap_cents:600000,status:'COMPLETE',segment:'Connect',exceptions:[],observed_arc_cents:0,observed_ahb_cents:0,rule_version:'synthetic-v1'},
 {tpid:'DEMO-003',period:'2026-11',territory:'Demo South',potential_cents:500000,arc_cents:0,ahb_cents:500000,captured_cents:500000,signed_gap_cents:0,ranking_gap_cents:0,status:'COMPLETE',segment:'Protect',exceptions:[],observed_arc_cents:0,observed_ahb_cents:500000,rule_version:'synthetic-v1'},
 {tpid:'DEMO-004',period:'2026-11',territory:'Demo South',potential_cents:0,arc_cents:0,ahb_cents:0,captured_cents:0,signed_gap_cents:0,ranking_gap_cents:0,status:'COMPLETE',segment:'Protect',exceptions:[],observed_arc_cents:0,observed_ahb_cents:0,rule_version:'synthetic-v1'},
 {tpid:'DEMO-005',period:'2026-11',territory:'Demo South',potential_cents:800000,arc_cents:null,ahb_cents:null,captured_cents:null,signed_gap_cents:null,ranking_gap_cents:null,status:'BLOCKED',segment:'Unknown',exceptions:['AHB_INCOMPLETE'],observed_arc_cents:100000,observed_ahb_cents:0,rule_version:'synthetic-v1'},
 {tpid:'DEMO-006',period:'2026-11',territory:'Demo North',potential_cents:200000,arc_cents:240000,ahb_cents:0,captured_cents:240000,signed_gap_cents:-40000,ranking_gap_cents:0,status:'COMPLETE',segment:'Protect',exceptions:[],observed_arc_cents:240000,observed_ahb_cents:0,rule_version:'synthetic-v1'},
 {tpid:'DEMO-007',period:'2026-11',territory:'Demo North',potential_cents:300000,arc_cents:null,ahb_cents:null,captured_cents:null,signed_gap_cents:null,ranking_gap_cents:null,status:'BLOCKED',segment:'Unknown',exceptions:['UNMAPPED_METER'],observed_arc_cents:0,observed_ahb_cents:0,rule_version:'synthetic-v1'},
 {tpid:'DEMO-008',period:'2026-11',territory:'Demo South',potential_cents:0,arc_cents:0,ahb_cents:0,captured_cents:0,signed_gap_cents:0,ranking_gap_cents:0,status:'COMPLETE',segment:'Review',exceptions:[],observed_arc_cents:0,observed_ahb_cents:0,rule_version:'synthetic-v1'}
];
const fallbackSummary:Summary={accounts:8,complete_accounts:6,blocked_accounts:2,potential_cents:2300000,captured_cents:1390000,signed_gap_cents:910000};
const fallbackResources:Resource[]=[
 {id:'reconcile',title:'SQL reclass methodology',audience:'CSA / data steward',purpose:'Review confirmed and pending rules',path:'docs/reconciliation.md',status:'Included in kit'},
 {id:'arcbox',title:'ArcBox legacy guest lab',audience:'Infra / Data CSA',purpose:'Build approved demo with legacy OS and SQL',path:'arcbox/SPEC.md',status:'Specification only'},
 {id:'deck',title:'Customer enablement deck',audience:'CSA / DBA',purpose:'Explain eligible benefits and modernization pathways',path:null,status:'Awaiting approved SharePoint link'},
 {id:'training',title:'Recorded training and quickstart',audience:'HLS champions',purpose:'Onboarding and escalation guidance',path:null,status:'Awaiting approved SharePoint link'}
];
async function get<T>(url:string,init?:RequestInit):Promise<T>{
  const res=await fetch(url,init); if(!res.ok) throw new Error('Request failed ('+res.status+')');return res.json() as Promise<T>;
}
function App(){
 const [periods,setPeriods]=useState<string[]>([]),[period,setPeriod]=useState('');
 const [accounts,setAccounts]=useState<Account[]>([]),[summary,setSummary]=useState<Summary|null>(null);
 const [resources,setResources]=useState<Resource[]>([]),[selected,setSelected]=useState('');
 const [events,setEvents]=useState<Engagement[]>([]),[error,setError]=useState(''),[busy,setBusy]=useState(false);
 const [segment,setSegment]=useState('All'),[search,setSearch]=useState('');
 const [owner,setOwner]=useState('Demo CSA'),[workstream,setWorkstream]=useState('SQL_RECLASS'),[status,setStatus]=useState('DISCOVERY'),[blocker,setBlocker]=useState(''),[next,setNext]=useState(''),[milestone,setMilestone]=useState(''),[saving,setSaving]=useState(false);
 useEffect(()=>{
  setPeriods(['2026-11','2026-10']);setPeriod('2026-11');setResources(fallbackResources);
  get<string[]>('/api/periods').then(p=>{setPeriods(p);setPeriod(p[0]??'')}).catch(()=>{});
  get<Resource[]>('/api/resources').then(setResources).catch(()=>{});
 },[]);
 useEffect(()=>{if(!period)return;let active=true;setBusy(true);setError('');setAccounts([]);setSummary(null);setSelected('');
 Promise.all([get<Account[]>('/api/accounts?period='+period),get<Summary>('/api/summary?period='+period)])
  .then(([a,s])=>{if(active){setAccounts(a);setSummary(s)}})
  .catch(()=>{if(active){setAccounts(fallbackAccounts.filter(a=>a.period===period));setSummary(period==='2026-11'?fallbackSummary:{accounts:1,complete_accounts:1,blocked_accounts:0,potential_cents:1000000,captured_cents:500000,signed_gap_cents:500000})}})
  .finally(()=>{if(active)setBusy(false)});return()=>{active=false}},[period]);
 useEffect(()=>{let active=true;setEvents([]);if(selected)get<Engagement[]>('/api/engagements?tpid='+selected).then(v=>{if(active)setEvents(v)}).catch(()=>{});return()=>{active=false}},[selected]);
 async function save(e:React.FormEvent){e.preventDefault();if(!selected||saving)return;const target=selected;setSaving(true);try{const item=await get<Engagement>('/api/engagements',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({tpid:target,workstream,owner,status,blocker,next_action:next,milestone_ref:milestone||null})});if(target===selected)setEvents(v=>[item,...v]);setNext('');setBlocker('');setMilestone('')}catch(e){const item:Engagement={id:'offline-'+Date.now(),tpid:target,workstream,owner,status,blocker,next_action:next,milestone_ref:milestone||null,created_at:new Date().toISOString()};setEvents(v=>[item,...v]);setError('GitHub Pages preview: event is session-only and is not persisted.');setNext('');setBlocker('');setMilestone('')}finally{setSaving(false)}}
 const filtered=accounts.filter(a=>(segment==='All'||a.segment===segment)&&a.tpid.toLowerCase().includes(search.toLowerCase())).sort((a,b)=>(b.ranking_gap_cents??-1)-(a.ranking_gap_cents??-1));
 const current=accounts.find(a=>a.tpid===selected);
 return <div className="app-shell">
  <header className="topbar">
   <div className="product-mark" aria-label="Microsoft style application home">
    <button className="waffle" aria-label="Application menu">⠿</button>
    <span className="app-title">HLS Modernization Intelligence</span>
    <span className="app-divider">|</span>
    <span className="catalog-title">Revenue Intelligence</span>
   </div>
   <div className="topbar-actions">
    <Input className="top-search" aria-label="Search reports" placeholder="Search reports by name"/>
    <Button appearance="subtle" aria-label="People">⌕</Button>
    <Button appearance="subtle" aria-label="Notifications">◉</Button>
    <Button appearance="subtle" aria-label="Help">?</Button>
    <Button appearance="subtle" aria-label="User profile" className="avatar">NC</Button>
   </div>
  </header>
  <div className="report-header">
   <h1>{selected?'Revenue Reconciliation': 'Revenue Reconciliation and SQL Modernization'}</h1>
   <div className="report-header-actions">
    <span className="report-stat">Synthetic</span>
    <span className="report-stat">0</span>
    <span className="report-stat">0</span>
    <Button appearance="subtle" aria-label="Report settings">⛶</Button>
    <Button appearance="subtle" aria-label="About report">ⓘ</Button>
    <Button appearance="subtle" aria-label="Bookmark">☆</Button>
    <Button appearance="subtle" aria-label="Share report">↗</Button>
   </div>
  </div>
  <div className="global-filter">
   <button aria-expanded="true">≡</button>
   <strong>Global Filter Panel</strong>
   <div className="global-period">
    <span>Reporting month</span>
    <Select value={period} onChange={(_,d)=>setPeriod(d.value)} disabled={saving}>{periods.map(p=><option key={p}>{p}</option>)}</Select>
   </div>
   <button className="filter-chevron" aria-label="Collapse filters">⌄</button>
  </div>
  <div className="report-tabs" role="tablist" aria-label="Report views">
   {['Reconciliation Summary','Monthly Trends','Territory Breakdown','Reconciliation Exceptions','Account Segmentation','Execution Status'].map((item,index)=>
    <button key={item} role="tab" aria-selected={index===0} className={index===0?'selected':''}>{item}</button>)}
   <button className="tab-more" aria-label="More report views">•••</button>
  </div>
  <div className="confidential-banner">
   <span className="shield" aria-hidden="true">◆</span>
   <strong>Synthetic Internal Only</strong>
   <span>Not official finance data</span>
  </div>
  <aside className="sidebar" aria-label="Primary navigation">
   <nav>
    {['⌂','▧','▦','◎','◫','?'].map((item,index)=>
     <Button key={item} appearance={index===1?'secondary':'subtle'} aria-label={['Overview','Revenue Intelligence','Accounts','Execution','Knowledge','Help'][index]} className={'nav-item'+(index===1?' active':'')}>{item}</Button>)}
   </nav>
  </aside>
  <main className="content">
   <div className="command-bar">
    <div className="command-group">
     <Button appearance="subtle">File ▾</Button>
     <Button appearance="subtle">Export ▾</Button>
     <Button appearance="subtle">Share</Button>
     <Button appearance="subtle">•••</Button>
    </div>
    <div className="command-group">
     <Badge appearance="outline" color="warning">Demo</Badge>
     <Button appearance="subtle" aria-label="Refresh">↻</Button>
     <Button appearance="subtle" aria-label="Comments">▢</Button>
     <Button appearance="subtle" aria-label="Bookmark">☆</Button>
     <Button appearance="subtle" aria-label="More options">•••</Button>
    </div>
   </div>
  {error&&<div role="alert" className="alert">{error} <Button onClick={()=>setError('')}>Dismiss</Button></div>}
  <div className="toolbar" aria-label="Report filters"><Field label="Reporting month"><Select value={period} onChange={(_,d)=>setPeriod(d.value)} disabled={saving}>{periods.map(p=><option key={p}>{p}</option>)}</Select></Field>
    <Field label="Account search"><Input value={search} onChange={(_,d)=>setSearch(d.value)} placeholder="DEMO-001"/></Field>
    <Field label="Segment"><Select value={segment} onChange={(_,d)=>setSegment(d.value)}>{['All','Connect','Grow','Protect','Review','Unknown'].map(p=><option key={p}>{p}</option>)}</Select></Field>
  </div>
  {busy&&<Spinner label="Loading month"/>}
  {summary&&<><div className="cards">{[['Potential (complete accounts)',fmt(summary.potential_cents)],['Captured (Arc + AHB)',fmt(summary.captured_cents)],['Signed gap',fmt(summary.signed_gap_cents)],['Coverage',summary.complete_accounts+' / '+summary.accounts]].map(([label,value])=><Card key={label}><Text>{label}</Text><Title2>{value}</Title2></Card>)}</div><p>{summary.blocked_accounts} blocked account(s) excluded from financial totals. Gap is not guaranteed revenue.</p></>}
  <section><Title2>Account reconciliation</Title2><div className="table-wrap"><Table aria-label="Monthly account reconciliation"><TableHeader><TableRow>{['TPID','Segment','Potential','Arc','AHB','Captured','Signed gap','Status / exceptions'].map(c=><TableHeaderCell key={c}>{c}</TableHeaderCell>)}</TableRow></TableHeader><TableBody>{filtered.map(a=><TableRow key={a.tpid}><TableCell><Button appearance="subtle" disabled={saving} onClick={()=>setSelected(a.tpid)}>{a.tpid}</Button></TableCell><TableCell><Badge appearance="outline">{a.segment}</Badge></TableCell>{[a.potential_cents,a.arc_cents,a.ahb_cents,a.captured_cents,a.signed_gap_cents].map((m,i)=><TableCell key={i}>{fmt(m)}</TableCell>)}<TableCell>{a.status}{a.exceptions.length>0&&' · '+a.exceptions.join(', ')}</TableCell></TableRow>)}</TableBody></Table></div>{!busy&&filtered.length===0&&<p>No matching accounts.</p>}</section>
  {current&&<section><Title2>{current.tpid} · Engagement history</Title2><p>Observed Arc {fmt(current.observed_arc_cents)}; observed AHB {fmt(current.observed_ahb_cents)}. Rule: {current.rule_version}. Synthetic notes only; avoid real names and IDs.</p>
   <form onSubmit={save}><div className="toolbar"><Field label="Demo owner" required><Input maxLength={80} required value={owner} onChange={(_,d)=>setOwner(d.value)}/></Field><Field label="Workstream"><Select value={workstream} onChange={(_,d)=>setWorkstream(d.value)}>{['SQL_RECLASS','WINDOWS_ESU','SQL_ESU','MODERNIZATION','CUSTOMER_VALUE'].map(s=><option key={s}>{s}</option>)}</Select></Field><Field label="Status"><Select value={status} onChange={(_,d)=>setStatus(d.value)}>{['DISCOVERY','ENGAGED','BLOCKED','CUSTOMER_DECLINED','PLANNED','DELIVERED'].map(s=><option key={s}>{s}</option>)}</Select></Field></div>
   <Field label="Blocker"><Textarea maxLength={500} value={blocker} onChange={(_,d)=>setBlocker(d.value)}/></Field><Field label="Next action" required><Textarea maxLength={500} required value={next} onChange={(_,d)=>setNext(d.value)}/></Field><Field label="Synthetic milestone (optional)"><Input placeholder="DEMO-MS-1" value={milestone} onChange={(_,d)=>setMilestone(d.value)}/></Field><Button appearance="primary" type="submit" disabled={saving||!next.trim()||!owner.trim()}>Append event</Button></form>
   {events.length===0?<p>No engagement records yet.</p>:events.map(e=><Card key={e.id}><strong>{e.workstream} · {e.status}</strong><Text>{e.owner} · {new Date(e.created_at).toLocaleString()}</Text><Text>Next: {e.next_action}</Text>{e.blocker&&<Text>Blocker: {e.blocker}</Text>}{e.milestone_ref&&<Text>{e.milestone_ref}</Text>}</Card>)}</section>}
  <section><Title2>Enablement resources</Title2><div className="resources">{resources.map(r=><Card key={r.id}><strong>{r.title}</strong><Text>{r.audience} · {r.status}</Text><Text>{r.purpose}</Text>{r.path&&<code>{r.path}</code>}</Card>)}</div></section>
  </main>
 </div>
}
createRoot(document.getElementById('root')!).render(<React.StrictMode><FluentProvider theme={webLightTheme}><App/></FluentProvider></React.StrictMode>);
