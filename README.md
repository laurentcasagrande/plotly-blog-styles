# Plotly styles for casagrande.de

This project provides custom Plotly styles for [casagrande.de](https://casagrande.de) ([GitHub](https://github.com/laurentcasagrande/casagrande.de)) and supports light and dark chart exports in interactive and static formats.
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

### `render_chart(fig, stem=None, *, show=True, save=False, format="json")`

Preview or save both the White and Dark versions of a chart. The original figure stays unchanged. By default, both versions are displayed without saving any files.

- **`fig`** (Plotly Figure, required) - The chart to style.
- **`stem`** (str or Path, required when `save=True`, default: `None`) - Output path without the extension.
- **`show`** (bool, optional, default: `True`) - Display both chart versions.
- **`save`** (bool, optional, default: `False`) - Save both chart versions to files.
- **`format`** (str, optional, default: `"json"`) - Output file format. 
  - Interactive formats: `"json"`, `"html"`.
  - Static formats: `"png"`, `"jpg"`, `"jpeg"`, `"webp"`, `"svg"` and `"pdf"`.

**Note:** Static exports require Chrome or Chromium to be installed.

Pass `show`, `save` and `format` as keyword arguments, as in
`render_chart(fig, show=True, save=False, format="json")`.

### `blog_template(theme="White")`

Return a Plotly template for a single theme.

- **`theme`** (str, optional, default: `"White"`) - Supported values: `"White"` and `"Dark"`.

```python
from plotly_blog_styles import blog_template

fig.update_layout(template=blog_template("Dark"))
```

## Usage example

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
