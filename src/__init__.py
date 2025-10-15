"""
Chart plotting library with Plotly
Supports pie, bar, and line charts
"""

from .pie_chart import render_pie_chart
from .bar_chart import render_bar_chart
from .line_chart import render_line_chart

__all__ = ['render_pie_chart', 'render_bar_chart', 'render_line_chart']
__version__ = '1.0.0'

