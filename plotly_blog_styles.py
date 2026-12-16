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
    """Return a new Plotly template for use with Plotly Express or Graph Objects.

    Args:
        theme: Case-sensitive theme name, either "White" (default) or "Dark".

    Raises:
        KeyError: If the theme name is unknown.
    """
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


def render_chart(fig, stem=None, *, show=True, save=False, format="json", **kwargs):
    """Preview or save White and Dark copies of a Plotly figure.

    Args:
        fig: Figure to style. The original stays unchanged.
        stem: Output path without an extension. For example, "Results/Iris"
            produces IrisWhite.json and IrisDark.json in Results by default.
        show: Display both versions (default True).
        save: Write both files and create missing directories (default False).
        format: Output format when saving. Choose json (default), html, png,
            jpg, jpeg, webp, svg, or pdf.
        **kwargs: Options passed to the Plotly writer, such as width and
            height for static images. These options do not affect previews.

    Raises:
        ValueError: If save is True and stem is None.
    """
    chart = go.Figure(fig)

    if save:
        if stem is None:
            raise ValueError("stem is required when save=True")

        stem = Path(stem)
        stem.parent.mkdir(parents=True, exist_ok=True)

        format = format.lower()
        writers = {
            "json": chart.write_json,
            "html": chart.write_html,
        }
        writer = writers.get(format, chart.write_image)
    
    for theme in THEMES:
        chart.layout.template = blog_template(theme)

        if save:
            writer(stem.parent / f"{stem.name}{theme}.{format}", **kwargs)

        if show:
            chart.show()
