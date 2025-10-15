# Google ADK Integration Guide

## 📦 Files to Copy to Your ADK Project

### 1. Copy the `src/` folder

```
your-adk-project/
├── src/                    # ← Copy this entire folder
│   ├── __init__.py
│   ├── charts.py
│   ├── pie_chart.py
│   ├── bar_chart.py
│   └── line_chart.py
```

### 2. Copy `servers/adk_tools.py`

```
your-adk-project/
├── src/                    # Chart library
├── adk_tools.py           # ← Copy this file
└── your_agent.py          # Your ADK agent code
```

### 3. Install dependencies in your ADK project

```bash
pip install plotly kaleido
```

---

## 🚀 Integration Steps

### Step 1: Import Tools in Your ADK Agent

```python
from adk_tools import ADK_CHART_TOOLS

# Initialize your ADK agent
agent = YourADKAgent()

# Register all chart tools
for tool in ADK_CHART_TOOLS:
    agent.register_tool(
        name=tool["definition"]["name"],
        description=tool["definition"]["description"],
        parameters=tool["definition"]["parameters"],
        function=tool["function"]
    )
```

### Step 2: Your Agent is Now Ready

Users can now ask your agent to create charts:

**User:** "Create a pie chart showing market share: Company A 40%, Company B 35%, Company C 25%"

**Agent Response:**

```json
{
  "success": true,
  "message": "Chart generated successfully!",
  "metadata": {
    "title": "Market Share",
    "data_points": 3,
    "format": "HTML",
    "file_path": "/path/to/pie_chart.html"
  },
  "content": {
    "type": "html",
    "mime_type": "text/html",
    "data": "<!DOCTYPE html>...interactive chart..."
  }
}
```

---

## 🎯 Available Tools

### 1. `create_pie_chart`

**Use for:** Proportions, percentages, market share, category distribution

**Example User Queries:**

- "Show me a pie chart of sales by region"
- "Create a donut chart of budget allocation"
- "Visualize the survey results as a pie chart"

**Parameters:**

- `labels` (required): List of strings
- `values` (required): List of numbers
- `title`: Chart title
- `colors`: Custom hex colors
- `hole`: 0 for pie, 0.4 for donut
- `template`: Theme (plotly, plotly_dark, etc.)
- `output_format`: html, png, jpg, or svg

---

### 2. `create_bar_chart`

**Use for:** Comparisons, rankings, time periods, grouped data

**Example User Queries:**

- "Generate a bar chart comparing quarterly revenue"
- "Show me horizontal bars of top 5 products"
- "Create a grouped bar chart for 2023 vs 2024"

**Parameters:**

- `x_values` (required): Categories or time periods
- `y_values`: Values (for single series)
- `multiple_series`: Dict for grouped bars
- `orientation`: "v" (vertical) or "h" (horizontal)
- `color`: Single color for all bars
- `x_label`, `y_label`: Axis labels
- `template`: Theme
- `output_format`: html, png, jpg, or svg

---

### 3. `create_line_chart`

**Use for:** Trends, time series, continuous data, multiple metrics

**Example User Queries:**

- "Plot temperature trends over the year"
- "Show me a line chart of stock prices"
- "Create an area chart of website traffic"
- "Compare sales trends for three products"

**Parameters:**

- `x_values` (required): X-axis values
- `y_values`: Y-axis values (for single line)
- `multiple_series`: Dict for multiple lines
- `line_color`: Hex color
- `line_dash`: "solid", "dash", "dot", "dashdot"
- `smooth_line`: Boolean for smooth curves
- `fill`: "tozeroy" for area chart
- `template`: Theme
- `output_format`: html, png, jpg, or svg

---

## 💡 Response Format

All tools return the same structure:

```python
{
    "success": True/False,
    "message": "Chart generated successfully!" or "Error: ...",
    "metadata": {
        "title": "Chart Title",
        "data_points": 4,
        "format": "HTML",
        "file_path": "/absolute/path/to/chart.html"
    },
    "content": {
        "type": "html" | "image" | "svg",
        "mime_type": "text/html" | "image/png" | "image/svg+xml",
        "data": "Full HTML string or base64 encoded image"
    }
}
```

### For HTML Output

- Returns full interactive Plotly HTML
- User can hover, zoom, pan
- Best for interactive dashboards

### For PNG/JPG Output

- Returns base64 encoded image
- Static image ready to display
- Best for reports and documents

### For SVG Output

- Returns SVG XML as text
- Scalable vector graphics
- Best for high-quality prints

---

## 🧪 Testing Your Integration

```python
# Test script for your ADK agent
from adk_tools import create_pie_chart, create_bar_chart, create_line_chart

# Test 1: Simple pie chart
result = create_pie_chart(
    labels=["A", "B", "C"],
    values=[30, 50, 20],
    title="Test Pie Chart"
)
print(f"Success: {result['success']}")

# Test 2: Bar chart with custom colors
result = create_bar_chart(
    x_values=["Q1", "Q2", "Q3"],
    y_values=[100, 150, 130],
    color="#4ECDC4",
    title="Test Bar Chart"
)
print(f"Success: {result['success']}")

# Test 3: Multi-line chart
result = create_line_chart(
    x_values=["Jan", "Feb", "Mar"],
    multiple_series={
        "Product A": [100, 120, 115],
        "Product B": [90, 110, 125]
    },
    title="Test Line Chart"
)
print(f"Success: {result['success']}")
```

---

## 📋 Complete Integration Checklist

- [ ] Copy `src/` folder to ADK project
- [ ] Copy `servers/adk_tools.py` to ADK project
- [ ] Install `plotly` and `kaleido` dependencies
- [ ] Import `ADK_CHART_TOOLS` in your agent code
- [ ] Register all tools with your ADK agent
- [ ] Test each tool with sample data
- [ ] Deploy your enhanced ADK agent!

---

## 🎨 Example User Conversations

**User:** "I have sales data for Q1-Q4: 120k, 150k, 135k, 180k. Show me a bar chart."

**Agent:** *Calls `create_bar_chart` tool*

**Result:** Interactive bar chart with quarterly sales

---

**User:** "Create a donut chart showing our budget: Engineering 45%, Sales 30%, Marketing 25%"

**Agent:** *Calls `create_pie_chart` with hole=0.4*

**Result:** Donut chart with budget breakdown

---

**User:** "Compare monthly revenue for 2023 and 2024 in a line chart"

**Agent:** *Calls `create_line_chart` with multiple_series*

**Result:** Multi-line chart showing year-over-year comparison

---

## 🔧 Troubleshooting

**Import Error:**

```
ModuleNotFoundError: No module named 'src'
```

**Solution:** Make sure the `src/` folder is in your ADK project root.

**Chart Not Displaying:**

- Check that `output_format="html"` for interactive charts
- Verify the file was saved successfully
- Check `result['metadata']['file_path']` for location

**Base64 Image Too Large:**

- Use PNG instead of JPG for smaller file sizes
- Or save to disk and return file path only

---

## 📚 Additional Resources

- **Plotly Documentation:** <https://plotly.com/python/>
- **ADK Documentation:** [Your ADK docs link]
- **Source Code:** Check `servers/adk_tools.py` for implementation details

---

Your Google ADK agent now has powerful charting capabilities! 🎉
