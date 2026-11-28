"""Regression checks for the standalone, viewport-positioned sub-agent menu."""

from html.parser import HTMLParser
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
INDEX = (ROOT / "static/index.html").read_text(encoding="utf-8")
STYLE = (ROOT / "static/css/01-agent-chat.css").read_text(encoding="utf-8")
SCRIPT = (ROOT / "static/js/subagents.js").read_text(encoding="utf-8")
A11Y = (ROOT / "static/js/a11y.js").read_text(encoding="utf-8")
SERVICE_WORKER = (ROOT / "static/sw.js").read_text(encoding="utf-8")


class _ParentMap(HTMLParser):
    _VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.parents = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        element_id = attrs.get("id")
        if element_id:
            self.parents[element_id] = self.stack[-1][1] if self.stack else {}
        if tag not in self._VOID:
            self.stack.append((tag, attrs))

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                return


def _css_rule(selector):
    match = re.search(re.escape(selector) + r"\s*\{([^}]+)\}", STYLE)
    assert match, f"missing CSS rule: {selector}"
    return match.group(1)


def test_trigger_is_a_labeled_sibling_of_chat_actions():
    parser = _ParentMap()
    parser.feed(INDEX)

    assert parser.parents["subagents-dropdown-wrap"].get("class") == "chat-meta-overlay"
    assert parser.parents["export-dropdown-wrap"].get("class") == "chat-meta-overlay"
    trigger = re.search(r'<button\b[^>]*\bid="subagents-btn"[^>]*>(.*?)</button>', INDEX, re.DOTALL)
    assert trigger
    assert "<span>Sub-agents</span>" in trigger.group(1)
    assert 'aria-haspopup="menu"' in trigger.group(0)
    assert 'aria-controls="subagents-menu"' in trigger.group(0)
    assert 'aria-expanded="false"' in trigger.group(0)


def test_menu_escapes_transformed_header_and_scrolls():
    assert "document.body.appendChild(menu)" in SCRIPT
    assert "function _positionMenu()" in SCRIPT
    assert "document.documentElement.clientWidth" in SCRIPT
    assert "document.documentElement.clientHeight" in SCRIPT

    menu = _css_rule(".subagents-menu")
    assert "position: fixed" in menu
    assert "overflow-y: auto" in menu
    assert "max-height: min(420px, calc(100vh - 16px))" in menu
    assert "z-index: 1000" in menu


def test_items_keep_status_rows_visible_and_accessible():
    item = _css_rule(".export-dropdown-item.subagent-item")
    assert "height: auto" in item
    assert "flex: none" in item
    assert "line-height: 1.25" in _css_rule(".subagent-item-sub")

    assert "document.createElement('button')" in SCRIPT
    assert "item.setAttribute('role', 'menuitem')" in SCRIPT
    assert "sessionModule.selectSession(kid.id)" in SCRIPT
    assert "if (e.key === 'Escape' && _isOpen())" in SCRIPT
    assert "_closeMenu({ restoreFocus: true })" in SCRIPT
    assert "{ button: 'subagents-btn', menu: 'subagents-menu' }" in A11Y


def test_changed_assets_have_consistent_cache_identities():
    def identity(source, pattern):
        match = re.search(pattern, source)
        assert match
        return match.group(1)

    css = identity(INDEX, r"/static/css/01-agent-chat\.css\?v=([A-Za-z0-9_-]+)")
    assert identity(SERVICE_WORKER, r"/static/css/01-agent-chat\.css\?v=([A-Za-z0-9_-]+)") == css
    assert identity(INDEX, r"/static/js/subagents\.js\?v=([A-Za-z0-9_-]+)")
    assert identity(INDEX, r"/static/js/a11y\.js\?v=([A-Za-z0-9_-]+)")
