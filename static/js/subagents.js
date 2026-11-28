// subagents.js — visible sub-agent session menu + parent banner.
//
// The menu is portalled to <body>: .chat-meta-overlay has overflow:hidden AND
// a transform, so a fixed descendant is still clipped to the tiny header.
// Fixed coordinates are calculated against the viewport and clamped on open,
// resize, and scroll. The trigger remains a separate, labelled header control.

import sessionModule from './sessions.js';

let _token = 0;
let _currentSid = null;
let _panel = { parent: null, subagents: [] };

const $ = (id) => document.getElementById(id);
const _isOpen = () => $('subagents-menu')?.classList.contains('open') || false;

function _closeMenu({ restoreFocus = false } = {}) {
  const menu = $('subagents-menu');
  const btn = $('subagents-btn');
  if (menu) menu.classList.remove('open');
  if (btn) {
    btn.setAttribute('aria-expanded', 'false');
    if (restoreFocus && btn.offsetParent !== null) btn.focus();
  }
}

function _positionMenu() {
  const menu = $('subagents-menu');
  const btn = $('subagents-btn');
  if (!menu || !btn || !_isOpen()) return;

  const rect = btn.getBoundingClientRect();
  const viewportWidth = document.documentElement.clientWidth || window.innerWidth;
  const viewportHeight = document.documentElement.clientHeight || window.innerHeight;
  const margin = 8;
  const gap = 6;
  const menuWidth = menu.offsetWidth;
  const menuHeight = menu.offsetHeight;

  // Right-align with the trigger, then clamp horizontally to the viewport.
  const left = Math.max(
    margin,
    Math.min(rect.right - menuWidth, viewportWidth - menuWidth - margin),
  );

  // Prefer below the header. Flip above only when there is substantially
  // more room there; cap height so the list scrolls instead of being clipped.
  const roomBelow = Math.max(0, viewportHeight - rect.bottom - gap - margin);
  const roomAbove = Math.max(0, rect.top - gap - margin);
  const openAbove = roomAbove > roomBelow && roomBelow < Math.min(menuHeight, 240);
  const availableHeight = Math.max(40, Math.min(420, openAbove ? roomAbove : roomBelow));
  const visibleHeight = Math.min(menuHeight, availableHeight);
  const top = openAbove
    ? Math.max(margin, rect.top - gap - visibleHeight)
    : Math.min(rect.bottom + gap, viewportHeight - visibleHeight - margin);

  menu.style.left = `${Math.round(left)}px`;
  menu.style.right = 'auto';
  menu.style.top = `${Math.round(Math.max(margin, top))}px`;
  menu.style.bottom = 'auto';
  menu.style.maxHeight = `${Math.floor(availableHeight)}px`;
}

function _openMenu() {
  const menu = $('subagents-menu');
  const btn = $('subagents-btn');
  if (!menu || !btn || !_panel.subagents.length) return;

  if (window.closeAllPopups) window.closeAllPopups(menu);
  if (menu.parentElement !== document.body) document.body.appendChild(menu);
  menu.classList.add('open');
  btn.setAttribute('aria-expanded', 'true');
  _positionMenu();

  // Refresh statuses without blindly reopening the menu if the user closed
  // it or changed sessions while the request was in flight.
  if (_currentSid) refresh(_currentSid);
}

function _menuItems() {
  return Array.from($('subagents-menu')?.querySelectorAll('.subagent-item') || []);
}

function _render() {
  const wrap = $('subagents-dropdown-wrap');
  const banner = $('subagent-parent-banner');
  const btn = $('subagents-btn');
  const menu = $('subagents-menu');
  if (!wrap || !banner || !btn || !menu) return;

  const kids = (_panel && _panel.subagents) || [];
  wrap.style.display = kids.length ? '' : 'none';
  $('subagents-count').textContent = kids.length ? String(kids.length) : '';
  btn.setAttribute(
    'aria-label',
    `View ${kids.length} sub-agent session${kids.length === 1 ? '' : 's'}`,
  );
  if (!kids.length) _closeMenu();

  menu.textContent = '';
  if (kids.length) {
    const heading = document.createElement('div');
    heading.className = 'subagents-menu-heading';
    heading.textContent = `Sub-agent sessions · ${kids.length}`;
    menu.appendChild(heading);
  }

  for (const kid of kids) {
    const item = document.createElement('button');
    item.type = 'button';
    item.className = 'export-dropdown-item subagent-item';
    item.setAttribute('role', 'menuitem');
    item.title = kid.task || kid.name || kid.id;
    if (kid.id === _currentSid) item.setAttribute('aria-current', 'true');

    const title = document.createElement('div');
    title.className = 'subagent-item-title';
    const dot = document.createElement('span');
    dot.className = `subagent-dot subagent-status-${kid.status || 'done'}`;
    dot.setAttribute('aria-hidden', 'true');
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
    if (kid.id === _currentSid) bits.push('current');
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

  if (_isOpen()) _positionMenu();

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
  const menu = $('subagents-menu');
  if (!btn || !menu) return;

  // Do this at init as well as open so the menu can never inherit the meta
  // bar's transformed containing block, even before its first position pass.
  if (menu.parentElement !== document.body) document.body.appendChild(menu);

  btn.addEventListener('click', (e) => {
    e.stopPropagation();
    if (_isOpen()) _closeMenu();
    else _openMenu();
  });
  btn.addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    e.preventDefault();
    if (!_isOpen()) _openMenu();
    const items = _menuItems();
    const target = e.key === 'ArrowDown' ? items[0] : items[items.length - 1];
    if (target) target.focus();
  });
  menu.addEventListener('keydown', (e) => {
    const items = _menuItems();
    const index = items.indexOf(document.activeElement);
    let target = null;
    if (e.key === 'ArrowDown') target = items[(index + 1 + items.length) % items.length];
    else if (e.key === 'ArrowUp') target = items[(index - 1 + items.length) % items.length];
    else if (e.key === 'Home') target = items[0];
    else if (e.key === 'End') target = items[items.length - 1];
    else return;
    e.preventDefault();
    if (target) target.focus();
  });

  $('subagent-parent-link').addEventListener('click', () => {
    if (_panel && _panel.parent) sessionModule.selectSession(_panel.parent.id);
  });
  document.addEventListener('click', (e) => {
    if (!_isOpen()) return;
    if (!menu.contains(e.target) && !btn.contains(e.target)) _closeMenu();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && _isOpen()) {
      e.preventDefault();
      _closeMenu({ restoreFocus: true });
    }
  });
  window.addEventListener('resize', _positionMenu);
  window.addEventListener('scroll', _positionMenu, true);
  window.addEventListener('odysseus:session-changed', (e) => {
    _closeMenu();
    refresh(e.detail && e.detail.sessionId);
  });
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', _init);
} else {
  _init();
}

export default { refresh };
