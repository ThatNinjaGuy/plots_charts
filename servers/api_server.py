#!/usr/bin/env python3
"""
REST API Server for Chart Plotting
Test your charts using HTTP endpoints instead of MCP protocol
"""

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import base64
import os
import io
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.pie_chart import render_pie_chart
from src.bar_chart import render_bar_chart
from src.line_chart import render_line_chart

app = Flask(__name__)
CORS(app)  # Enable CORS for browser testing


@app.route('/', methods=['GET'])
def home():
    """API documentation"""
    return jsonify({
        "name": "Chart Plotter API",
        "version": "1.0.0",
        "endpoints": {
            "/api/pie-chart": {
                "method": "POST",
                "description": "Generate a pie or donut chart",
                "example": {
                    "labels": ["A", "B", "C"],
                    "values": [30, 50, 20],
                    "title": "My Pie Chart",
                    "output_format": "html"
                }
            },
            "/api/bar-chart": {
                "method": "POST",
                "description": "Generate a bar chart",
                "example": {
                    "x_values": ["Q1", "Q2", "Q3"],
                    "y_values": [100, 150, 130],
                    "title": "My Bar Chart",
                    "output_format": "html"
                }
            },
            "/api/line-chart": {
                "method": "POST",
                "description": "Generate a line chart",
                "example": {
                    "x_values": ["Jan", "Feb", "Mar"],
                    "y_values": [10, 15, 13],
                    "title": "My Line Chart",
                    "output_format": "html"
                }
            },
            "/health": {
                "method": "GET",
                "description": "Health check endpoint"
            }
        }
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({"status": "healthy", "service": "chart-plotter"})


@app.route('/api/pie-chart', methods=['POST'])
def create_pie_chart():
    """Generate a pie chart"""
    try:
        data = request.get_json()
        
        # Required fields
        labels = data.get('labels')
        values = data.get('values')
        
        if not labels or not values:
            return jsonify({
                "error": "Missing required fields: 'labels' and 'values'"
            }), 400
        
        # Optional fields
        title = data.get('title', 'Pie Chart')
        colors = data.get('colors')
        hole = data.get('hole', 0)
        template = data.get('template', 'plotly')
        output_format = data.get('output_format', 'html')
        filename = data.get('filename', 'pie_chart')
        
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
        
        return format_api_response(output_path, output_format, title, len(labels))
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/bar-chart', methods=['POST'])
def create_bar_chart():
    """Generate a bar chart"""
    try:
        data = request.get_json()
        
        # Required fields
        x_values = data.get('x_values')
        
        if not x_values:
            return jsonify({
                "error": "Missing required field: 'x_values'"
            }), 400
        
        # Optional fields
        y_values = data.get('y_values')
        title = data.get('title', 'Bar Chart')
        x_label = data.get('x_label', 'X Axis')
        y_label = data.get('y_label', 'Y Axis')
        orientation = data.get('orientation', 'v')
        color = data.get('color')
        multiple_series = data.get('multiple_series')
        template = data.get('template', 'plotly')
        output_format = data.get('output_format', 'html')
        filename = data.get('filename', 'bar_chart')
        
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
        
        return format_api_response(output_path, output_format, title, len(x_values))
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/line-chart', methods=['POST'])
def create_line_chart():
    """Generate a line chart"""
    try:
        data = request.get_json()
        
        # Required fields
        x_values = data.get('x_values')
        
        if not x_values:
            return jsonify({
                "error": "Missing required field: 'x_values'"
            }), 400
        
        # Optional fields
        y_values = data.get('y_values')
        title = data.get('title', 'Line Chart')
        x_label = data.get('x_label', 'X Axis')
        y_label = data.get('y_label', 'Y Axis')
        line_color = data.get('line_color')
        line_dash = data.get('line_dash', 'solid')
        smooth_line = data.get('smooth_line', False)
        fill = data.get('fill')
        multiple_series = data.get('multiple_series')
        template = data.get('template', 'plotly')
        output_format = data.get('output_format', 'html')
        filename = data.get('filename', 'line_chart')
        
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
        
        return format_api_response(output_path, output_format, title, len(x_values))
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def format_api_response(output_path, output_format, title, data_points):
    """Format the API response based on output format"""
    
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
            "data": html_content
        }
        return jsonify(response)
        
    elif output_format in ["png", "jpg"]:
        with open(output_path, 'rb') as f:
            image_data = base64.b64encode(f.read()).decode('utf-8')
        response["content"] = {
            "type": "image",
            "mime_type": f"image/{output_format}",
            "data": image_data
        }
        return jsonify(response)
        
    elif output_format == "svg":
        with open(output_path, 'r', encoding='utf-8') as f:
            svg_content = f.read()
        response["content"] = {
            "type": "svg",
            "data": svg_content
        }
        return jsonify(response)


if __name__ == '__main__':
    print("=" * 60)
    print("Chart Plotter REST API Server")
    print("=" * 60)
    print("\n🚀 Server starting on http://localhost:8000")
    print("\n📚 API Documentation:")
    print("   GET  http://localhost:8000/")
    print("   GET  http://localhost:8000/health")
    print("   POST http://localhost:8000/api/pie-chart")
    print("   POST http://localhost:8000/api/bar-chart")
    print("   POST http://localhost:8000/api/line-chart")
    print("\n💡 Example curl command:")
    print('   curl -X POST http://localhost:8000/api/pie-chart \\')
    print('        -H "Content-Type: application/json" \\')
    print('        -d \'{"labels":["A","B","C"],"values":[30,50,20]}\'')
    print("\n" + "=" * 60 + "\n")
    
    app.run(host='0.0.0.0', port=8000, debug=True)

