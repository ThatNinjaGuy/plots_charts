# Chart Plotter with Plotly

Python scripts for creating beautiful and customizable charts using Plotly. Includes pie charts, bar charts, and line charts.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Quick Start - Import All Chart Types

```python
from src.charts import render_pie_chart, render_bar_chart, render_line_chart

# Now you can use any chart type!
```

### Pie Chart

```python
from src.pie_chart import render_pie_chart

labels = ['Apple', 'Banana', 'Orange', 'Grape']
values = [30, 25, 20, 25]

fig = render_pie_chart(labels, values, title="Fruit Distribution")
```

### Bar Chart

```python
from src.bar_chart import render_bar_chart

categories = ['Q1', 'Q2', 'Q3', 'Q4']
sales = [100, 150, 130, 180]

fig = render_bar_chart(
    x_values=categories,
    y_values=sales,
    title="Quarterly Sales",
    orientation='v'  # 'v' for vertical, 'h' for horizontal
)
```

### Line Chart

```python
from src.line_chart import render_line_chart

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
temperature = [32, 35, 42, 55, 68]

fig = render_line_chart(
    x_values=months,
    y_values=temperature,
    title="Temperature Trend",
    smooth_line=True
)
```

### Advanced Usage

```python
# Multiple series line chart
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
multiple_series = {
    '2023': [120, 150, 170, 200],
    '2024': [140, 180, 190, 230]
}

fig = render_line_chart(
    x_values=quarters,
    y_values=None,
    title="Quarterly Comparison",
    multiple_series=multiple_series,
    template="plotly_dark"
)
```

## Key Parameters

### Common Parameters (All Charts)

- `title`: Chart title
- `template`: Chart theme ("plotly", "plotly_dark", "plotly_white", etc.)
- `width/height`: Chart dimensions in pixels (default: 800x600)
- `save_to_file`: Save to file path (supports .html, .png, .jpg, .pdf, .svg)
- `show_chart`: Display chart in browser (default: True)

### Pie Chart Specific

- `labels`: List of labels for each slice
- `values`: List of values
- `colors`: Custom colors for slices
- `hole`: Size of center hole (0=pie, >0=donut)
- `textinfo`: Display info on slices ("label+percent", "value", etc.)
- `pull`: Pull out specific slices

### Bar Chart Specific

- `x_values`: X-axis values (categories)
- `y_values`: Y-axis values
- `orientation`: 'v' for vertical, 'h' for horizontal
- `multiple_series`: Dict for grouped bars
- `bargap`: Gap between bars

### Line Chart Specific

- `x_values`: X-axis values
- `y_values`: Y-axis values
- `line_color`: Line color
- `line_dash`: Line style ('solid', 'dash', 'dot', 'dashdot')
- `fill`: Fill area under line ('tozeroy' for area chart)
- `smooth_line`: Smooth curve interpolation
- `multiple_series`: Dict for multiple lines

## Examples

Run any of the scripts to see examples:

```bash
# Activate virtual environment first
source venv/bin/activate

# Interactive demo with menu
python examples/demo.py

# Or run servers
python servers/api_server.py    # REST API server on port 8000
python servers/mcp_server.py    # MCP server for AI integration
```

## Project Structure

```
plots_charts/
├── src/                       # Core chart library
│   ├── __init__.py
│   ├── charts.py             # Master module
│   ├── pie_chart.py          # Pie/donut charts
│   ├── bar_chart.py          # Bar charts
│   └── line_chart.py         # Line/area charts
├── servers/                   # Server implementations
│   ├── __init__.py
│   ├── api_server.py         # REST API server (port 8000)
│   └── mcp_server.py         # MCP server (AI integration)
├── examples/                  # Demo scripts
│   ├── __init__.py
│   └── demo.py               # Interactive demo
├── config/                    # Configuration files
│   └── mcp_config.json       # MCP configuration
├── venv/                      # Virtual environment
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## 🔌 MCP Server (AI Integration)

This library includes a full **Model Context Protocol (MCP)** server, allowing AI assistants like Claude to generate charts programmatically.

### What Gets Returned to MCP Clients

When using the MCP server, clients receive structured responses:

#### For HTML Charts

```json
{
  "content": [
    {"type": "text", "text": "✅ Chart generated successfully!..."},
    {
      "type": "resource",
      "resource": {
        "uri": "file:///path/to/chart.html",
        "mimeType": "text/html",
        "text": "<!DOCTYPE html>...full interactive chart..."
      }
    }
  ]
}
```

#### For Image Charts (PNG/JPG)

```json
{
  "content": [
    {"type": "text", "text": "✅ Chart generated successfully!..."},
    {
      "type": "image",
      "data": "base64_encoded_image_data",
      "mimeType": "image/png"
    }
  ]
}
```

### Available MCP Tools

- **`render_pie_chart`** - Create pie/donut charts
- **`render_bar_chart`** - Create bar charts (vertical/horizontal/grouped)
- **`render_line_chart`** - Create line/area charts (single/multiple series)

### Quick Start with Servers

```bash
# Install dependencies
pip install -r requirements.txt

# Run REST API server (easier for testing)
python servers/api_server.py

# Run MCP server (for AI integration)
python servers/mcp_server.py
```

## Features Summary

✅ **Pie Charts** - Standard pie charts and donut charts  
✅ **Bar Charts** - Vertical, horizontal, and grouped bar charts  
✅ **Line Charts** - Standard line, area charts, and multi-series  
✅ **Customizable** - Colors, themes, sizes, and more  
✅ **Export** - Save to HTML, PNG, JPG, PDF, or SVG  
✅ **Interactive** - All charts are interactive (hover, zoom, pan)  
✅ **Easy to Use** - Simple function calls with clear parameters  
🔌 **MCP Server** - Full Model Context Protocol server for AI integration
