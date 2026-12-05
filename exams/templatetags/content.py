"""Render question text: Markdown for structure, with math left intact for KaTeX.

Question content is written by staff in the admin panel, so raw HTML in it is
trusted. Math spans are pulled out before Markdown runs (Markdown would
otherwise turn "\\(" into "(") and put back HTML-escaped afterwards.
"""

import re
import uuid

import markdown
from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

register = template.Library()

MATH = re.compile(r"\\\(.+?\\\)|\\\[.+?\\\]", re.DOTALL)


def render(text, inline=False):
    spans = {}

    def stash(match):
        key = f"MATH{uuid.uuid4().hex}"
        spans[key] = escape(match.group(0))
        return key

    html = markdown.markdown(MATH.sub(stash, text), extensions=["tables", "sane_lists", "md_in_html"])
    for key, math in spans.items():
        html = html.replace(key, math)
    if inline and html.startswith("<p>") and html.endswith("</p>") and html.count("<p>") == 1:
        html = html[3:-4]
    return html


@register.filter
def content(text):
    return mark_safe(render(text or ""))


@register.filter
def inline_content(text):
    return mark_safe(render(text or "", inline=True))


@register.filter
def get_item(mapping, key):
    return mapping.get(key) if mapping else None


@register.filter
def handbook_places(ref):
    """'A › B; C › D' -> ['A › B', 'C › D']."""
    return [p.strip() for p in (ref or "").split(";") if p.strip()]
