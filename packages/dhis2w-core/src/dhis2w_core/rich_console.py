"""The Rich consoles the CLI prints through.

Rich's live displays (`Progress`, `Status`, `Live`) and its logging bridge
(`RichHandler`) only play well together when they share one `Console` — each
instance has its own lock that the others don't see. Every `--watch` UI and
every debug log line goes through `STDERR_CONSOLE` so they render without
tearing when both are active at once.
"""

from __future__ import annotations

import re

from rich.console import Console, HighlighterType, JustifyMethod, OverflowMethod
from rich.errors import MarkupError
from rich.style import Style
from rich.text import Text

_BRACKETED = re.compile(r"(\\*)\[(/?[a-z#/@][^\[\]]*?|/)\]")
_STYLE_WORDS = frozenset(
    ["bold", "dim", "italic", "underline", "black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"],
)


def _escape_unless_style(match: re.Match[str]) -> str:
    """Keep a tag made of the CLI's own style words, and escape any other bracketed text."""
    backslashes, body = match.groups()
    if len(backslashes) % 2 or all(word in _STYLE_WORDS for word in body.removeprefix("/").split()):
        return match.group(0)
    return f"{backslashes * 2}\\[{body}]"


class CliConsole(Console):
    """A console that reads only the CLI's own style tags as markup.

    Names, messages and values from a server are printed beside those tags, and
    `ANC visits [monthly]` is a name, not a style.
    """

    def render_str(
        self,
        text: str,
        *,
        style: str | Style = "",
        justify: JustifyMethod | None = None,
        overflow: OverflowMethod | None = None,
        emoji: bool | None = None,
        markup: bool | None = None,
        highlight: bool | None = None,
        highlighter: HighlighterType | None = None,
    ) -> Text:
        """Render `text` with its style tags applied and every other bracket as written."""

        def _render(source: str, *, as_markup: bool | None) -> Text:
            return super(CliConsole, self).render_str(
                source,
                style=style,
                justify=justify,
                overflow=overflow,
                emoji=emoji,
                markup=as_markup,
                highlight=highlight,
                highlighter=highlighter,
            )

        if markup is False or (markup is None and not self._markup):
            return _render(text, as_markup=markup)
        try:
            return _render(_BRACKETED.sub(_escape_unless_style, text), as_markup=markup)
        except MarkupError:
            return _render(text, as_markup=False)


STDERR_CONSOLE = CliConsole(stderr=True)
