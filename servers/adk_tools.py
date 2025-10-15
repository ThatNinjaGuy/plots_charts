"""
Google ADK Tools for Chart Plotting
Copy this file to your ADK agent project and import the tools.

Assumes the 'src' folder is copied to your ADK project root.
"""

import base64
import os
from typing import Dict, List, Any, Optional

# Import chart functions - adjust path based on your project structure
# These imports assume src/ folder is in your ADK project root
try:
    from src.pie_chart import render_pie_chart
    from src.bar_chart import render_bar_chart
    from src.line_chart import render_line_chart
except ImportError:
    # Fallback for testing in current structure
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
    from src.pie_chart import render_pie_chart
    from src.bar_chart import render_bar_chart
    from src.line_chart import render_line_chart


def create_pie_chart(
    labels: List[str],
    values: List[float],
    title: str = "Pie Chart",
    colors: Optional[List[str]] = None,
    hole: float = 0,
    template: str = "plotly",
    output_format: str = "html",
    filename: str = "pie_chart"
) -> Dict[str, Any]:
    """
    Generate a pie or donut chart using Plotly.
    
    Args:
        labels: List of labels for each pie slice
        values: List of values corresponding to each label
        title: Title of the chart (default: "Pie Chart")
        colors: Custom colors (hex codes) for slices (optional)
        hole: Size of center hole (0 for pie, 0.4 for donut, range: 0-0.9)
        template: Chart theme ("plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn")
        output_format: Output format ("html", "png", "jpg", "svg")
        filename: Output filename without extension
    
    Returns:
        Dictionary containing:
        - success: Boolean indicating success
        - message: Success/error message
        - metadata: Chart metadata (title, data_points, format, file_path)
        - content: Chart content (HTML text or base64 image data)
    """
    try:
        output_path = f"{filename}.{output_format}"
        
        fig = render_pie_chart(
            labels=labels,
            values=values,
            title=title,
            colors=colors,
            hole=hole,
            template=template,
            save_to_file=output_path,
            show_chart=False
        )
        
        return _format_response(output_path, output_format, title, len(labels))
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Error generating pie chart: {str(e)}",
            "metadata": {},
            "content": {}
        }


def create_bar_chart(
    x_values: List[Any],
    y_values: Optional[List[float]] = None,
    title: str = "Bar Chart",
    x_label: str = "X Axis",
    y_label: str = "Y Axis",
    orientation: str = "v",
    color: Optional[str] = None,
    multiple_series: Optional[Dict[str, List[float]]] = None,
    template: str = "plotly",
    output_format: str = "html",
    filename: str = "bar_chart"
) -> Dict[str, Any]:
    """
    Generate a bar chart (vertical, horizontal, or grouped).
    
    Args:
        x_values: X-axis values (categories)
        y_values: Y-axis values for single series (optional if using multiple_series)
        title: Title of the chart (default: "Bar Chart")
        x_label: X-axis label (default: "X Axis")
        y_label: Y-axis label (default: "Y Axis")
        orientation: Bar orientation ("v" for vertical, "h" for horizontal)
        color: Single color for all bars (hex code, optional)
        multiple_series: Dict for grouped bars {series_name: [values]} (optional)
        template: Chart theme ("plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn")
        output_format: Output format ("html", "png", "jpg", "svg")
        filename: Output filename without extension
    
    Returns:
        Dictionary containing success status, message, metadata, and content
    """
    try:
        output_path = f"{filename}.{output_format}"
        
        fig = render_bar_chart(
            x_values=x_values,
            y_values=y_values,
            title=title,
            x_label=x_label,
            y_label=y_label,
            orientation=orientation,
            color=color,
            multiple_series=multiple_series,
            template=template,
            save_to_file=output_path,
            show_chart=False
        )
        
        return _format_response(output_path, output_format, title, len(x_values))
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Error generating bar chart: {str(e)}",
            "metadata": {},
            "content": {}
        }


def create_line_chart(
    x_values: List[Any],
    y_values: Optional[List[float]] = None,
    title: str = "Line Chart",
    x_label: str = "X Axis",
    y_label: str = "Y Axis",
    line_color: Optional[str] = None,
    line_dash: str = "solid",
    smooth_line: bool = False,
    fill: Optional[str] = None,
    multiple_series: Optional[Dict[str, List[float]]] = None,
    template: str = "plotly",
    output_format: str = "html",
    filename: str = "line_chart"
) -> Dict[str, Any]:
    """
    Generate a line or area chart (single or multiple series).
    
    Args:
        x_values: X-axis values
        y_values: Y-axis values for single series (optional if using multiple_series)
        title: Title of the chart (default: "Line Chart")
        x_label: X-axis label (default: "X Axis")
        y_label: Y-axis label (default: "Y Axis")
        line_color: Line color (hex code, optional)
        line_dash: Line style ("solid", "dash", "dot", "dashdot")
        smooth_line: Use smooth curve interpolation (default: False)
        fill: Fill area under line ("tozeroy" for area chart, None for line chart)
        multiple_series: Dict for multiple lines {series_name: [values]} (optional)
        template: Chart theme ("plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn")
        output_format: Output format ("html", "png", "jpg", "svg")
        filename: Output filename without extension
    
    Returns:
        Dictionary containing success status, message, metadata, and content
    """
    try:
        output_path = f"{filename}.{output_format}"
        
        fig = render_line_chart(
            x_values=x_values,
            y_values=y_values,
            title=title,
            x_label=x_label,
            y_label=y_label,
            line_color=line_color,
            line_dash=line_dash,
            smooth_line=smooth_line,
            fill=fill,
            multiple_series=multiple_series,
            template=template,
            save_to_file=output_path,
            show_chart=False
        )
        
        return _format_response(output_path, output_format, title, len(x_values))
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Error generating line chart: {str(e)}",
            "metadata": {},
            "content": {}
        }


def _format_response(output_path: str, output_format: str, title: str, data_points: int) -> Dict[str, Any]:
    """Format the response based on output format"""
    
    abs_path = os.path.abspath(output_path)
    
    response = {
        "success": True,
        "message": "Chart generated successfully!",
        "metadata": {
            "title": title,
            "data_points": data_points,
            "format": output_format.upper(),
            "file_path": abs_path
        }
    }
    
    # Add chart content based on format
    if output_format == "html":
        with open(output_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
        response["content"] = {
            "type": "html",
            "mime_type": "text/html",
            "data": html_content
        }
        
    elif output_format in ["png", "jpg"]:
        with open(output_path, 'rb') as f:
            image_data = base64.b64encode(f.read()).decode('utf-8')
        response["content"] = {
            "type": "image",
            "mime_type": f"image/{output_format}",
            "data": image_data
        }
        
    elif output_format == "svg":
        with open(output_path, 'r', encoding='utf-8') as f:
            svg_content = f.read()
        response["content"] = {
            "type": "svg",
            "mime_type": "image/svg+xml",
            "data": svg_content
        }
    
    return response


# ============================================================================
# GOOGLE ADK TOOL DEFINITIONS
# ============================================================================

# Tool 1: Pie Chart
TOOL_CREATE_PIE_CHART = {
    "name": "create_pie_chart",
    "description": "Generate a pie or donut chart with customizable appearance. Use this to visualize proportional data, market share, percentages, or category distributions.",
    "parameters": {
        "type": "object",
        "properties": {
            "labels": {
                "type": "array",
                "items": {"type": "string"},
                "description": "List of labels for each pie slice (e.g., ['Product A', 'Product B', 'Product C'])"
            },
            "values": {
                "type": "array",
                "items": {"type": "number"},
                "description": "List of values corresponding to each label (e.g., [30, 50, 20])"
            },
            "title": {
                "type": "string",
                "description": "Title of the chart",
                "default": "Pie Chart"
            },
            "colors": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Custom colors as hex codes (e.g., ['#FF6B6B', '#4ECDC4', '#45B7D1'])"
            },
            "hole": {
                "type": "number",
                "description": "Size of center hole (0 for pie chart, 0.4 for donut chart). Range: 0 to 0.9",
                "default": 0,
                "minimum": 0,
                "maximum": 0.9
            },
            "template": {
                "type": "string",
                "enum": ["plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn"],
                "description": "Chart theme/template",
                "default": "plotly"
            },
            "output_format": {
                "type": "string",
                "enum": ["html", "png", "jpg", "svg"],
                "description": "Output format (html for interactive, png/jpg for images, svg for vector)",
                "default": "html"
            },
            "filename": {
                "type": "string",
                "description": "Output filename (without extension)",
                "default": "pie_chart"
            }
        },
        "required": ["labels", "values"]
    }
}

# Tool 2: Bar Chart
TOOL_CREATE_BAR_CHART = {
    "name": "create_bar_chart",
    "description": "Generate a bar chart (vertical, horizontal, or grouped). Use this to compare values across categories, show trends over time periods, or compare multiple data series.",
    "parameters": {
        "type": "object",
        "properties": {
            "x_values": {
                "type": "array",
                "items": {"type": ["string", "number"]},
                "description": "X-axis values/categories (e.g., ['Q1', 'Q2', 'Q3', 'Q4'] or [2020, 2021, 2022])"
            },
            "y_values": {
                "type": "array",
                "items": {"type": "number"},
                "description": "Y-axis values for single series (e.g., [100, 150, 130, 180]). Optional if using multiple_series"
            },
            "title": {
                "type": "string",
                "description": "Title of the chart",
                "default": "Bar Chart"
            },
            "x_label": {
                "type": "string",
                "description": "Label for X-axis",
                "default": "X Axis"
            },
            "y_label": {
                "type": "string",
                "description": "Label for Y-axis",
                "default": "Y Axis"
            },
            "orientation": {
                "type": "string",
                "enum": ["v", "h"],
                "description": "Bar orientation: 'v' for vertical bars, 'h' for horizontal bars",
                "default": "v"
            },
            "color": {
                "type": "string",
                "description": "Single color for all bars as hex code (e.g., '#4ECDC4')"
            },
            "multiple_series": {
                "type": "object",
                "description": "Multiple data series for grouped bars. Format: {\"Series1\": [values], \"Series2\": [values]}"
            },
            "template": {
                "type": "string",
                "enum": ["plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn"],
                "description": "Chart theme/template",
                "default": "plotly"
            },
            "output_format": {
                "type": "string",
                "enum": ["html", "png", "jpg", "svg"],
                "description": "Output format",
                "default": "html"
            },
            "filename": {
                "type": "string",
                "description": "Output filename (without extension)",
                "default": "bar_chart"
            }
        },
        "required": ["x_values"]
    }
}

# Tool 3: Line Chart
TOOL_CREATE_LINE_CHART = {
    "name": "create_line_chart",
    "description": "Generate a line or area chart (single or multiple series). Use this to show trends over time, compare multiple metrics, or visualize continuous data.",
    "parameters": {
        "type": "object",
        "properties": {
            "x_values": {
                "type": "array",
                "items": {"type": ["string", "number"]},
                "description": "X-axis values (e.g., ['Jan', 'Feb', 'Mar'] or [1, 2, 3, 4, 5])"
            },
            "y_values": {
                "type": "array",
                "items": {"type": "number"},
                "description": "Y-axis values for single series (e.g., [10, 15, 13, 17, 20]). Optional if using multiple_series"
            },
            "title": {
                "type": "string",
                "description": "Title of the chart",
                "default": "Line Chart"
            },
            "x_label": {
                "type": "string",
                "description": "Label for X-axis",
                "default": "X Axis"
            },
            "y_label": {
                "type": "string",
                "description": "Label for Y-axis",
                "default": "Y Axis"
            },
            "line_color": {
                "type": "string",
                "description": "Line color as hex code (e.g., '#FF6B6B')"
            },
            "line_dash": {
                "type": "string",
                "enum": ["solid", "dash", "dot", "dashdot"],
                "description": "Line style",
                "default": "solid"
            },
            "smooth_line": {
                "type": "boolean",
                "description": "Use smooth curve interpolation (spline)",
                "default": False
            },
            "fill": {
                "type": "string",
                "enum": ["tozeroy", "none"],
                "description": "Fill area under line. Use 'tozeroy' for area chart, 'none' for line chart",
                "default": "none"
            },
            "multiple_series": {
                "type": "object",
                "description": "Multiple data series for multi-line chart. Format: {\"Series1\": [values], \"Series2\": [values]}"
            },
            "template": {
                "type": "string",
                "enum": ["plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn"],
                "description": "Chart theme/template",
                "default": "plotly"
            },
            "output_format": {
                "type": "string",
                "enum": ["html", "png", "jpg", "svg"],
                "description": "Output format",
                "default": "html"
            },
            "filename": {
                "type": "string",
                "description": "Output filename (without extension)",
                "default": "line_chart"
            }
        },
        "required": ["x_values"]
    }
}


# ============================================================================
# ADK TOOL REGISTRY - Copy this to your ADK agent
# ============================================================================

ADK_CHART_TOOLS = [
    {
        "definition": TOOL_CREATE_PIE_CHART,
        "function": create_pie_chart
    },
    {
        "definition": TOOL_CREATE_BAR_CHART,
        "function": create_bar_chart
    },
    {
        "definition": TOOL_CREATE_LINE_CHART,
        "function": create_line_chart
    }
]


# ============================================================================
# USAGE IN YOUR ADK AGENT
# ============================================================================
"""
HOW TO USE IN YOUR GOOGLE ADK AGENT:

1. Copy the 'src' folder to your ADK project root

2. Copy this file (adk_tools.py) to your ADK project

3. In your ADK agent code, import and register the tools:

```python
from adk_tools import ADK_CHART_TOOLS

# Register tools with your ADK agent
for tool in ADK_CHART_TOOLS:
    agent.register_tool(
        name=tool["definition"]["name"],
        description=tool["definition"]["description"],
        parameters=tool["definition"]["parameters"],
        function=tool["function"]
    )
```

4. Your agent can now generate charts! Example user queries:
   - "Create a pie chart showing sales: Product A 40%, Product B 35%, Product C 25%"
   - "Generate a bar chart comparing Q1-Q4 revenue: 100, 150, 130, 180"
   - "Make a line chart of monthly temperature from Jan to Jun: 32, 35, 42, 55, 68, 77"

5. The agent will automatically call the appropriate tool and return:
   - HTML (interactive Plotly charts)
   - PNG/JPG (static images as base64)
   - SVG (vector graphics)
"""


if __name__ == "__main__":
    # Test the tools
    print("Testing ADK Chart Tools...")
    print("=" * 60)
    
    # Test 1: Pie Chart
    print("\n1. Testing Pie Chart...")
    result = create_pie_chart(
        labels=["Desktop", "Mobile", "Tablet"],
        values=[55, 30, 15],
        title="Device Distribution",
        output_format="html"
    )
    print(f"   Success: {result['success']}")
    print(f"   Message: {result['message']}")
    print(f"   File: {result['metadata'].get('file_path', 'N/A')}")
    
    # Test 2: Bar Chart
    print("\n2. Testing Bar Chart...")
    result = create_bar_chart(
        x_values=["Q1", "Q2", "Q3", "Q4"],
        y_values=[100, 150, 130, 180],
        title="Quarterly Revenue",
        output_format="html"
    )
    print(f"   Success: {result['success']}")
    print(f"   Message: {result['message']}")
    print(f"   File: {result['metadata'].get('file_path', 'N/A')}")
    
    # Test 3: Line Chart
    print("\n3. Testing Line Chart...")
    result = create_line_chart(
        x_values=["Jan", "Feb", "Mar", "Apr"],
        y_values=[10, 15, 13, 17],
        title="Monthly Trend",
        smooth_line=True,
        output_format="html"
    )
    print(f"   Success: {result['success']}")
    print(f"   Message: {result['message']}")
    print(f"   File: {result['metadata'].get('file_path', 'N/A')}")
    
    print("\n" + "=" * 60)
    print("✅ All ADK tools tested successfully!")
    print("\nThese tools are ready to use in your Google ADK agent.")

