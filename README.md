# Plotly styles for casagrande.de

This project provides custom Plotly styles for [casagrande.de](https://casagrande.de) ([GitHub](https://github.com/laurentcasagrande/casagrande.de)) and exports Plotly charts as JSON files with light and dark themes.
## Installation

Install directly from GitHub:

```sh
python -m pip install git+https://github.com/laurentcasagrande/plotly-blog-styles.git
```

For Jupyter notebooks, run the following in a notebook cell
and restart the kernel after installation:

```python
%pip install git+https://github.com/laurentcasagrande/plotly-blog-styles.git
```

For local development, run the following from the cloned
repository directory to install the package in editable mode:

```sh
python -m pip install -e .
```


## Functions

### `render_chart(fig, stem=None, *, show=False, save=True)`

Preview or save both the White and Dark versions of a chart. The original figure stays unchanged.

- **fig** (Plotly figure, required) – The chart to style.
- **stem** (str or Path, optional only when `save=False`) – Output path without the extension. For example, `"chart"` produces `chartWhite.json` and `chartDark.json`.
- **show** (bool, optional) – Set to `True` to display both versions.
- **save** (bool, optional) – Set to `False` to skip writing JSON files.

Pass `show` and `save` by name, as in `render_chart(fig, show=True, save=False)`.

### `blog_template(theme="White")`

Return a Plotly template for a single theme.

- **theme** (str, optional) – Use `"White"` (default) or `"Dark"`.

```python
from plotly_blog_styles import blog_template

fig.update_layout(template=blog_template("Dark"))
```

## Example for usage in a project

```python
import plotly.express as px

fig = px.scatter(
    px.data.iris(),
    x="petal_length",
    y="petal_width",
    color="species",
    title="Iris Petal Measurements",
    labels={
        "petal_length": "Petal length (cm)",
        "petal_width": "Petal width (cm)",
        "species": "Species",
    },
)

# Override individual styling properties as needed.
fig.update_layout(title_font_color="red")

output_path = "Results/IrisPlot"

# Apply custom Plotly styling for my blog on casagrande.de and export both themes.
# Fall back to default Plotly styling if the package is not installed.
# Installation: https://github.com/laurentcasagrande/plotly-blog-styles/
try:
    from plotly_blog_styles import render_chart
except ModuleNotFoundError as exc:
    if exc.name != "plotly_blog_styles":
        raise

    print("plotly_blog_styles not installed. Using default styling.")
    fig.write_json(f"{output_path}.json")
    fig.show()
else:
    render_chart(fig, output_path, show=True, save=True)
```

With `plotly_blog_styles` installed, the example previews both themes and writes `Results/IrisPlotWhite.json` and `Results/IrisPlotDark.json` relative to the current working directory.
