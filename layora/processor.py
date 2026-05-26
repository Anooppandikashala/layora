from __future__ import annotations
import re
from jinja2 import Environment
from markdown_it import MarkdownIt

try:
    from pygments import highlight
    from pygments.lexers import get_lexer_by_name, TextLexer
    from pygments.formatters import HtmlFormatter

    def _hl(code: str, lang: str, _attrs: str) -> str:
        try:
            lexer = get_lexer_by_name(lang) if lang else TextLexer()
        except Exception:
            lexer = TextLexer()
        return highlight(code, lexer, HtmlFormatter())

    _md = MarkdownIt("commonmark", {"highlight": _hl}).enable("table").enable("strikethrough")
except ImportError:
    _md = MarkdownIt("commonmark").enable("table").enable("strikethrough")


def render_markdown(text: str) -> str:
    return _md.render(text)


_FENCE_RE = re.compile(r"(```.*?```|~~~.*?~~~)", re.DOTALL)
_INLINE_CODE_RE = re.compile(r"(`[^`\n]+`)")
_PRE_RE = re.compile(r"(<pre[\s\S]*?</pre>)", re.IGNORECASE)


def process_jinja(text: str, context: dict, env: Environment) -> str:
    slots: list[str] = []

    def stash(m: re.Match) -> str:
        slots.append(m.group(0))
        return f"\x00SLOT{len(slots) - 1}\x00"

    protected = _FENCE_RE.sub(stash, text)
    protected = _INLINE_CODE_RE.sub(stash, protected)
    protected = _PRE_RE.sub(stash, protected)

    rendered = env.from_string(protected).render(**context)

    for i, original in enumerate(slots):
        rendered = rendered.replace(f"\x00SLOT{i}\x00", original)

    return rendered
