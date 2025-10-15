#!/usr/bin/env python3
"""
MCP Server for Chart Plotting Library
Exposes pie, bar, and line chart generation as MCP tools.
"""

import json
import base64
import os
from typing import Any
import asyncio

try:
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp.types import Tool, TextContent, ImageContent, EmbeddedResource
except ImportError:
    print("Error: mcp package not installed. Install with: pip install mcp")
    exit(1)

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.pie_chart import render_pie_chart
from src.bar_chart import render_bar_chart
from src.line_chart import render_line_chart


# Initialize MCP server
app = Server("chart-plotter")


def encode_image_to_base64(file_path: str) -> str:
    """Convert image file to base64 string"""
    with open(file_path, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')


def read_html_file(file_path: str) -> str:
    """Read HTML file content"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available chart generation tools"""
    return [
        Tool(
            name="render_pie_chart",
            description="Generate a pie or donut chart with customizable appearance",
            inputSchema={
                "type": "object",
                "properties": {
                    "labels": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of labels for each pie slice"
                    },
                    "values": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "List of values corresponding to each label"
                    },
                    "title": {
                        "type": "string",
                        "description": "Title of the chart",
                        "default": "Pie Chart"
                    },
                    "colors": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Custom colors (hex codes) for slices"
                    },
                    "hole": {
                        "type": "number",
                        "description": "Size of center hole (0 for pie, 0.4 for donut)",
                        "default": 0,
                        "minimum": 0,
                        "maximum": 0.9
                    },
                    "template": {
                        "type": "string",
                        "description": "Chart theme",
                        "enum": ["plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn"],
                        "default": "plotly"
                    },
                    "output_format": {
                        "type": "string",
                        "description": "Output format",
                        "enum": ["html", "png", "jpg", "svg"],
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
        ),
        Tool(
            name="render_bar_chart",
            description="Generate a bar chart (vertical, horizontal, or grouped)",
            inputSchema={
                "type": "object",
                "properties": {
                    "x_values": {
                        "type": "array",
                        "items": {"type": ["string", "number"]},
                        "description": "X-axis values (categories)"
                    },
                    "y_values": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "Y-axis values (single series)"
                    },
                    "title": {
                        "type": "string",
                        "description": "Title of the chart",
                        "default": "Bar Chart"
                    },
                    "x_label": {
                        "type": "string",
                        "description": "X-axis label",
                        "default": "X Axis"
                    },
                    "y_label": {
                        "type": "string",
                        "description": "Y-axis label",
                        "default": "Y Axis"
                    },
                    "orientation": {
                        "type": "string",
                        "description": "Bar orientation",
                        "enum": ["v", "h"],
                        "default": "v"
                    },
                    "color": {
                        "type": "string",
                        "description": "Single color for all bars (hex code)"
                    },
                    "multiple_series": {
                        "type": "object",
                        "description": "Multiple series for grouped bars {series_name: [values]}"
                    },
                    "template": {
                        "type": "string",
                        "description": "Chart theme",
                        "enum": ["plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn"],
                        "default": "plotly"
                    },
                    "output_format": {
                        "type": "string",
                        "description": "Output format",
                        "enum": ["html", "png", "jpg", "svg"],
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
        ),
        Tool(
            name="render_line_chart",
            description="Generate a line or area chart (single or multiple series)",
            inputSchema={
                "type": "object",
                "properties": {
                    "x_values": {
                        "type": "array",
                        "items": {"type": ["string", "number"]},
                        "description": "X-axis values"
                    },
                    "y_values": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "Y-axis values (single series)"
                    },
                    "title": {
                        "type": "string",
                        "description": "Title of the chart",
                        "default": "Line Chart"
                    },
                    "x_label": {
                        "type": "string",
                        "description": "X-axis label",
                        "default": "X Axis"
                    },
                    "y_label": {
                        "type": "string",
                        "description": "Y-axis label",
                        "default": "Y Axis"
                    },
                    "line_color": {
                        "type": "string",
                        "description": "Line color (hex code)"
                    },
                    "line_dash": {
                        "type": "string",
                        "description": "Line style",
                        "enum": ["solid", "dash", "dot", "dashdot"],
                        "default": "solid"
                    },
                    "smooth_line": {
                        "type": "boolean",
                        "description": "Use smooth curve interpolation",
                        "default": false
                    },
                    "fill": {
                        "type": "string",
                        "description": "Fill area under line",
                        "enum": ["none", "tozeroy"],
                        "default": "none"
                    },
                    "multiple_series": {
                        "type": "object",
                        "description": "Multiple series {series_name: [values]}"
                    },
                    "template": {
                        "type": "string",
                        "description": "Chart theme",
                        "enum": ["plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn"],
                        "default": "plotly"
                    },
                    "output_format": {
                        "type": "string",
                        "description": "Output format",
                        "enum": ["html", "png", "jpg", "svg"],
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
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent | ImageContent | EmbeddedResource]:
    """Handle tool calls and return results"""
    
    try:
        if name == "render_pie_chart":
            return await handle_pie_chart(arguments)
        elif name == "render_bar_chart":
            return await handle_bar_chart(arguments)
        elif name == "render_line_chart":
            return await handle_line_chart(arguments)
        else:
            return [TextContent(
                type="text",
                text=f"Error: Unknown tool '{name}'"
            )]
    except Exception as e:
        return [TextContent(
            type="text",
            text=f"Error generating chart: {str(e)}"
        )]


async def handle_pie_chart(args: dict) -> list[TextContent | ImageContent | EmbeddedResource]:
    """Generate pie chart and return result"""
    
    # Extract parameters
    labels = args["labels"]
    values = args["values"]
    title = args.get("title", "Pie Chart")
    colors = args.get("colors")
    hole = args.get("hole", 0)
    template = args.get("template", "plotly")
    output_format = args.get("output_format", "html")
    filename = args.get("filename", "pie_chart")
    
    # Generate chart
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
    
    # Return result based on format
    return await format_response(output_path, output_format, title, len(labels))


async def handle_bar_chart(args: dict) -> list[TextContent | ImageContent | EmbeddedResource]:
    """Generate bar chart and return result"""
    
    # Extract parameters
    x_values = args["x_values"]
    y_values = args.get("y_values")
    title = args.get("title", "Bar Chart")
    x_label = args.get("x_label", "X Axis")
    y_label = args.get("y_label", "Y Axis")
    orientation = args.get("orientation", "v")
    color = args.get("color")
    multiple_series = args.get("multiple_series")
    template = args.get("template", "plotly")
    output_format = args.get("output_format", "html")
    filename = args.get("filename", "bar_chart")
    
    # Generate chart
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
    
    # Return result based on format
    data_points = len(x_values)
    return await format_response(output_path, output_format, title, data_points)


async def handle_line_chart(args: dict) -> list[TextContent | ImageContent | EmbeddedResource]:
    """Generate line chart and return result"""
    
    # Extract parameters
    x_values = args["x_values"]
    y_values = args.get("y_values")
    title = args.get("title", "Line Chart")
    x_label = args.get("x_label", "X Axis")
    y_label = args.get("y_label", "Y Axis")
    line_color = args.get("line_color")
    line_dash = args.get("line_dash", "solid")
    smooth_line = args.get("smooth_line", False)
    fill = args.get("fill", "none")
    if fill == "none":
        fill = None
    multiple_series = args.get("multiple_series")
    template = args.get("template", "plotly")
    output_format = args.get("output_format", "html")
    filename = args.get("filename", "line_chart")
    
    # Generate chart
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
    
    # Return result based on format
    data_points = len(x_values)
    return await format_response(output_path, output_format, title, data_points)


async def format_response(
    output_path: str, 
    output_format: str, 
    title: str, 
    data_points: int
) -> list[TextContent | ImageContent | EmbeddedResource]:
    """Format the response based on output format"""
    
    abs_path = os.path.abspath(output_path)
    
    response = []
    
    # Add success message
    response.append(TextContent(
        type="text",
        text=f"✅ Chart generated successfully!\n"
             f"Title: {title}\n"
             f"Data points: {data_points}\n"
             f"Format: {output_format.upper()}\n"
             f"Saved to: {abs_path}"
    ))
    
    # Add chart content based on format
    if output_format == "html":
        html_content = read_html_file(output_path)
        response.append(EmbeddedResource(
            type="resource",
            resource={
                "uri": f"file://{abs_path}",
                "mimeType": "text/html",
                "text": html_content
            }
        ))
    elif output_format in ["png", "jpg"]:
        image_data = encode_image_to_base64(output_path)
        mime_type = f"image/{output_format}"
        response.append(ImageContent(
            type="image",
            data=image_data,
            mimeType=mime_type
        ))
    elif output_format == "svg":
        svg_content = read_html_file(output_path)
        response.append(EmbeddedResource(
            type="resource",
            resource={
                "uri": f"file://{abs_path}",
                "mimeType": "image/svg+xml",
                "text": svg_content
            }
        ))
    
    return response


async def main():
    """Run the MCP server"""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())

