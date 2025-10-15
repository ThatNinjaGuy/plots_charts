import plotly.graph_objects as go


def render_line_chart(
    x_values,
    y_values,
    title="Line Chart",
    x_label="X Axis",
    y_label="Y Axis",
    line_color=None,
    line_width=2,
    line_dash='solid',
    marker_size=8,
    show_markers=True,
    fill=None,
    template="plotly",
    width=800,
    height=600,
    show_grid=True,
    show_legend=True,
    save_to_file=None,
    show_chart=True,
    multiple_series=None,
    smooth_line=False
):
    """
    Render a line chart using Plotly.
    
    Parameters:
    -----------
    x_values : list
        List of x-axis values
    y_values : list
        List of y-axis values (or None if using multiple_series)
    title : str, optional
        Title of the line chart (default: "Line Chart")
    x_label : str, optional
        Label for x-axis (default: "X Axis")
    y_label : str, optional
        Label for y-axis (default: "Y Axis")
    line_color : str, optional
        Color of the line (default: None, uses Plotly default)
    line_width : int, optional
        Width of the line (default: 2)
    line_dash : str, optional
        Line style: 'solid', 'dash', 'dot', 'dashdot' (default: 'solid')
    marker_size : int, optional
        Size of markers (default: 8)
    show_markers : bool, optional
        Whether to show markers at data points (default: True)
    fill : str, optional
        Fill area under line: 'tozeroy', 'tonexty', None (default: None)
    template : str, optional
        Plotly template/theme (default: "plotly")
    width : int, optional
        Width of the chart in pixels (default: 800)
    height : int, optional
        Height of the chart in pixels (default: 600)
    show_grid : bool, optional
        Whether to show grid lines (default: True)
    show_legend : bool, optional
        Whether to show legend (default: True)
    save_to_file : str, optional
        Filename to save the chart (default: None)
    show_chart : bool, optional
        Whether to display the chart in browser (default: True)
    multiple_series : dict, optional
        For multiple lines: {series_name: values_list} (default: None)
    smooth_line : bool, optional
        Whether to smooth the line using spline interpolation (default: False)
    
    Returns:
    --------
    fig : plotly.graph_objects.Figure
        The Plotly figure object
    
    Example:
    --------
    >>> months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
    >>> sales = [100, 120, 115, 140, 160]
    >>> fig = render_line_chart(months, sales, title="Monthly Sales Trend")
    """
    
    fig = go.Figure()
    
    # Set line shape for smooth curves
    line_shape = 'spline' if smooth_line else 'linear'
    
    # Handle multiple series
    if multiple_series:
        for series_name, values in multiple_series.items():
            fig.add_trace(go.Scatter(
                x=x_values,
                y=values,
                mode='lines+markers' if show_markers else 'lines',
                name=series_name,
                line=dict(width=line_width, shape=line_shape),
                marker=dict(size=marker_size)
            ))
    else:
        # Single series
        mode = 'lines+markers' if show_markers else 'lines'
        
        fig.add_trace(go.Scatter(
            x=x_values,
            y=y_values,
            mode=mode,
            line=dict(
                color=line_color,
                width=line_width,
                dash=line_dash,
                shape=line_shape
            ),
            marker=dict(size=marker_size),
            fill=fill,
            name='Data'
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
        showlegend=show_legend,
        xaxis=dict(showgrid=show_grid),
        yaxis=dict(showgrid=show_grid),
        hovermode='x unified'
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
    # Example 1: Basic line chart
    print("Example 1: Basic Line Chart")
    months1 = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    temperature = [32, 35, 42, 55, 68, 77, 82, 80, 72, 58, 45, 35]
    
    fig1 = render_line_chart(
        x_values=months1,
        y_values=temperature,
        title="Average Monthly Temperature",
        x_label="Month",
        y_label="Temperature (°F)",
        line_color='#FF6B6B',
        line_width=3,
        marker_size=10,
        show_chart=True
    )
    
    # Example 2: Area chart (filled line chart)
    print("\nExample 2: Area Chart")
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    visitors = [1200, 1450, 1380, 1650, 1800, 2100, 1900]
    
    fig2 = render_line_chart(
        x_values=days,
        y_values=visitors,
        title="Daily Website Visitors",
        x_label="Day",
        y_label="Number of Visitors",
        line_color='#4ECDC4',
        fill='tozeroy',
        marker_size=10,
        show_chart=True
    )
    
    # Example 3: Multiple line series
    print("\nExample 3: Multiple Line Chart")
    quarters = ['Q1', 'Q2', 'Q3', 'Q4']
    multiple_series = {
        'Product A': [120, 145, 135, 160],
        'Product B': [90, 110, 125, 140],
        'Product C': [150, 160, 155, 180],
        'Product D': [80, 95, 105, 115]
    }
    
    fig3 = render_line_chart(
        x_values=quarters,
        y_values=None,
        title="Quarterly Product Performance",
        x_label="Quarter",
        y_label="Sales ($1000s)",
        multiple_series=multiple_series,
        line_width=3,
        marker_size=10,
        template="plotly_white",
        show_chart=True
    )
    
    # Example 4: Smooth line with dashed style and dark theme
    print("\nExample 4: Smooth Dashed Line Chart")
    years = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
    revenue = [100, 125, 140, 130, 155, 180, 195, 210, 230, 250]
    
    fig4 = render_line_chart(
        x_values=years,
        y_values=revenue,
        title="Annual Revenue Growth",
        x_label="Year",
        y_label="Revenue ($M)",
        line_color='#45B7D1',
        line_width=3,
        line_dash='dash',
        smooth_line=True,
        marker_size=12,
        template="plotly_dark",
        save_to_file="line_chart_output.html",
        show_chart=False
    )

