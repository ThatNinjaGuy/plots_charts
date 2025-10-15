"""
Simple demo script showing how to use all chart types.
This is a quick reference guide for common use cases.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.charts import render_pie_chart, render_bar_chart, render_line_chart


def demo_pie_chart():
    """Basic pie chart example"""
    print("\n📊 PIE CHART DEMO")
    labels = ['Apple', 'Banana', 'Orange', 'Grape', 'Mango']
    values = [30, 25, 20, 15, 10]
    
    render_pie_chart(
        labels=labels,
        values=values,
        title="Fruit Distribution",
        show_chart=True
    )


def demo_donut_chart():
    """Donut chart with custom colors"""
    print("\n🍩 DONUT CHART DEMO")
    labels = ['Product A', 'Product B', 'Product C', 'Product D']
    values = [40, 30, 20, 10]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    
    render_pie_chart(
        labels=labels,
        values=values,
        title="Product Sales",
        colors=colors,
        hole=0.4,  # Creates donut chart
        show_chart=True
    )


def demo_bar_chart():
    """Basic bar chart example"""
    print("\n📊 BAR CHART DEMO")
    categories = ['Q1', 'Q2', 'Q3', 'Q4']
    sales = [100, 150, 130, 180]
    
    render_bar_chart(
        x_values=categories,
        y_values=sales,
        title="Quarterly Sales",
        x_label="Quarter",
        y_label="Sales ($1000s)",
        color='#4ECDC4',
        show_chart=True
    )


def demo_horizontal_bar():
    """Horizontal bar chart"""
    print("\n📊 HORIZONTAL BAR CHART DEMO")
    countries = ['USA', 'China', 'India', 'Germany', 'Japan']
    population = [331, 1439, 1380, 83, 126]
    
    render_bar_chart(
        x_values=countries,
        y_values=population,
        title="Population by Country",
        x_label="Country",
        y_label="Population (Millions)",
        orientation='h',
        color='#45B7D1',
        show_chart=True
    )


def demo_grouped_bar():
    """Grouped bar chart with multiple series"""
    print("\n📊 GROUPED BAR CHART DEMO")
    quarters = ['Q1', 'Q2', 'Q3', 'Q4']
    multiple_series = {
        '2023': [120, 150, 170, 200],
        '2024': [140, 180, 190, 230]
    }
    
    render_bar_chart(
        x_values=quarters,
        y_values=None,
        title="Year-over-Year Comparison",
        x_label="Quarter",
        y_label="Revenue ($1000s)",
        multiple_series=multiple_series,
        show_chart=True
    )


def demo_line_chart():
    """Basic line chart example"""
    print("\n📈 LINE CHART DEMO")
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    temperature = [32, 35, 42, 55, 68, 77]
    
    render_line_chart(
        x_values=months,
        y_values=temperature,
        title="Temperature Trend",
        x_label="Month",
        y_label="Temperature (°F)",
        line_color='#FF6B6B',
        smooth_line=True,
        show_chart=True
    )


def demo_area_chart():
    """Area chart (filled line chart)"""
    print("\n📈 AREA CHART DEMO")
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    visitors = [1200, 1450, 1380, 1650, 1800, 2100, 1900]
    
    render_line_chart(
        x_values=days,
        y_values=visitors,
        title="Daily Website Visitors",
        x_label="Day",
        y_label="Visitors",
        line_color='#4ECDC4',
        fill='tozeroy',  # Fill area under line
        show_chart=True
    )


def demo_multi_line():
    """Multiple line series"""
    print("\n📈 MULTI-LINE CHART DEMO")
    quarters = ['Q1', 'Q2', 'Q3', 'Q4']
    multiple_series = {
        'Product A': [120, 145, 135, 160],
        'Product B': [90, 110, 125, 140],
        'Product C': [150, 160, 155, 180]
    }
    
    render_line_chart(
        x_values=quarters,
        y_values=None,
        title="Product Performance",
        x_label="Quarter",
        y_label="Sales ($1000s)",
        multiple_series=multiple_series,
        line_width=3,
        show_chart=True
    )


def main():
    """Main demo menu"""
    demos = {
        '1': ('Pie Chart', demo_pie_chart),
        '2': ('Donut Chart', demo_donut_chart),
        '3': ('Bar Chart', demo_bar_chart),
        '4': ('Horizontal Bar Chart', demo_horizontal_bar),
        '5': ('Grouped Bar Chart', demo_grouped_bar),
        '6': ('Line Chart', demo_line_chart),
        '7': ('Area Chart', demo_area_chart),
        '8': ('Multi-Line Chart', demo_multi_line),
        '9': ('Run All Demos', None)
    }
    
    print("=" * 60)
    print("CHART PLOTTING DEMO")
    print("=" * 60)
    print("\nSelect a demo to run:")
    for key, (name, _) in demos.items():
        print(f"  {key}. {name}")
    print("  0. Exit")
    print()
    
    choice = input("Enter your choice (0-9): ").strip()
    
    if choice == '0':
        print("Goodbye!")
        return
    elif choice == '9':
        print("\nRunning all demos...")
        for key, (name, func) in demos.items():
            if func:
                func()
        print("\n✅ All demos completed!")
    elif choice in demos and demos[choice][1]:
        demos[choice][1]()
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()

