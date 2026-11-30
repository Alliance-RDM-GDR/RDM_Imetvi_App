# ui/standards_view.py
#
# HTML for the places that point users to the metadata standards: the line shown
# in the Recommended Fields tab, the Metadata Standard Info dialog and the
# "Standards" reference list that covers every context at once.

from html import escape

from i18n import tr
from metadata_profiles.standards_registry import STANDARDS_REGISTRY, get_standard_info


def _link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def link_items(info):
    """[(label, url)] for one registry entry: reference, secondary and any extra links."""
    items = [(info["standard_name"], info["reference_url"]),
             (info["secondary_label"], info["secondary_url"])]
    items.extend(info.get("extra_links") or [])
    return items


def standard_line_html(context_name):
    """One-line 'Reference standard: name · link · link' for the Recommended tab, or ''."""
    info = get_standard_info(context_name)
    if not info:
        return ""
    links = " · ".join(_link(url, label) for label, url in link_items(info))
    return f"<p><b>{escape(tr('ui_standards_reference'))}</b> {links}</p>"


def all_standards_html(current_context=None):
    """Every registered standard with its links; the current context comes first."""
    names = list(STANDARDS_REGISTRY)
    if current_context in names:
        names.remove(current_context)
        names.insert(0, current_context)
    parts = [f"<p>{escape(tr('ui_standards_intro'))}</p>"]
    for ctx in names:
        info = get_standard_info(ctx)
        marker = f" ← {escape(tr('ui_standards_current'))}" if ctx == current_context else ""
        parts.append(f"<h4 style='margin-bottom:2px;'>{escape(ctx)}{marker}</h4>")
        parts.append("<p style='margin-top:2px;'>"
                     + "<br>".join("• " + _link(url, label) for label, url in link_items(info)) + "</p>")
    return "".join(parts)
