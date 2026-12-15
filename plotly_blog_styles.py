"""Shared Plotly styling and exports for casagrande.de."""

from pathlib import Path

import plotly.graph_objects as go
import plotly.io as pio


# File suffix, built-in template, plot background, paper background
THEMES = {
    "White": ("plotly_white", "#F6F4EF", "#E6E6E6"),
    "Dark": ("plotly_dark", "#181a1b", "#27292A"),
}


def blog_template(theme="White"):
    """Return a fresh template, also usable directly in px or go."""
    base, plot, paper = THEMES[theme]
    template = go.layout.Template(pio.templates[base])
    template.layout.update(
        plot_bgcolor=plot,
        paper_bgcolor=paper,
        font_family="Crimson, serif",
        margin_t=60,
        xaxis=dict(dtick=1, tickformat=".0f"),
        yaxis=dict(rangemode="tozero"),
        title=dict(x=0.5, xanchor="center", font_size=20),
        legend=dict(itemclick="toggle", itemdoubleclick="toggleothers"),
    )
    for defaults in (template.data.scatter, template.data.scattergl):
        for trace in defaults:
            trace.update(marker_size=10, line_width=4)
    return template


def export_chart(fig, stem, *, show=False):
    """Save light and dark JSON files without changing the original figure."""
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    chart = go.Figure(fig)
    for theme in THEMES:
        chart.layout.template = blog_template(theme)
        chart.write_json(stem.parent / f"{stem.name}{theme}.json")
        if show:
            chart.show()
