#!/usr/bin/env python3
"""Generate the complete PSIA Course Planner HTML."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "courses.json")) as f:
    courses = json.dumps(json.load(f))

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PSIA Course Planner — Sciences Po</title>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=DM+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
:root{{--ink:#1a1a2e;--ink-m:#555568;--ink-f:#8888a0;--bg:#f6f4f0;--bg-w:#eeeae3;--card:#fff;--border:#ddd8d0;--radius:10px;--shadow-s:0 1px 3px rgba(0,0,0,.06);--shadow-m:0 4px 12px rgba(0,0,0,.08);--shadow-l:0 8px 30px rgba(0,0,0,.1)}}
body{{font-family:'DM Sans',-apple-system,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}}
.hero{{background:var(--ink);color:#fff;padding:2.5rem 2rem 2rem;text-align:center;position:relative}}
.hero::after{{content:'';position:absolute;bottom:0;left:0;right:0;height:4px;background:linear-gradient(90deg,#c0392b,#d4a017,#c0392b)}}
.hero h1{{font-family:'Instrument Serif',Georgia,serif;font-size:clamp(1.8rem,4vw,2.8rem);font-weight:400;letter-spacing:-.02em;margin-bottom:.2rem}}
.hero .sub{{font-size:.9rem;color:rgba(255,255,255,.55)}}
.back-btn{{position:absolute;left:1.5rem;top:50%;transform:translateY(-50%);background:rgba(255,255,255,.1);border:none;color:#fff;padding:.4rem .8rem;border-radius:6px;cursor:pointer;font-family:inherit;font-size:.85rem;display:none}}
.back-btn:hover{{background:rgba(255,255,255,.2)}}
.container{{max-width:1100px;margin:0 auto;padding:1.5rem}}
/* Program cards */
.programs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:1rem;margin-top:1rem}}
.prog-card{{background:var(--card);border-radius:var(--radius);border:1px solid var(--border);padding:1.5rem;cursor:pointer;transition:box-shadow .2s,transform .15s;position:relative;overflow:hidden}}
.prog-card:hover{{box-shadow:var(--shadow-m);transform:translateY(-2px)}}
.prog-card::before{{content:'';position:absolute;top:0;left:0;right:0;height:4px}}
.prog-card h3{{font-family:'Instrument Serif',Georgia,serif;font-size:1.2rem;font-weight:400;margin-bottom:.3rem}}
.prog-card .meta{{font-size:.8rem;color:var(--ink-f)}}
.prog-card .shortname{{display:inline-block;background:var(--bg-w);padding:.1rem .4rem;border-radius:4px;font-size:.7rem;font-weight:600;letter-spacing:.04em;margin-right:.5rem}}
/* Planner view */
#planner{{display:none}}
.semester-group{{margin-bottom:2rem}}
.semester-group h2{{font-family:'Instrument Serif',Georgia,serif;font-size:1.4rem;font-weight:400;margin-bottom:.8rem;padding-bottom:.4rem;border-bottom:2px solid var(--border)}}
.semester-group h2 span{{font-size:.8rem;color:var(--ink-f);font-family:'DM Sans',sans-serif;font-weight:400;margin-left:.5rem}}
.block{{background:var(--card);border-radius:var(--radius);border:1px solid var(--border);margin-bottom:.8rem;overflow:hidden}}
.block-head{{padding:.8rem 1.2rem;display:flex;align-items:center;gap:.8rem;border-bottom:1px solid rgba(0,0,0,.04)}}
.block-num{{width:32px;height:32px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:.8rem;font-weight:700;color:#fff;flex-shrink:0}}
.block-title{{font-weight:600;font-size:.92rem}}
.block-rule{{font-size:.72rem;color:var(--ink-f);margin-left:auto;white-space:nowrap}}
.course-list{{padding:.4rem 0}}
.course{{padding:.5rem 1.2rem .5rem 3.6rem;display:flex;align-items:center;gap:.6rem;cursor:pointer;transition:background .15s;font-size:.88rem;position:relative}}
.course:hover{{background:rgba(0,0,0,.02)}}
.course.selected{{background:rgba(39,174,96,.08)}}
.course .check{{width:20px;height:20px;border:2px solid var(--border);border-radius:5px;display:flex;align-items:center;justify-content:center;flex-shrink:0;transition:all .2s}}
.course.selected .check{{background:#27ae60;border-color:#27ae60;color:#fff}}
.course .check svg{{width:12px;height:12px;opacity:0;transition:opacity .2s}}
.course.selected .check svg{{opacity:1}}
.course .cname{{flex:1;min-width:0}}
.course .cprof{{font-size:.78rem;color:var(--ink-f)}}
.course .clang{{font-size:.65rem;background:#eee;padding:.1rem .3rem;border-radius:3px;color:var(--ink-m);text-transform:uppercase;font-weight:600}}
.course .clecture{{font-size:.65rem;background:#e8f4fd;padding:.1rem .3rem;border-radius:3px;color:#2980b9;font-weight:600}}
/* Progress sidebar */
.layout{{display:flex;gap:2rem;align-items:flex-start}}
.plan-main{{flex:1;min-width:0}}
.plan-side{{width:280px;flex-shrink:0;position:sticky;top:1rem}}
.progress-card{{background:var(--card);border-radius:var(--radius);border:1px solid var(--border);padding:1.2rem}}
.progress-card h3{{font-size:.95rem;font-weight:600;margin-bottom:.8rem}}
.prog-item{{display:flex;justify-content:space-between;align-items:center;padding:.35rem 0;font-size:.85rem;border-bottom:1px solid rgba(0,0,0,.04)}}
.prog-item:last-child{{border-bottom:none}}
.prog-item .label{{color:var(--ink-m)}}
.prog-item .val{{font-weight:600}}
.prog-item .val.done{{color:#27ae60}}
.prog-item .val.partial{{color:#d4a017}}
.conc-section{{margin-top:1.2rem}}
.conc-section h4{{font-size:.82rem;color:var(--ink-f);text-transform:uppercase;letter-spacing:.04em;margin-bottom:.4rem}}
.conc-tag{{display:inline-block;background:var(--bg-w);padding:.2rem .5rem;border-radius:4px;font-size:.75rem;margin:.2rem .2rem .2rem 0;cursor:pointer;transition:background .2s,color .2s;border:1.5px solid transparent}}
.conc-tag:hover{{border-color:var(--border)}}
.conc-tag.active{{background:#2c3e50;color:#fff;border-color:#2c3e50}}
.footer{{text-align:center;padding:2rem 1rem;font-size:.75rem;color:var(--ink-f);border-top:1px solid var(--border);margin-top:2rem}}
@media(max-width:768px){{
.layout{{flex-direction:column-reverse}}
.plan-side{{width:100%;position:static}}
.programs{{grid-template-columns:1fr}}
.course{{padding-left:1.2rem}}
}}
</style>
</head>
<body>
<div class="hero">
<button class="back-btn" id="backBtn" onclick="showPrograms()">&larr; All Programs</button>
<h1>PSIA Course Planner</h1>
<p class="sub">Sciences Po Paris &mdash; Plan your Master's curriculum</p>
</div>
<div class="container">
<div id="picker"></div>
<div id="planner">
<div class="layout">
<div class="plan-main" id="planMain"></div>
<div class="plan-side">
<div class="progress-card">
<h3 id="progName">Progress</h3>
<div id="progressItems"></div>
<div class="conc-section">
<h4>Concentrations (select 1&ndash;2)</h4>
<div id="concTags"></div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="footer">
PSIA Course Planner &mdash; Based on 2024/25 curriculum. Course offerings may change.<br>
Not affiliated with Sciences Po administration. Data sourced from the official <a href="https://www.sciencespo.fr/psia/sites/sciencespo.fr.psia/files/A5_Curriculum_PSIA_2025_Final_pages_separees.pdf" target="_blank">PSIA Curriculum PDF</a>.
</div>
<script>
const DATA = {courses};
let currentProgram = null;
let selections = {{}};
let selectedConcs = new Set();

function showPrograms() {{
  document.getElementById('picker').style.display = '';
  document.getElementById('planner').style.display = 'none';
  document.getElementById('backBtn').style.display = 'none';
  renderProgramCards();
}}

function renderProgramCards() {{
  const el = document.getElementById('picker');
  el.innerHTML = '<h2 style="font-family:Instrument Serif,Georgia,serif;font-size:1.5rem;font-weight:400;margin-bottom:.5rem">Select your Master\\'s program</h2>'
    + '<p style="font-size:.88rem;color:var(--ink-m);margin-bottom:1rem">Choose your PSIA specialisation to see required blocks and available courses.</p>'
    + '<div class="programs">' + DATA.programs.map(p =>
    `<div class="prog-card" onclick="selectProgram('${{p.id}}')" style="border-top:4px solid ${{p.color}}">
      <h3>${{p.name}}</h3>
      <div class="meta"><span class="shortname">${{p.shortName}}</span>${{p.blocks.length}} blocks &middot; ${{p.blocks.reduce((s,b)=>s+b.courses.length,0)}} courses</div>
    </div>`).join('') + '</div>';
}}

function selectProgram(id) {{
  currentProgram = DATA.programs.find(p => p.id === id);
  if (!selections[id]) selections[id] = {{}};
  document.getElementById('picker').style.display = 'none';
  document.getElementById('planner').style.display = '';
  document.getElementById('backBtn').style.display = '';
  renderPlanner();
  renderProgress();
  renderConcentrations();
}}

function renderPlanner() {{
  const p = currentProgram;
  const main = document.getElementById('planMain');
  // Group blocks by year+semester
  const groups = {{}};
  p.blocks.forEach(b => {{
    const key = `Year ${{b.year}} — ${{b.semester}}`;
    if (!groups[key]) groups[key] = [];
    groups[key].push(b);
  }});
  
  let html = '';
  for (const [label, blocks] of Object.entries(groups)) {{
    html += `<div class="semester-group"><h2>${{label}}<span>${{blocks.length}} blocks</span></h2>`;
    blocks.forEach(b => {{
      const ruleText = b.rule === 'mandatory' ? 'Mandatory' : 'Select 1 course';
      html += `<div class="block"><div class="block-head">
        <div class="block-num" style="background:${{p.color}}">B${{b.num}}</div>
        <div class="block-title">${{b.name}}</div>
        <div class="block-rule">${{ruleText}}</div>
      </div><div class="course-list">`;
      b.courses.forEach((c, ci) => {{
        const sel = selections[p.id]?.[b.id] === ci;
        html += `<div class="course ${{sel?'selected':''}}" onclick="toggleCourse('${{b.id}}',${{ci}})">
          <div class="check"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><polyline points="20 6 9 17 4 12"/></svg></div>
          <div><div class="cname">${{c.name}}
          ${{c.language==='fr'?'<span class="clang">FR</span>':''}}
          ${{c.lecture?'<span class="clecture">Lecture</span>':''}}</div>
          <div class="cprof">${{c.professor}}</div></div>
        </div>`;
      }});
      html += '</div></div>';
    }});
    html += '</div>';
  }}
  main.innerHTML = html;
}}

function toggleCourse(blockId, idx) {{
  const p = currentProgram;
  if (!selections[p.id]) selections[p.id] = {{}};
  if (selections[p.id][blockId] === idx) {{
    delete selections[p.id][blockId];
  }} else {{
    // If blocks share a pick rule, deselect the other block's choice
    const block = p.blocks.find(b => b.id === blockId);
    const rule = block.rule;
    if (rule.startsWith('pick1from')) {{
      // Find sibling blocks with same rule prefix
      const ruleBase = rule;
      p.blocks.filter(b => b.rule === ruleBase && b.id !== blockId).forEach(b => {{
        delete selections[p.id][b.id];
      }});
    }}
    selections[p.id][blockId] = idx;
  }}
  renderPlanner();
  renderProgress();
  try {{ localStorage.setItem('psia-planner', JSON.stringify(selections)); }} catch(e) {{}}
}}

function renderProgress() {{
  const p = currentProgram;
  const sel = selections[p.id] || {{}};
  const selected = Object.keys(sel).length;
  const total = countRequiredBlocks(p);
  
  document.getElementById('progName').textContent = p.shortName + ' Progress';
  document.getElementById('progressItems').innerHTML = `
    <div class="prog-item"><span class="label">Core courses selected</span><span class="val ${{selected >= total ? 'done' : selected > 0 ? 'partial' : ''}}">${{selected}} / ${{total}}</span></div>
    <div class="prog-item"><span class="label">Concentrations</span><span class="val ${{selectedConcs.size >= 1 ? 'done' : ''}}">${{selectedConcs.size}} / 1&ndash;2</span></div>
    <div class="prog-item"><span class="label">Quant Skills</span><span class="val">0 / 1</span></div>
    <div class="prog-item"><span class="label">Grand Oral</span><span class="val">&mdash;</span></div>
    <div class="prog-item"><span class="label">Hors les murs (S3)</span><span class="val">&mdash;</span></div>
  `;
}}

function countRequiredBlocks(p) {{
  // Count unique block groups (blocks with shared pick rules count as 1)
  const seen = new Set();
  let count = 0;
  p.blocks.forEach(b => {{
    const rule = b.rule;
    if (rule === 'mandatory' || rule === 'pick1') {{
      count++;
    }} else {{
      // Shared rule — count group once
      if (!seen.has(rule)) {{
        seen.add(rule);
        count++;
      }}
    }}
  }});
  return count;
}}

function renderConcentrations() {{
  const all = [...DATA.concentrations.regional, ...DATA.concentrations.thematic];
  document.getElementById('concTags').innerHTML = all.map(c =>
    `<span class="conc-tag ${{selectedConcs.has(c)?'active':''}}" onclick="toggleConc('${{c}}')">${{c}}</span>`
  ).join('');
}}

function toggleConc(name) {{
  if (selectedConcs.has(name)) selectedConcs.delete(name);
  else if (selectedConcs.size < 2) selectedConcs.add(name);
  renderConcentrations();
  renderProgress();
}}

// Init
try {{ const saved = JSON.parse(localStorage.getItem('psia-planner')); if (saved) selections = saved; }} catch(e) {{}}
showPrograms();
</script>
</body>
</html>'''

with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print(f"Written {len(html)} bytes to index.html")
