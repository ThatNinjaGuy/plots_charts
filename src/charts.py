"""
Master module for all chart types.
Import all chart rendering functions from this module for convenience.
"""

from .pie_chart import render_pie_chart
from .bar_chart import render_bar_chart
from .line_chart import render_line_chart

__all__ = ['render_pie_chart', 'render_bar_chart', 'render_line_chart']


# Example usage
if __name__ == "__main__":
    print("=" * 60)
    print("CHART PLOTTING DEMO - All Chart Types")
    print("=" * 60)
    
    # 1. Pie Chart Example
    print("\n1. Creating Pie Chart...")
    labels = ['Desktop', 'Mobile', 'Tablet', 'Other']
    values = [55, 30, 10, 5]
    
    pie_fig = render_pie_chart(
        labels=labels,
        values=values,
        title="Device Usage Distribution",
        colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A'],
        hole=0.3,
        show_chart=False
    )
    print("   ✓ Pie chart created successfully")
    
    # 2. Bar Chart Example
    print("\n2. Creating Bar Chart...")
    categories = ['Q1', 'Q2', 'Q3', 'Q4']
    sales = [120, 150, 135, 180]
    
    bar_fig = render_bar_chart(
        x_values=categories,
        y_values=sales,
        title="Quarterly Sales Performance",
        x_label="Quarter",
        y_label="Sales ($1000s)",
        color='#4ECDC4',
        show_chart=False
    )
    print("   ✓ Bar chart created successfully")
    
    # 3. Line Chart Example
    print("\n3. Creating Line Chart...")
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    revenue = [45, 52, 48, 65, 70, 68]
    
    line_fig = render_line_chart(
        x_values=months,
        y_values=revenue,
        title="Monthly Revenue Trend",
        x_label="Month",
        y_label="Revenue ($1000s)",
        line_color='#FF6B6B',
        line_width=3,
        smooth_line=True,
        fill='tozeroy',
        show_chart=False
    )
    print("   ✓ Line chart created successfully")
    
    # 4. Multiple Series Comparison
    print("\n4. Creating Multi-Line Comparison Chart...")
    quarters = ['Q1', 'Q2', 'Q3', 'Q4']
    multiple_series = {
        'Product A': [100, 120, 115, 140],
        'Product B': [90, 110, 125, 135],
        'Product C': [120, 140, 130, 160]
    }
    
    comparison_fig = render_line_chart(
        x_values=quarters,
        y_values=None,
        title="Product Performance Comparison",
        x_label="Quarter",
        y_label="Revenue ($1000s)",
        multiple_series=multiple_series,
        line_width=3,
        marker_size=10,
        show_chart=False
    )
    print("   ✓ Comparison chart created successfully")
    
    print("\n" + "=" * 60)
    print("All charts created successfully!")
    print("=" * 60)
    print("\nTo display charts, set show_chart=True")
    print("To save charts, use save_to_file='filename.html'")

