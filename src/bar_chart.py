import plotly.graph_objects as go


def render_bar_chart(
    x_values,
    y_values,
    title="Bar Chart",
    x_label="X Axis",
    y_label="Y Axis",
    orientation="v",
    color=None,
    colors=None,
    text=None,
    show_text=True,
    template="plotly",
    width=800,
    height=600,
    bargap=0.2,
    bargroupgap=0.1,
    show_grid=True,
    save_to_file=None,
    show_chart=True,
    multiple_series=None
):
    """
    Render a bar chart using Plotly.
    
    Parameters:
    -----------
    x_values : list
        List of x-axis values (categories for vertical bar, values for horizontal bar)
    y_values : list or dict
        List of y-axis values, or dict for multiple series {series_name: values_list}
    title : str, optional
        Title of the bar chart (default: "Bar Chart")
    x_label : str, optional
        Label for x-axis (default: "X Axis")
    y_label : str, optional
        Label for y-axis (default: "Y Axis")
    orientation : str, optional
        'v' for vertical bars, 'h' for horizontal bars (default: 'v')
    color : str, optional
        Single color for all bars (default: None, uses Plotly default)
    colors : list, optional
        List of colors for each bar (default: None)
    text : list, optional
        Custom text to display on bars (default: None, shows values)
    show_text : bool, optional
        Whether to show text on bars (default: True)
    template : str, optional
        Plotly template/theme (default: "plotly")
    width : int, optional
        Width of the chart in pixels (default: 800)
    height : int, optional
        Height of the chart in pixels (default: 600)
    bargap : float, optional
        Gap between bars of adjacent location coordinates (default: 0.2)
    bargroupgap : float, optional
        Gap between bars of the same location coordinates (default: 0.1)
    show_grid : bool, optional
        Whether to show grid lines (default: True)
    save_to_file : str, optional
        Filename to save the chart (default: None)
    show_chart : bool, optional
        Whether to display the chart in browser (default: True)
    multiple_series : dict, optional
        For grouped/stacked bars: {series_name: values_list} (default: None)
    
    Returns:
    --------
    fig : plotly.graph_objects.Figure
        The Plotly figure object
    
    Example:
    --------
    >>> categories = ['Q1', 'Q2', 'Q3', 'Q4']
    >>> sales = [100, 150, 130, 180]
    >>> fig = render_bar_chart(categories, sales, title="Quarterly Sales")
    """
    
    fig = go.Figure()
    
    # Handle multiple series
    if multiple_series:
        for series_name, values in multiple_series.items():
            fig.add_trace(go.Bar(
                x=x_values if orientation == 'v' else values,
                y=values if orientation == 'v' else x_values,
                name=series_name,
                orientation=orientation,
                text=values if show_text else None,
                textposition='auto'
            ))
    else:
        # Single series
        fig.add_trace(go.Bar(
            x=x_values if orientation == 'v' else y_values,
            y=y_values if orientation == 'v' else x_values,
            orientation=orientation,
            marker=dict(
                color=colors if colors else color,
            ),
            text=text if text else (y_values if show_text else None),
            textposition='auto'
        ))
    
    # Update layout
    fig.update_layout(
        title=dict(
            text=title,
            x=0.5,
            xanchor='center',
            font=dict(size=20)
        ),
        xaxis_title=x_label,
        yaxis_title=y_label,
        template=template,
        width=width,
        height=height,
        bargap=bargap,
        bargroupgap=bargroupgap,
        xaxis=dict(showgrid=show_grid),
        yaxis=dict(showgrid=show_grid)
    )
    
    # Save to file if specified
    if save_to_file:
        if save_to_file.endswith('.html'):
            fig.write_html(save_to_file)
            print(f"Chart saved to {save_to_file}")
        elif save_to_file.endswith(('.png', '.jpg', '.jpeg', '.pdf', '.svg')):
            fig.write_image(save_to_file)
            print(f"Chart saved to {save_to_file}")
        else:
            print(f"Warning: Unsupported file format. Saving as HTML.")
            fig.write_html(save_to_file + '.html')
    
    # Show the chart
    if show_chart:
        fig.show()
    
    return fig


# Example usage
if __name__ == "__main__":
    # Example 1: Basic vertical bar chart
    print("Example 1: Basic Vertical Bar Chart")
    categories1 = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
    sales1 = [150, 230, 180, 270, 200]
    
    fig1 = render_bar_chart(
        x_values=categories1,
        y_values=sales1,
        title="Product Sales Comparison",
        x_label="Products",
        y_label="Sales ($)",
        color='#4ECDC4',
        show_chart=True
    )
    
    # Example 2: Horizontal bar chart with custom colors
    print("\nExample 2: Horizontal Bar Chart with Custom Colors")
    countries = ['USA', 'China', 'India', 'Germany', 'Japan']
    population = [331, 1439, 1380, 83, 126]
    custom_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
    
    fig2 = render_bar_chart(
        x_values=countries,
        y_values=population,
        title="Population by Country (Millions)",
        x_label="Country",
        y_label="Population (Millions)",
        orientation='h',
        colors=custom_colors,
        show_chart=True
    )
    
    # Example 3: Grouped bar chart (multiple series)
    print("\nExample 3: Grouped Bar Chart")
    quarters = ['Q1', 'Q2', 'Q3', 'Q4']
    multiple_series = {
        '2023': [120, 150, 170, 200],
        '2024': [140, 180, 190, 230],
        '2025': [160, 200, 220, 260]
    }
    
    fig3 = render_bar_chart(
        x_values=quarters,
        y_values=None,
        title="Quarterly Revenue Comparison (2023-2025)",
        x_label="Quarter",
        y_label="Revenue ($1000s)",
        multiple_series=multiple_series,
        template="plotly_white",
        show_chart=True
    )
    
    # Example 4: Bar chart with dark theme and saved to file
    print("\nExample 4: Dark Theme Bar Chart")
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    revenue = [45, 52, 48, 65, 70, 68]
    
    fig4 = render_bar_chart(
        x_values=months,
        y_values=revenue,
        title="Monthly Revenue Trend",
        x_label="Month",
        y_label="Revenue ($1000s)",
        color='#FF6B6B',
        template="plotly_dark",
        save_to_file="bar_chart_output.html",
        show_chart=False
    )

