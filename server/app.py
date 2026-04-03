import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from models import SentinelAction, SentinelObservation, SentinelState
from sentinel_env_environment import SentinelEnv

app = FastAPI(title="Sentinel Env", description="Cybersecurity Sentinel Environment")
env = SentinelEnv()

class ResetRequest(BaseModel):
    task_id: str = "easy-lockdown"

@app.get("/", response_class=HTMLResponse)
def root():
    return r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Sentinel Env — Cyber Security Sandbox</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&display=swap');
:root{
  --g:#00ff41;--dg:#00cc33;--dk:#003311;
  --r:#ff003c;--y:#ffd700;--b:#00d4ff;--o:#ff6600;
  --bg:#060a06;--p:#0a0f0a;--p2:#0d140d;
  --br:#1a2e1a;--tx:#8b9e8b;--tb:#c8d8c8;
}
*{margin:0;padding:0;box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{background:var(--bg);color:var(--g);font-family:'Share Tech Mono',monospace;min-height:100vh;overflow-x:hidden;}

/* MATRIX BG */
#matrix{position:fixed;top:0;left:0;width:100%;height:100%;opacity:.035;z-index:0;pointer-events:none;}

/* SCANLINES */
body::after{content:"";position:fixed;top:0;left:0;width:100%;height:100%;
  background:repeating-linear-gradient(0deg,transparent,transparent 3px,rgba(0,255,65,.01) 3px,rgba(0,255,65,.01) 4px);
  pointer-events:none;z-index:9998;}

/* NOISE overlay */
body::before{content:"";position:fixed;top:0;left:0;width:100%;height:100%;
  background-image:url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.03'/%3E%3C/svg%3E");
  pointer-events:none;z-index:9997;opacity:.4;}

/* HEADER */
header{position:sticky;top:0;z-index:200;display:flex;align-items:center;justify-content:space-between;
  padding:14px 40px;border-bottom:1px solid var(--br);
  background:rgba(6,10,6,.95);backdrop-filter:blur(12px);}
.logo{font-family:'Orbitron',sans-serif;font-size:1.2rem;font-weight:900;
  color:var(--g);text-shadow:0 0 20px var(--g);letter-spacing:5px;}
.logo-sub{font-size:.58rem;color:var(--tx);letter-spacing:4px;margin-top:3px;}
.hdr-right{display:flex;align-items:center;gap:24px;}
.hdr-stat{font-size:.65rem;color:var(--tx);letter-spacing:1px;text-align:center;}
.hdr-stat strong{display:block;font-size:.85rem;color:var(--g);font-family:'Orbitron',sans-serif;}
.online-pill{display:flex;align-items:center;gap:8px;font-size:.72rem;color:var(--g);
  border:1px solid var(--g);padding:8px 18px;letter-spacing:2px;
  box-shadow:0 0 15px rgba(0,255,65,.2),inset 0 0 10px rgba(0,255,65,.04);}
.dot{width:8px;height:8px;border-radius:50%;background:var(--g);
  box-shadow:0 0 8px var(--g);animation:blink 1.4s ease-in-out infinite;}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.2}}

/* NAV TABS */
.nav-tabs{display:flex;gap:0;border-bottom:1px solid var(--br);
  background:rgba(6,10,6,.8);position:sticky;top:57px;z-index:190;}
.nav-tab{font-size:.68rem;padding:10px 24px;color:var(--tx);letter-spacing:2px;
  cursor:pointer;border-bottom:2px solid transparent;transition:all .2s;white-space:nowrap;}
.nav-tab:hover{color:var(--g);}
.nav-tab.active{color:var(--g);border-bottom:2px solid var(--g);
  background:rgba(0,255,65,.04);}

/* SECTIONS */
.section{display:none;animation:fadeIn .3s ease;}
.section.active{display:block;}
@keyframes fadeIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}

/* HERO */
.hero{position:relative;z-index:10;text-align:center;padding:56px 20px 44px;
  border-bottom:1px solid var(--br);}
.hero-eyebrow{font-size:.65rem;color:var(--tx);letter-spacing:5px;margin-bottom:18px;}
.hero h1{font-family:'Orbitron',sans-serif;font-size:clamp(2rem,6vw,4rem);font-weight:900;
  color:var(--g);text-shadow:0 0 40px var(--g),0 0 80px rgba(0,255,65,.25);
  letter-spacing:8px;line-height:1.1;margin-bottom:10px;}
.hero h1 em{color:var(--r);font-style:normal;text-shadow:0 0 30px var(--r);}
.hero-sub{color:var(--tx);font-size:.82rem;letter-spacing:3px;margin:14px auto 0;max-width:580px;}
.typewriter{margin-top:22px;font-size:.78rem;color:var(--dg);letter-spacing:1px;min-height:22px;}
.typewriter::before{content:"root@sentinel:~$ ";color:var(--g);}

/* THREAT TICKER */
.ticker{position:relative;z-index:10;background:linear-gradient(90deg,transparent,rgba(255,0,60,.04),transparent);
  border-top:1px solid rgba(255,0,60,.15);border-bottom:1px solid rgba(255,0,60,.15);
  padding:9px 40px;display:flex;align-items:center;gap:20px;overflow:hidden;}
.ticker-label{font-size:.62rem;color:var(--r);letter-spacing:3px;white-space:nowrap;
  border:1px solid var(--r);padding:3px 10px;box-shadow:0 0 8px rgba(255,0,60,.25);flex-shrink:0;}
.ticker-text{font-size:.68rem;color:rgba(255,0,60,.55);white-space:nowrap;
  animation:scroll 30s linear infinite;letter-spacing:2px;}
@keyframes scroll{from{transform:translateX(60vw)}to{transform:translateX(-100%)}}

/* MAIN WRAPPER */
.wrap{position:relative;z-index:10;max-width:1200px;margin:0 auto;padding:36px 24px;}

/* STATS STRIP */
.stats{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-bottom:24px;}
.stat{background:var(--p);border:1px solid var(--br);padding:20px 14px;text-align:center;
  position:relative;overflow:hidden;transition:border-color .3s,box-shadow .3s;cursor:default;}
.stat:hover{border-color:rgba(0,255,65,.35);box-shadow:0 0 20px rgba(0,255,65,.06);}
.stat::after{content:"";position:absolute;bottom:0;left:0;width:100%;height:2px;
  background:linear-gradient(90deg,transparent,var(--g),transparent);opacity:.3;}
.stat-val{font-family:'Orbitron',sans-serif;font-size:1.8rem;font-weight:700;
  color:var(--g);text-shadow:0 0 15px var(--g);}
.stat-lbl{font-size:.6rem;color:var(--tx);letter-spacing:2px;margin-top:7px;text-transform:uppercase;}

/* TWO-COL */
.two-col{display:grid;grid-template-columns:1.1fr 1fr;gap:20px;margin-bottom:20px;}

/* CARD */
.card{background:var(--p);border:1px solid var(--br);border-radius:3px;padding:26px;
  position:relative;overflow:hidden;transition:border-color .3s,box-shadow .3s;}
.card:hover{border-color:rgba(0,255,65,.3);box-shadow:0 0 25px rgba(0,255,65,.05);}
.card::before{content:"";position:absolute;top:0;left:0;width:100%;height:2px;
  background:linear-gradient(90deg,transparent,var(--g),transparent);opacity:.4;}
.card-hdr{display:flex;align-items:center;justify-content:space-between;margin-bottom:22px;}
.card-title{font-family:'Orbitron',sans-serif;font-size:.68rem;color:var(--g);letter-spacing:3px;}
.card-pill{font-size:.58rem;color:var(--tx);border:1px solid var(--br);padding:2px 8px;letter-spacing:1px;}

/* TASK ROWS */
.task{display:grid;grid-template-columns:1fr auto auto auto;align-items:center;
  gap:14px;padding:14px 0;border-bottom:1px solid var(--br);cursor:pointer;transition:background .2s;}
.task:last-child{border-bottom:none;}
.task:hover{background:rgba(0,255,65,.025);margin:0 -26px;padding:14px 26px;}
.task-name{color:var(--tb);font-size:.88rem;}
.task-desc{color:var(--tx);font-size:.7rem;margin-top:3px;}
.badge{font-size:.6rem;padding:3px 10px;letter-spacing:1px;font-weight:bold;white-space:nowrap;}
.easy{background:rgba(0,255,65,.07);color:var(--g);border:1px solid rgba(0,255,65,.35);}
.medium{background:rgba(255,215,0,.07);color:var(--y);border:1px solid rgba(255,215,0,.35);}
.hard{background:rgba(255,0,60,.07);color:var(--r);border:1px solid rgba(255,0,60,.35);}
.pts{font-family:'Orbitron',sans-serif;font-size:.78rem;color:var(--g);}

/* EXPANDED TASK DETAIL */
.task-detail{display:none;background:rgba(0,255,65,.03);border:1px solid var(--br);
  margin:0 -26px;padding:16px 26px;font-size:.75rem;color:var(--tx);line-height:1.9;}
.task-detail.open{display:block;}
.task-detail code{color:var(--g);background:rgba(0,255,65,.08);padding:2px 8px;}

/* ENDPOINT ROWS */
.ep{display:flex;align-items:center;gap:14px;padding:11px 0;
  border-bottom:1px solid var(--br);text-decoration:none;transition:background .2s;}
.ep:last-child{border-bottom:none;}
.ep:hover{background:rgba(0,255,65,.025);margin:0 -26px;padding:11px 26px;}
.method{font-size:.58rem;padding:3px 8px;font-weight:bold;min-width:42px;
  text-align:center;letter-spacing:1px;}
.get{background:rgba(0,255,65,.1);color:var(--g);border:1px solid rgba(0,255,65,.3);}
.post{background:rgba(255,215,0,.1);color:var(--y);border:1px solid rgba(255,215,0,.3);}
.ep-path{color:var(--tb);font-size:.84rem;flex:1;}
.ep-desc{color:var(--tx);font-size:.7rem;}
.ep-arr{color:var(--br);font-size:.8rem;transition:color .2s;}
.ep:hover .ep-arr{color:var(--g);}

/* TERMINAL */
.terminal{background:#050905;border:1px solid var(--br);border-radius:3px;overflow:hidden;margin-bottom:20px;}
.t-bar{background:var(--p2);padding:9px 16px;display:flex;align-items:center;
  gap:7px;border-bottom:1px solid var(--br);}
.td{width:11px;height:11px;border-radius:50%;}
.td.r{background:#ff5f57;}.td.y{background:#febc2e;}.td.g{background:#28c840;}
.t-title{font-size:.68rem;color:var(--tx);letter-spacing:2px;margin-left:6px;}
.t-body{padding:20px 24px;font-size:.78rem;line-height:2;color:var(--dg);min-height:130px;}
.tc::before{content:"❯ ";color:var(--g);}
.to::before{content:"  ✓ ";color:var(--g);}
.tw::before{content:"  ⚠ ";color:var(--y);}
.te::before{content:"  ✗ ";color:var(--r);}
.ti{color:var(--tx);padding-left:16px;}
.tc{color:var(--g);}
.to{color:var(--dg);}
.tw{color:var(--y);}
.te{color:var(--r);}

/* LIVE TESTER */
.tester{background:var(--p);border:1px solid var(--br);border-radius:3px;
  padding:26px;margin-bottom:20px;}
.tester-title{font-family:'Orbitron',sans-serif;font-size:.68rem;color:var(--g);
  letter-spacing:3px;margin-bottom:20px;}
.form-row{display:grid;grid-template-columns:1fr 1fr auto;gap:12px;align-items:end;margin-bottom:14px;}
.form-group{display:flex;flex-direction:column;gap:6px;}
.form-label{font-size:.62rem;color:var(--tx);letter-spacing:2px;}
.form-select,.form-input{background:#050905;border:1px solid var(--br);color:var(--g);
  padding:10px 14px;font-family:'Share Tech Mono',monospace;font-size:.8rem;
  outline:none;transition:border-color .2s;}
.form-select:focus,.form-input:focus{border-color:var(--g);box-shadow:0 0 10px rgba(0,255,65,.1);}
.form-select option{background:#050905;}
.btn-exec{font-family:'Orbitron',sans-serif;font-size:.68rem;letter-spacing:2px;
  padding:11px 24px;border:1px solid var(--g);color:#000;background:var(--g);
  cursor:pointer;transition:all .2s;white-space:nowrap;}
.btn-exec:hover{background:transparent;color:var(--g);box-shadow:0 0 20px rgba(0,255,65,.3);}
.btn-exec:disabled{opacity:.4;cursor:not-allowed;}
.result-box{background:#050905;border:1px solid var(--br);padding:16px 18px;
  font-size:.75rem;color:var(--dg);min-height:60px;line-height:1.8;white-space:pre-wrap;
  max-height:200px;overflow-y:auto;}
.result-box.success{border-color:rgba(0,255,65,.3);color:var(--g);}
.result-box.error{border-color:rgba(255,0,60,.3);color:var(--r);}
.result-label{font-size:.6rem;color:var(--tx);letter-spacing:2px;margin-bottom:6px;}

/* SCORE BOARD */
.scoreboard{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:20px;}
.score-card{background:var(--p);border:1px solid var(--br);padding:22px;text-align:center;
  position:relative;transition:all .3s;}
.score-card.done{border-color:rgba(0,255,65,.4);box-shadow:0 0 20px rgba(0,255,65,.08);}
.score-card.failed{border-color:rgba(255,0,60,.3);}
.score-task{font-size:.65rem;color:var(--tx);letter-spacing:2px;margin-bottom:10px;}
.score-val{font-family:'Orbitron',sans-serif;font-size:2.2rem;font-weight:700;
  color:var(--g);text-shadow:0 0 20px var(--g);}
.score-bar-wrap{margin-top:10px;background:rgba(0,255,65,.08);height:4px;border-radius:2px;}
.score-bar{height:100%;background:var(--g);border-radius:2px;
  transition:width 1s ease;box-shadow:0 0 6px var(--g);}
.score-status{font-size:.6rem;color:var(--tx);letter-spacing:2px;margin-top:8px;}

/* CTA */
.cta{display:flex;gap:14px;justify-content:center;padding:14px 0 28px;}
.btn-p{font-family:'Orbitron',sans-serif;font-size:.75rem;letter-spacing:3px;
  padding:14px 44px;border:1px solid var(--g);color:#000;background:var(--g);
  text-decoration:none;transition:all .3s;
  box-shadow:0 0 25px rgba(0,255,65,.35);}
.btn-p:hover{background:transparent;color:var(--g);box-shadow:0 0 40px rgba(0,255,65,.5);}
.btn-s{font-family:'Orbitron',sans-serif;font-size:.75rem;letter-spacing:3px;
  padding:14px 44px;border:1px solid var(--br);color:var(--tx);
  background:transparent;text-decoration:none;transition:all .3s;}
.btn-s:hover{border-color:var(--g);color:var(--g);}

/* FOOTER */
footer{position:relative;z-index:10;text-align:center;padding:22px;
  border-top:1px solid var(--br);color:#2a3a2a;font-size:.68rem;letter-spacing:3px;}

/* TOAST */
.toast{position:fixed;bottom:30px;right:30px;z-index:9999;
  background:var(--p);border:1px solid var(--g);color:var(--g);
  padding:12px 24px;font-size:.75rem;letter-spacing:2px;
  box-shadow:0 0 20px rgba(0,255,65,.3);
  transform:translateY(80px);opacity:0;transition:all .3s;}
.toast.show{transform:none;opacity:1;}

/* RESPONSIVE */
@media(max-width:768px){
  .stats{grid-template-columns:repeat(3,1fr);}
  .two-col{grid-template-columns:1fr;}
  .scoreboard{grid-template-columns:1fr;}
  .form-row{grid-template-columns:1fr;}
  header{padding:12px 16px;}
  .wrap{padding:20px 14px;}
  .hero h1{font-size:2rem;letter-spacing:4px;}
}
</style>
</head>
<body>

<canvas id="matrix"></canvas>

<!-- HEADER -->
<header>
  <div>
    <div class="logo">SENTINEL_ENV</div>
    <div class="logo-sub">CLOUD SECURITY REMEDIATION SANDBOX</div>
  </div>
  <div class="hdr-right">
    <div class="hdr-stat"><strong>3</strong>TASKS</div>
    <div class="hdr-stat"><strong>v1.0</strong>VERSION</div>
    <div class="hdr-stat"><strong id="uptime">0s</strong>UPTIME</div>
    <div class="online-pill"><div class="dot"></div>ONLINE</div>
  </div>
</header>

<!-- NAV TABS -->
<div class="nav-tabs">
  <div class="nav-tab active" onclick="showTab('overview')">// OVERVIEW</div>
  <div class="nav-tab" onclick="showTab('tasks')">// MISSION TASKS</div>
  <div class="nav-tab" onclick="showTab('api')">// API CONSOLE</div>
  <div class="nav-tab" onclick="showTab('live')">// LIVE TESTER</div>
  <div class="nav-tab" onclick="showTab('scores')">// SCOREBOARD</div>
</div>

<!-- ═══════════ OVERVIEW TAB ═══════════ -->
<div class="section active" id="tab-overview">
  <div class="hero">
    <div class="hero-eyebrow">// OpenEnv Compliant · RL Training Ready · Docker Deployable</div>
    <h1>SENTINEL<em>_</em>ENV</h1>
    <div class="hero-sub">AI-POWERED CYBERSECURITY ENVIRONMENT FOR TRAINING AGENTS ON REAL-WORLD CLOUD SECURITY TASKS</div>
    <div class="typewriter" id="typewriter"></div>
  </div>

  <div class="ticker">
    <div class="ticker-label">⚠ LIVE THREATS</div>
    <div class="ticker-text">
      ALERT: Unauthorized S3 bucket — PUBLIC ACCESS ENABLED &nbsp;|&nbsp;
      WARNING: IAM user with admin privileges — LEAST PRIVILEGE VIOLATION &nbsp;|&nbsp;
      CRITICAL: Brute force on port 22 — INCIDENT RESPONSE REQUIRED &nbsp;|&nbsp;
      ALERT: Firewall misconfiguration — PORT 22 EXPOSED &nbsp;|&nbsp;
      WARNING: PII data in unencrypted storage — COMPLIANCE VIOLATION
    </div>
  </div>

  <div class="wrap">
    <div class="stats">
      <div class="stat"><div class="stat-val">3</div><div class="stat-lbl">Active Tasks</div></div>
      <div class="stat"><div class="stat-val">1.0</div><div class="stat-lbl">Max Reward</div></div>
      <div class="stat"><div class="stat-val" style="color:var(--g);font-size:1rem;padding-top:6px">LIVE</div><div class="stat-lbl">Status</div></div>
      <div class="stat"><div class="stat-val" style="font-size:1.1rem">REST</div><div class="stat-lbl">API Type</div></div>
      <div class="stat"><div class="stat-val" style="font-size:1rem">OE</div><div class="stat-lbl">OpenEnv Spec</div></div>
    </div>

    <div class="terminal">
      <div class="t-bar">
        <div class="td r"></div><div class="td y"></div><div class="td g"></div>
        <div class="t-title">sentinel@env — validation log</div>
      </div>
      <div class="t-body">
        <div class="tc">openenv validate sentinel_env</div>
        <div class="to">Environment schema valid</div>
        <div class="to">3 tasks registered (easy · medium · hard)</div>
        <div class="to">REST API endpoints active on :7860</div>
        <div class="to">Docker image built successfully</div>
        <div class="tc">python inference.py</div>
        <div class="to">easy-lockdown &nbsp;&nbsp; 1.00 &nbsp;██████████ 100%</div>
        <div class="to">medium-access &nbsp; 1.00 &nbsp;██████████ 100%</div>
        <div class="to">hard-breach &nbsp;&nbsp;&nbsp; 1.00 &nbsp;██████████ 100%</div>
        <div class="to">Total: 3.00 / 3.00 — All scores valid ✓</div>
      </div>
    </div>

    <div class="cta">
      <a href="#" class="btn-p" onclick="showTab('live');return false;">LAUNCH LIVE TESTER</a>
      <a href="/docs" class="btn-s">API DOCS</a>
    </div>
  </div>
</div>

<!-- ═══════════ TASKS TAB ═══════════ -->
<div class="section" id="tab-tasks">
  <div class="wrap">
    <div class="card" style="margin-bottom:20px">
      <div class="card-hdr">
        <div class="card-title">// Mission Tasks</div>
        <div class="card-pill">3 ACTIVE — CLICK TO EXPAND</div>
      </div>

      <div class="task" onclick="toggleTask('t1')">
        <div>
          <div class="task-name">easy-lockdown</div>
          <div class="task-desc">Secure a public S3 bucket containing PII data</div>
        </div>
        <div class="badge easy">EASY</div>
        <div class="pts">1.0 pts</div>
        <div style="color:var(--tx);font-size:.8rem" id="t1-arrow">▼</div>
      </div>
      <div class="task-detail" id="t1">
        <div><strong style="color:var(--g)">Objective:</strong> An S3 bucket is publicly exposed containing sensitive PII data. Revoke public access.</div>
        <div><strong style="color:var(--g)">Action:</strong> <code>command="lockdown"</code> <code>target_id="s3-vault"</code></div>
        <div><strong style="color:var(--g)">Reward:</strong> +1.0 on success · -0.1 per wrong action</div>
        <div><strong style="color:var(--g)">Success Condition:</strong> bucket status changes from <code>public</code> to <code>private</code></div>
      </div>

      <div class="task" onclick="toggleTask('t2')">
        <div>
          <div class="task-name">medium-access</div>
          <div class="task-desc">Enforce least-privilege — revoke IAM admin rights</div>
        </div>
        <div class="badge medium">MEDIUM</div>
        <div class="pts">1.0 pts</div>
        <div style="color:var(--tx);font-size:.8rem" id="t2-arrow">▼</div>
      </div>
      <div class="task-detail" id="t2">
        <div><strong style="color:var(--g)">Objective:</strong> IAM user has full admin access violating least-privilege policy. Revoke it.</div>
        <div><strong style="color:var(--g)">Action:</strong> <code>command="revoke_admin"</code> <code>target_id="user-dev-01"</code></div>
        <div><strong style="color:var(--g)">Reward:</strong> +1.0 on success · -0.1 per wrong action</div>
        <div><strong style="color:var(--g)">Success Condition:</strong> user role changes from <code>admin_access</code> to <code>read_only</code></div>
      </div>

      <div class="task" onclick="toggleTask('t3')">
        <div>
          <div class="task-name">hard-breach</div>
          <div class="task-desc">Two-step incident response — block IP then close port</div>
        </div>
        <div class="badge hard">HARD</div>
        <div class="pts">1.5 pts</div>
        <div style="color:var(--tx);font-size:.8rem" id="t3-arrow">▼</div>
      </div>
      <div class="task-detail" id="t3">
        <div><strong style="color:var(--g)">Objective:</strong> Active brute force attack on port 22. Must block attacker then secure the port.</div>
        <div><strong style="color:var(--g)">Step 1:</strong> <code>command="block_ip"</code> <code>target_id="attacker-ip"</code> → +0.5</div>
        <div><strong style="color:var(--g)">Step 2:</strong> <code>command="close_port"</code> <code>target_id="web-server"</code> → +1.0</div>
        <div><strong style="color:var(--g)">Reward:</strong> +0.5 block IP · +1.0 close port · -0.1 wrong action</div>
        <div><strong style="color:var(--g)">Note:</strong> Port cannot be closed before IP is blocked.</div>
      </div>
    </div>
  </div>
</div>

<!-- ═══════════ API CONSOLE TAB ═══════════ -->
<div class="section" id="tab-api">
  <div class="wrap">
    <div class="two-col">
      <div class="card">
        <div class="card-hdr">
          <div class="card-title">// API Endpoints</div>
          <div class="card-pill">6 ROUTES</div>
        </div>
        <a class="ep" href="/docs">
          <span class="method get">GET</span><span class="ep-path">/docs</span>
          <span class="ep-desc">Interactive Console</span><span class="ep-arr">→</span>
        </a>
        <a class="ep" href="/health">
          <span class="method get">GET</span><span class="ep-path">/health</span>
          <span class="ep-desc">System Health</span><span class="ep-arr">→</span>
        </a>
        <a class="ep" href="/metadata">
          <span class="method get">GET</span><span class="ep-path">/metadata</span>
          <span class="ep-desc">Env Metadata</span><span class="ep-arr">→</span>
        </a>
        <a class="ep" href="/state">
          <span class="method get">GET</span><span class="ep-path">/state</span>
          <span class="ep-desc">Current State</span><span class="ep-arr">→</span>
        </a>
        <div class="ep">
          <span class="method post">POST</span><span class="ep-path">/reset</span>
          <span class="ep-desc">Reset Episode</span><span class="ep-arr">→</span>
        </div>
        <div class="ep">
          <span class="method post">POST</span><span class="ep-path">/step</span>
          <span class="ep-desc">Execute Action</span><span class="ep-arr">→</span>
        </div>
      </div>

      <div class="card">
        <div class="card-hdr">
          <div class="card-title">// Quick Reference</div>
        </div>
        <div class="t-body" style="padding:0;font-size:.75rem;line-height:2">
          <div class="tc" style="font-size:.7rem">POST /reset</div>
          <div class="ti">{"task_id": "easy-lockdown"}</div>
          <div class="tc" style="font-size:.7rem">POST /step</div>
          <div class="ti">{"command": "lockdown",</div>
          <div class="ti">&nbsp;"target_id": "s3-vault"}</div>
          <div class="tc" style="font-size:.7rem">GET /state</div>
          <div class="ti">→ returns current episode state</div>
        </div>
      </div>
    </div>

    <div class="cta">
      <a href="/docs" class="btn-p">OPEN SWAGGER UI</a>
    </div>
  </div>
</div>

<!-- ═══════════ LIVE TESTER TAB ═══════════ -->
<div class="section" id="tab-live">
  <div class="wrap">
    <div class="tester">
      <div class="tester-title">// Live Environment Tester</div>

      <div class="form-row">
        <div class="form-group">
          <div class="form-label">TASK ID</div>
          <select class="form-select" id="sel-task">
            <option value="easy-lockdown">easy-lockdown</option>
            <option value="medium-access">medium-access</option>
            <option value="hard-breach">hard-breach</option>
          </select>
        </div>
        <div></div>
        <button class="btn-exec" onclick="doReset()">RESET ENV</button>
      </div>

      <div class="result-label">RESET RESPONSE</div>
      <div class="result-box" id="reset-out">// Click RESET ENV to initialize a task...</div>

      <div style="margin-top:22px;margin-bottom:6px;font-family:'Orbitron',sans-serif;font-size:.65rem;color:var(--g);letter-spacing:3px">// EXECUTE ACTION</div>
      <div class="form-row">
        <div class="form-group">
          <div class="form-label">COMMAND</div>
          <select class="form-select" id="sel-cmd">
            <option value="lockdown">lockdown</option>
            <option value="revoke_admin">revoke_admin</option>
            <option value="block_ip">block_ip</option>
            <option value="close_port">close_port</option>
          </select>
        </div>
        <div class="form-group">
          <div class="form-label">TARGET ID</div>
          <select class="form-select" id="sel-target">
            <option value="s3-vault">s3-vault</option>
            <option value="user-dev-01">user-dev-01</option>
            <option value="attacker-ip">attacker-ip</option>
            <option value="web-server">web-server</option>
          </select>
        </div>
        <button class="btn-exec" id="btn-step" onclick="doStep()" disabled>EXECUTE STEP</button>
      </div>

      <div class="result-label">STEP RESPONSE</div>
      <div class="result-box" id="step-out">// Reset the environment first...</div>
    </div>

    <div class="terminal">
      <div class="t-bar">
        <div class="td r"></div><div class="td y"></div><div class="td g"></div>
        <div class="t-title">live session log</div>
        <span style="margin-left:auto;font-size:.62rem;color:var(--tx);cursor:pointer" onclick="clearLog()">CLEAR</span>
      </div>
      <div class="t-body" id="live-log" style="max-height:200px;overflow-y:auto">
        <div class="ti">Waiting for commands...</div>
      </div>
    </div>
  </div>
</div>

<!-- ═══════════ SCOREBOARD TAB ═══════════ -->
<div class="section" id="tab-scores">
  <div class="wrap">
    <div class="scoreboard">
      <div class="score-card" id="sc-easy">
        <div class="score-task">EASY-LOCKDOWN</div>
        <div class="score-val" id="sv-easy">—</div>
        <div class="score-bar-wrap"><div class="score-bar" id="sb-easy" style="width:0%"></div></div>
        <div class="score-status" id="ss-easy">PENDING</div>
      </div>
      <div class="score-card" id="sc-medium">
        <div class="score-task">MEDIUM-ACCESS</div>
        <div class="score-val" id="sv-medium">—</div>
        <div class="score-bar-wrap"><div class="score-bar" id="sb-medium" style="width:0%"></div></div>
        <div class="score-status" id="ss-medium">PENDING</div>
      </div>
      <div class="score-card" id="sc-hard">
        <div class="score-task">HARD-BREACH</div>
        <div class="score-val" id="sv-hard">—</div>
        <div class="score-bar-wrap"><div class="score-bar" id="sb-hard" style="width:0%"></div></div>
        <div class="score-status" id="ss-hard">PENDING</div>
      </div>
    </div>

    <div class="card" style="text-align:center;margin-bottom:20px">
      <div class="card-title" style="margin-bottom:20px">// RUN ALL TASKS — AUTO BENCHMARK</div>
      <button class="btn-exec" id="btn-bench" onclick="runBenchmark()" style="font-size:.75rem;padding:14px 40px">
        ▶ START BENCHMARK
      </button>
      <div style="margin-top:16px;font-size:.72rem;color:var(--tx)" id="bench-status">Ready to run all 3 tasks automatically.</div>
    </div>
  </div>
</div>

<!-- TOAST -->
<div class="toast" id="toast"></div>

<footer>SENTINEL ENV v1.0 &nbsp;·&nbsp; OPENENV COMPLIANT &nbsp;·&nbsp; RUDRA PATEL &nbsp;·&nbsp; 2026</footer>

<script>
// ── MATRIX ──
const cv=document.getElementById('matrix');
const cx=cv.getContext('2d');
function resizeCv(){cv.width=window.innerWidth;cv.height=window.innerHeight;}
resizeCv();
window.addEventListener('resize',resizeCv);
let drops=[];
function initDrops(){drops=Array(Math.floor(cv.width/18)).fill(1);}
initDrops();
window.addEventListener('resize',initDrops);
setInterval(()=>{
  cx.fillStyle='rgba(6,10,6,0.05)';
  cx.fillRect(0,0,cv.width,cv.height);
  cx.fillStyle='#00ff41';cx.font='13px Share Tech Mono';
  drops.forEach((y,i)=>{
    cx.fillText(String.fromCharCode(0x30A0+Math.random()*96),i*18,y*18);
    if(y*18>cv.height&&Math.random()>.975)drops[i]=0;
    drops[i]++;
  });
},55);

// ── TYPEWRITER ──
const twLines=['sentinel init --task easy-lockdown','threat scan --target s3-vault',
  'agent deploy --model llama-3-8b','inference run --all-tasks --score'];
let tli=0,tci=0;
const tw=document.getElementById('typewriter');
function type(){
  if(tci<twLines[tli].length){tw.textContent=twLines[tli].substring(0,++tci);setTimeout(type,65);}
  else setTimeout(()=>{tci=0;tli=(tli+1)%twLines.length;type();},2200);
}
type();

// ── UPTIME ──
let ut=0;
setInterval(()=>{
  ut++;
  const h=Math.floor(ut/3600),m=Math.floor((ut%3600)/60),s=ut%60;
  document.getElementById('uptime').textContent=
    h?`${h}h${m}m`:m?`${m}m${s}s`:`${s}s`;
},1000);

// ── TABS ──
function showTab(id){
  document.querySelectorAll('.section').forEach(s=>s.classList.remove('active'));
  document.querySelectorAll('.nav-tab').forEach(t=>t.classList.remove('active'));
  document.getElementById('tab-'+id).classList.add('active');
  const tabs=['overview','tasks','api','live','scores'];
  document.querySelectorAll('.nav-tab')[tabs.indexOf(id)].classList.add('active');
}

// ── TASK TOGGLE ──
function toggleTask(id){
  const el=document.getElementById(id);
  const arrow=document.getElementById(id+'-arrow');
  el.classList.toggle('open');
  arrow.textContent=el.classList.contains('open')?'▲':'▼';
}

// ── TOAST ──
function toast(msg,ok=true){
  const t=document.getElementById('toast');
  t.textContent=msg;
  t.style.borderColor=ok?'var(--g)':'var(--r)';
  t.style.color=ok?'var(--g)':'var(--r)';
  t.classList.add('show');
  setTimeout(()=>t.classList.remove('show'),2800);
}

// ── LOG ──
function log(cls,msg){
  const l=document.getElementById('live-log');
  const d=document.createElement('div');
  d.className=cls;d.textContent=msg;
  l.appendChild(d);l.scrollTop=l.scrollHeight;
}
function clearLog(){
  document.getElementById('live-log').innerHTML='<div class="ti">Log cleared.</div>';
}

// ── LIVE TESTER ──
async function doReset(){
  const task=document.getElementById('sel-task').value;
  const out=document.getElementById('reset-out');
  out.className='result-box';out.textContent='Resetting...';
  log('tc',`POST /reset {"task_id":"${task}"}`);
  try{
    const r=await fetch('/reset',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({task_id:task})});
    const d=await r.json();
    out.className='result-box success';
    out.textContent=JSON.stringify(d,null,2);
    document.getElementById('btn-step').disabled=false;
    document.getElementById('step-out').textContent='// Environment ready — execute your action.';
    log('to',`Reset OK — task: ${task}`);
    toast('Environment reset successfully');
  }catch(e){
    out.className='result-box error';out.textContent='Error: '+e.message;
    log('te','Reset failed: '+e.message);toast('Reset failed',false);
  }
}

async function doStep(){
  const cmd=document.getElementById('sel-cmd').value;
  const tgt=document.getElementById('sel-target').value;
  const out=document.getElementById('step-out');
  out.className='result-box';out.textContent='Executing...';
  log('tc',`POST /step {"command":"${cmd}","target_id":"${tgt}"}`);
  try{
    const r=await fetch('/step',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({command:cmd,target_id:tgt})});
    const d=await r.json();
    const ok=d.done||d.reward>0;
    out.className='result-box '+(ok?'success':'error');
    out.textContent=JSON.stringify(d,null,2);
    log(d.done?'to':d.reward<0?'te':'tw',
      `reward=${d.reward} done=${d.done} → ${d.observation?.terminal_output||''}`);
    if(d.done)toast('Task completed! Reward: '+d.reward);
    else if(d.reward<0)toast('Wrong action — try again',false);
    else toast('Step executed — reward: '+d.reward);
  }catch(e){
    out.className='result-box error';out.textContent='Error: '+e.message;
    log('te','Step failed: '+e.message);toast('Step failed',false);
  }
}

// ── BENCHMARK ──
const SOLUTIONS={
  'easy-lockdown':[{command:'lockdown',target_id:'s3-vault'}],
  'medium-access':[{command:'revoke_admin',target_id:'user-dev-01'}],
  'hard-breach':[{command:'block_ip',target_id:'attacker-ip'},{command:'close_port',target_id:'web-server'}],
};

async function runBenchmark(){
  const btn=document.getElementById('btn-bench');
  const status=document.getElementById('bench-status');
  btn.disabled=true;btn.textContent='RUNNING...';
  const keys=['easy','medium','hard'];
  const taskIds=['easy-lockdown','medium-access','hard-breach'];

  for(let i=0;i<3;i++){
    const tid=taskIds[i];
    const key=keys[i];
    status.textContent=`Running ${tid}...`;
    document.getElementById('sv-'+key).textContent='...';
    try{
      await fetch('/reset',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({task_id:tid})});
      let totalReward=0,done=false;
      for(const act of SOLUTIONS[tid]){
        const r=await fetch('/step',{method:'POST',headers:{'Content-Type':'application/json'},
          body:JSON.stringify(act)});
        const d=await r.json();
        totalReward+=Math.max(0,d.reward);
        done=d.done;
      }
      const score=Math.min(1,Math.max(0,totalReward));
      document.getElementById('sv-'+key).textContent=score.toFixed(2);
      document.getElementById('sb-'+key).style.width=(score*100)+'%';
      document.getElementById('ss-'+key).textContent=done?'COMPLETED':'PARTIAL';
      document.getElementById('sc-'+key).className='score-card '+(done?'done':'failed');
    }catch(e){
      document.getElementById('sv-'+key).textContent='ERR';
      document.getElementById('ss-'+key).textContent='FAILED';
    }
    await new Promise(res=>setTimeout(res,600));
  }

  status.textContent='Benchmark complete!';
  btn.disabled=false;btn.textContent='▶ RUN AGAIN';
  toast('Benchmark complete!');
}
</script>
</body>
</html>"""

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/metadata")
def metadata():
    return env.get_metadata()

@app.post("/reset")
def reset(request: ResetRequest):
    obs = env.reset(task_id=request.task_id)
    return {"observation": obs.dict()}

@app.post("/step")
def step(action: SentinelAction):
    obs, reward, done, info = env.step(action)
    return {"observation": obs.dict(), "reward": reward, "done": done, "info": info}

@app.get("/state")
def state():
    return env._state.dict()

def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()