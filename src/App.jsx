import React, { Suspense, useMemo, useState } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { Float, Sparkles, Torus, Sphere, MeshDistortMaterial } from '@react-three/drei';
import { motion } from 'framer-motion';
import { Activity, ArrowUpRight, Bell, Bot, BrainCircuit, CheckCircle2, ChevronDown, CircleHelp, Command, Cpu, FileSearch, Gauge, GitBranch, LayoutDashboard, LifeBuoy, Menu, MessageSquare, MoreHorizontal, Network, Plus, Search, Send, Settings2, ShieldAlert, Sparkles as SparkleIcon, Zap } from 'lucide-react';
import * as THREE from 'three';

const agents = [
  { name: 'Supervisor', role: 'Task routing & delegation', color: '#a78bfa', icon: Network, status: 'Orchestrating', load: 78 },
  { name: 'Research', role: 'Knowledge retrieval', color: '#38bdf8', icon: FileSearch, status: 'Searching', load: 54 },
  { name: 'Analysis', role: 'Reasoning & validation', color: '#2dd4bf', icon: BrainCircuit, status: 'Ready', load: 32 },
  { name: 'Response', role: 'Customer communication', color: '#f472b6', icon: MessageSquare, status: 'Ready', load: 21 },
  { name: 'Escalation', role: 'Human review queue', color: '#fb923c', icon: ShieldAlert, status: 'Standby', load: 12 },
];
const cases = [
  { id: 'NX-2048', title: 'Unexpected renewal charge', customer: 'Olivia Chen', tag: 'Billing', priority: 'High', status: 'In progress', time: '2m ago', color: 'pink' },
  { id: 'NX-2047', title: 'Unable to access workspace', customer: 'Marcus Lee', tag: 'Technical', priority: 'Medium', status: 'Researching', time: '8m ago', color: 'blue' },
  { id: 'NX-2046', title: 'Request for data export', customer: 'Ava Patel', tag: 'Account', priority: 'Low', status: 'Resolved', time: '14m ago', color: 'green' },
];
function Core() {
  const group = React.useRef();
  useFrame(({ clock }) => { if (group.current) { group.current.rotation.y = clock.elapsedTime * .16; group.current.rotation.x = Math.sin(clock.elapsedTime * .25) * .12; } });
  return <group ref={group}>
    <Float speed={1.7} rotationIntensity={.25} floatIntensity={.5}>
      <Sphere args={[.78, 64, 64]}><MeshDistortMaterial color="#6556ed" emissive="#3520a8" emissiveIntensity={1.2} roughness={.18} metalness={.5} distort={.34} speed={2.2} /></Sphere>
      <Torus args={[1.12, .012, 12, 120]} rotation={[Math.PI / 2.5, .2, 0]}><meshBasicMaterial color="#49dcff" /></Torus>
      <Torus args={[1.32, .008, 12, 120]} rotation={[.7, Math.PI / 2.8, .3]}><meshBasicMaterial color="#b18cff" /></Torus>
      <Sphere args={[.13, 24, 24]} position={[.8, .65, .3]}><meshBasicMaterial color="#5cecff" /></Sphere>
    </Float>
  </group>;
}
function NeuralScene() {
  return <Canvas camera={{ position: [0, 0, 4.3], fov: 42 }} dpr={[1, 1.5]} gl={{ alpha: true, antialias: true }}>
    <ambientLight intensity={1.1} /><pointLight position={[3, 3, 4]} intensity={24} color="#70dfff" /><pointLight position={[-3, -2, 2]} intensity={18} color="#a855f7" />
    <Suspense fallback={null}><Core /><Sparkles count={90} scale={4.2} size={2.2} speed={.35} opacity={.75} color="#8bdfff" /></Suspense>
  </Canvas>;
}
function Metric({ icon: Icon, label, value, change, tone }) {
  return <motion.div whileHover={{ y: -4, scale: 1.015 }} className="metric glass">
    <div className="metric-top"><span className={'metric-icon ' + tone}><Icon size={17}/></span><span className="metric-change">{change}</span></div>
    <div className="metric-value">{value}</div><div className="metric-label">{label}</div>
  </motion.div>;
}
export default function App() {
  const [active, setActive] = useState('Overview');
  const [query, setQuery] = useState('');
  const [message, setMessage] = useState('');
  const [sent, setSent] = useState(false);\n  const [apiResult, setApiResult] = useState(null);\n  const [apiError, setApiError] = useState('');\n  const [sending, setSending] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const filtered = useMemo(() => cases.filter(c => (c.title + c.customer + c.id).toLowerCase().includes(query.toLowerCase())), [query]);
  const nav = [{ label: 'Overview', icon: LayoutDashboard }, { label: 'Agent network', icon: Network }, { label: 'Conversations', icon: MessageSquare }, { label: 'Knowledge base', icon: FileSearch }, { label: 'Analytics', icon: Gauge }];
  return <div className="app-shell">
    <aside className={'sidebar ' + (menuOpen ? 'open' : '')}>
      <div className="brand"><div className="brand-mark"><Command size={22}/></div><div><b>NEXUS<span>.AI</span></b><small>INTELLIGENCE OS</small></div></div>
      <div className="workspace"><div className="workspace-avatar">N</div><div><b>Nexus workspace</b><small>Enterprise plan</small></div><ChevronDown size={15}/></div>
      <div className="nav-caption">WORKSPACE</div>
      <nav>{nav.map(({label, icon: Icon}) => <button key={label} onClick={() => setActive(label)} className={'nav-item ' + (active === label ? 'selected' : '')}><Icon size={18}/><span>{label}</span>{label === 'Conversations' && <i>8</i>}</button>)}</nav>
      <div className="nav-caption tools-caption">SYSTEM</div>
      <button className="nav-item" onClick={() => setActive('Settings')}><Settings2 size={18}/>Settings</button>
      <div className="sidebar-bottom"><div className="upgrade-card"><div className="upgrade-orb"><SparkleIcon size={18}/></div><b>Unlock more intelligence</b><p>Scale your AI operations with advanced insights.</p><button onClick={() => setActive('Plans')}>Explore plans <ArrowUpRight size={14}/></button></div><div className="profile"><div className="profile-pic">SC</div><div><b>Shiva C.</b><small>Administrator</small></div><MoreHorizontal size={18}/></div></div>
    </aside>
    <main className="main-area">
      <header className="topbar"><div className="top-left"><button className="mobile-menu" onClick={() => setMenuOpen(!menuOpen)}><Menu/></button><span className="breadcrumb">Workspace</span><span className="slash">/</span><b>{active}</b></div><div className="top-actions"><div className="system-live"><span/> All systems operational</div><button className="icon-btn"><Search size={18}/></button><button className="icon-btn notification"><Bell size={18}/><i/></button><div className="top-avatar">SC</div></div></header>
      <div className="content">
        <section className="welcome-row"><div><div className="eyebrow"><span className="eyebrow-dot"/> YOUR AI OPERATIONS, IN SYNC</div><h1>Good morning, Shiva <span>✳</span></h1><p>Here's what's happening across your intelligent support network.</p></div><button className="primary-btn" onClick={() => setActive('Conversations')}><Plus size={17}/> New conversation</button></section>
        <section className="metrics-grid"><Metric icon={MessageSquare} label="Conversations handled" value="2,840" change="+12.8%" tone="violet"/><Metric icon={Zap} label="Avg. resolution time" value="1m 42s" change="-18.4%" tone="cyan"/><Metric icon={CheckCircle2} label="Resolution rate" value="94.6%" change="+3.2%" tone="green"/><Metric icon={Cpu} label="AI tokens processed" value="8.2M" change="+8.1%" tone="pink"/></section>
        <section className="hero-grid">
          <div className="core-card glass"><div className="section-head"><div><div className="eyebrow">LIVE ORCHESTRATION</div><h2>Neural command core</h2></div><span className="live-pill"><i/> LIVE</span></div><div className="core-stage"><div className="core-glow"/><div className="core-canvas"><NeuralScene/></div><div className="core-label"><span className="pulse-ring"/><b>NEXUS CORE</b><small>5 agents connected</small></div></div><div className="core-footer"><div><span className="muted">Active workflows</span><b>24</b></div><div><span className="muted">Avg. confidence</span><b>98.2%</b></div><div><span className="muted">Uptime</span><b>99.98%</b></div></div></div>
          <div className="agents-card glass"><div className="section-head"><div><div className="eyebrow">YOUR SPECIALIST TEAM</div><h2>Agent network</h2></div><button className="subtle-btn" onClick={() => setActive('Agent network')}>View all <ArrowUpRight size={14}/></button></div><div className="agent-list">{agents.map((a, i) => {const Icon=a.icon;return <motion.div key={a.name} initial={{opacity:0,x:12}} animate={{opacity:1,x:0}} transition={{delay:i*.07}} className="agent-row"><div className="agent-icon" style={{'--agent':a.color}}><Icon size={17}/></div><div className="agent-info"><b>{a.name}</b><small>{a.role}</small></div><div className="agent-state"><span className={a.status==='Ready'?'ready':a.status==='Standby'?'standby':'working'}/>{a.status}</div><div className="agent-load"><div><i style={{width:a.load+'%',background:a.color}}/></div><small>{a.load}%</small></div></motion.div>})}</div><div className="network-note"><Activity size={15}/><span>All agents are synchronized and responding normally.</span></div></div>
        </section>
        <section className="lower-grid">
          <div className="cases-card glass"><div className="section-head"><div><div className="eyebrow">INCOMING & RECENT</div><h2>Support queue <span className="count-badge">03</span></h2></div><div className="search-box"><Search size={15}/><input placeholder="Search cases..." value={query} onChange={e=>setQuery(e.target.value)}/></div></div><div className="case-table"><div className="table-head"><span>CASE / CUSTOMER</span><span>CATEGORY</span><span>PRIORITY</span><span>STATUS</span><span>UPDATED</span></div>{filtered.map(c=><div className="case-row" key={c.id}><div className="case-title"><b>{c.title}</b><small>{c.id} · {c.customer}</small></div><span className="tag">{c.tag}</span><span className={'priority '+c.priority.toLowerCase()}>{c.priority}</span><span className={'status '+c.color}>{c.status}</span><span className="case-time">{c.time}</span></div>)}{!filtered.length&&<div className="empty-state">No matching cases found.</div>}</div><button className="table-link" onClick={()=>setActive('Conversations')}>View all conversations <ArrowUpRight size={14}/></button></div>
          <div className="activity-card glass"><div className="section-head"><div><div className="eyebrow">SYSTEM PULSE</div><h2>Activity stream</h2></div><button className="dots"><MoreHorizontal size={19}/></button></div><div className="timeline"><div className="timeline-item"><span className="timeline-icon violet"><GitBranch size={15}/></span><div><b>Supervisor delegated task</b><p>Research agent assigned to NX-2048</p><small>Just now</small></div></div><div className="timeline-item"><span className="timeline-icon cyan"><FileSearch size={15}/></span><div><b>Knowledge retrieved</b><p>4 relevant policy passages found</p><small>1 min ago</small></div></div><div className="timeline-item"><span className="timeline-icon green"><CheckCircle2 size={15}/></span><div><b>Case successfully resolved</b><p>NX-2046 · Data export request</p><small>14 min ago</small></div></div><div className="timeline-item"><span className="timeline-icon orange"><ShieldAlert size={15}/></span><div><b>Human review requested</b><p>Low confidence · NX-2042</p><small>28 min ago</small></div></div></div></div>
        </section>
        <section className="assistant-bar glass"><div className="assistant-badge"><Bot size={20}/></div><div className="assistant-copy"><b>Ask the Nexus intelligence layer</b><small>Query your agents, inspect a case, or explore your support data.</small></div><form onSubmit={async e=>{e.preventDefault();if(!message.trim()||sending)return;const prompt=message.trim();setSending(true);setApiError('');setApiResult(null);try{const base=(import.meta.env.VITE_API_URL||'http://localhost:8000').replace(/\\/$/,'');const res=await fetch(base+'/api/v1/support/triage',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:prompt})});const data=await res.json();if(!res.ok)throw new Error(data.detail||'Agent request failed');setApiResult(data);setSent(true);setMessage('')}catch(err){setApiError(err.message||'Could not reach NEXUS backend')}finally{setSending(false)}}}><input value={message} onChange={e=>{setMessage(e.target.value);setSent(false);setApiError('')}} placeholder="Ask anything about your operations..."/><button aria-label="Send prompt" disabled={sending}>{sending?'…':<Send size={17}/>}</button></form>{sending&&<span className="sent-note">Agents are processing your case…</span>}{sent&&apiResult&&<div className="agent-result"><b>{apiResult.category} · {apiResult.priority} priority</b><p>{apiResult.response}</p><small>{apiResult.requires_human_review?'Human review recommended':'Workflow completed'} · Confidence {apiResult.confidence}%</small><div>{apiResult.trace?.map(t=><span key={t.agent}>{t.agent}: {t.status} · </span>)}</div></div>}{apiError&&<span className="sent-note" role="alert">{apiError}</span>}</section>
        <footer><span>© 2026 NEXUS-AI · INTELLIGENCE OS</span><span><span className="footer-dot"/> All systems operational</span><span>Built for thoughtful automation <SparkleIcon size={13}/></span></footer>
      </div>
    </main>
  </div>;
}