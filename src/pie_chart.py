import plotly.graph_objects as go


def render_pie_chart(
    labels,
    values,
    title="Pie Chart",
    colors=None,
    hole=0,
    show_legend=True,
    textinfo="label+percent",
    pull=None,
    template="plotly",
    width=800,
    height=600,
    save_to_file=None,
    show_chart=True
):
    """
    Render a pie chart using Plotly.
    
    Parameters:
    -----------
    labels : list
        List of labels for each pie slice
    values : list
        List of values corresponding to each label
    title : str, optional
        Title of the pie chart (default: "Pie Chart")
    colors : list, optional
        List of colors for each slice (default: None, uses Plotly default colors)
    hole : float, optional
        Size of the hole in the center (0-1). Use 0 for pie chart, >0 for donut chart (default: 0)
    show_legend : bool, optional
        Whether to show the legend (default: True)
    textinfo : str, optional
        Information to display on slices. Options: "label", "percent", "value", 
        "label+percent", "label+value", etc. (default: "label+percent")
    pull : list, optional
        List of floats (0-1) to pull out slices from the center (default: None)
    template : str, optional
        Plotly template/theme. Options: "plotly", "plotly_white", "plotly_dark", 
        "ggplot2", "seaborn", "simple_white", etc. (default: "plotly")
    width : int, optional
        Width of the chart in pixels (default: 800)
    height : int, optional
        Height of the chart in pixels (default: 600)
    save_to_file : str, optional
        Filename to save the chart (supports .html, .png, .jpg, .pdf, .svg) (default: None)
    show_chart : bool, optional
        Whether to display the chart in browser (default: True)
    
    Returns:
    --------
    fig : plotly.graph_objects.Figure
        The Plotly figure object
    
    Example:
    --------
    >>> labels = ['Apple', 'Banana', 'Orange', 'Grape']
    >>> values = [30, 25, 20, 25]
    >>> fig = render_pie_chart(labels, values, title="Fruit Distribution")
    """
    
    # Create the pie chart
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=hole,
        pull=pull,
        marker=dict(colors=colors) if colors else None,
        textinfo=textinfo
    )])
    
    # Update layout
    fig.update_layout(
        title=dict(
            text=title,
            x=0.5,
            xanchor='center',
            font=dict(size=20)
        ),
        showlegend=show_legend,
        template=template,
        width=width,
        height=height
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
    # Example 1: Basic pie chart
    print("Example 1: Basic Pie Chart")
    labels1 = ['Apple', 'Banana', 'Orange', 'Grape', 'Mango']
    values1 = [30, 25, 20, 15, 10]
    
    fig1 = render_pie_chart(
        labels=labels1,
        values=values1,
        title="Fruit Distribution",
        show_chart=True
    )
    
    # Example 2: Donut chart with custom colors
    print("\nExample 2: Donut Chart with Custom Colors")
    labels2 = ['Product A', 'Product B', 'Product C', 'Product D']
    values2 = [40, 30, 20, 10]
    colors2 = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    
    fig2 = render_pie_chart(
        labels=labels2,
        values=values2,
        title="Product Sales Distribution",
        colors=colors2,
        hole=0.4,  # Creates a donut chart
        show_chart=True
    )
    
    # Example 3: Pie chart with pulled slice and dark theme
    print("\nExample 3: Pie Chart with Pulled Slice")
    labels3 = ['Desktop', 'Mobile', 'Tablet', 'Other']
    values3 = [55, 30, 10, 5]
    pull3 = [0.1, 0, 0, 0]  # Pull out the first slice
    
    fig3 = render_pie_chart(
        labels=labels3,
        values=values3,
        title="Device Usage Statistics",
        pull=pull3,
        template="plotly_dark",
        textinfo="label+value+percent",
        show_chart=True
    )
    
    # Example 4: Save chart to file
    print("\nExample 4: Save Chart to HTML File")
    labels4 = ['Category 1', 'Category 2', 'Category 3']
    values4 = [45, 35, 20]
    
    fig4 = render_pie_chart(
        labels=labels4,
        values=values4,
        title="Category Distribution",
        save_to_file="pie_chart_output.html",
        show_chart=False  # Don't show in browser, just save
    )

