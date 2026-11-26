// subagents.js — chat-header dropdown + parent banner for spawn_agent child sessions.
//
// Any chat that spawned sub-agents gets a 🐾 N dropdown in the chat meta bar
// listing each run (task, live status, rounds, model). Clicking an entry hops
// into that sub-agent's transcript via the normal selectSession flow — the
// child is a real, fully interactive session. Inside a child, a banner links
// back to the parent chat and the dropdown lists its siblings.
//
// Data: GET /api/session/<sid>/subagents → {parent, subagents}.
// Refreshed on session switch and every time the dropdown is opened.

import sessionModule from './sessions.js';

let _token = 0;
let _currentSid = null;
let _panel = { parent: null, subagents: [] };

const $ = (id) => document.getElementById(id);

function _closeMenu() {
  const menu = $('subagents-menu');
  if (menu) menu.classList.remove('open');
}

function _render() {
  const wrap = $('subagents-dropdown-wrap');
  const banner = $('subagent-parent-banner');
  if (!wrap || !banner) return;
  const kids = (_panel && _panel.subagents) || [];

  wrap.style.display = kids.length ? '' : 'none';
  $('subagents-count').textContent = kids.length ? String(kids.length) : '';
  if (!kids.length) _closeMenu();

  const menu = $('subagents-menu');
  menu.textContent = '';
  for (const kid of kids) {
    const item = document.createElement('div');
    item.className = 'export-dropdown-item subagent-item';
    item.title = kid.task || kid.name || kid.id;

    const title = document.createElement('div');
    title.className = 'subagent-item-title';
    const dot = document.createElement('span');
    dot.className = `subagent-dot subagent-status-${kid.status || 'done'}`;
    const name = document.createElement('span');
    name.className = 'subagent-item-name';
    name.textContent = (kid.name || kid.id).replace(/^🐾\s*/, '');
    title.appendChild(dot);
    title.appendChild(name);

    const sub = document.createElement('div');
    sub.className = 'subagent-item-sub';
    const bits = [kid.status_label || kid.status || 'done'];
    if (kid.rounds) bits.push(`${kid.rounds} rounds`);
    if (kid.model) bits.push(String(kid.model).split('/').pop());
    sub.textContent = bits.join(' · ');

    item.appendChild(title);
    item.appendChild(sub);
    item.addEventListener('click', (e) => {
      e.stopPropagation();
      _closeMenu();
      sessionModule.selectSession(kid.id);
    });
    menu.appendChild(item);
  }

  if (_panel && _panel.parent) {
    banner.style.display = '';
    $('subagent-parent-link').textContent = _panel.parent.name || _panel.parent.id;
  } else {
    banner.style.display = 'none';
  }
}

async function refresh(sid) {
  const my = ++_token;
  _currentSid = sid || null;
  if (!sid) {
    _panel = { parent: null, subagents: [] };
    _render();
    return;
  }
  try {
    const resp = await fetch(`/api/session/${encodeURIComponent(sid)}/subagents`, {
      credentials: 'same-origin',
    });
    if (!resp.ok) throw new Error(`subagents ${resp.status}`);
    const data = await resp.json();
    if (my !== _token) return; // navigated away mid-fetch
    _panel = data && !data.error ? data : { parent: null, subagents: [] };
  } catch (_) {
    if (my !== _token) return;
    _panel = { parent: null, subagents: [] };
  }
  _render();
}

function _init() {
  const btn = $('subagents-btn');
  if (!btn) return;
  btn.addEventListener('click', (e) => {
    e.stopPropagation();
    const menu = $('subagents-menu');
    const opening = !menu.classList.contains('open');
    _closeMenu();
    if (opening) {
      menu.classList.add('open');
      // Fresh statuses on every open (a running agent may have finished).
      if (_currentSid) refresh(_currentSid).then(() => menu.classList.add('open'));
    }
  });
  $('subagent-parent-link').addEventListener('click', () => {
    if (_panel && _panel.parent) sessionModule.selectSession(_panel.parent.id);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') _closeMenu();
  });
  window.addEventListener('odysseus:session-changed', (e) => {
    refresh(e.detail && e.detail.sessionId);
  });
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', _init);
} else {
  _init();
}

export default { refresh };
