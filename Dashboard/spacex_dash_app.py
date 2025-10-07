# Import required libraries
import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# Read the SpaceX data into pandas dataframe
spacex_df = pd.read_csv("spacex_launch_geo.csv")
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()

# Create a dash application
app = dash.Dash(__name__)

# Create an app layout
app.layout = html.Div(children=[
    html.H1('SpaceX Launch Records Dashboard',
            style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40}),
    
    # TASK 1: Add a dropdown list to enable Launch Site selection
    # The default select value is for ALL sites
    html.Div([
        html.Label("Select Launch Site:", style={'font-size': 20}),
        dcc.Dropdown(
            id='site-dropdown',
            options=[
                {'label': 'All Sites', 'value': 'ALL'},
                {'label': 'CCAFS LC-40', 'value': 'CCAFS LC-40'},
                {'label': 'VAFB SLC-4E', 'value': 'VAFB SLC-4E'},
                {'label': 'KSC LC-39A', 'value': 'KSC LC-39A'},
                {'label': 'CCAFS SLC-40', 'value': 'CCAFS SLC-40'}
            ],
            value='ALL',
            placeholder="Select a Launch Site here",
            searchable=True
        ),
    ], style={'padding': '20px'}),
    
    html.Br(),
    
    # TASK 2: Add a pie chart to show the total successful launches count for all sites
    # If a specific launch site was selected, show the Success vs. Failed counts for the site
    html.Div(dcc.Graph(id='success-pie-chart')),
    
    html.Br(),
    
    html.P("Payload range (Kg):"),
    
    # TASK 3: Add a slider to select payload range
    dcc.RangeSlider(
        id='payload-slider',
        min=0,
        max=10000,
        step=1000,
        marks={i: str(i) for i in range(0, 10001, 1000)},
        value=[min_payload, max_payload]
    ),
    
    # TASK 4: Add a scatter chart to show the correlation between payload and launch success
    html.Div(dcc.Graph(id='success-payload-scatter-chart')),
])

# TASK 2: Add a callback function for `site-dropdown` as input, `success-pie-chart` as output
@app.callback(
    Output(component_id='success-pie-chart', component_property='figure'),
    Input(component_id='site-dropdown', component_property='value')
)
def get_pie_chart(entered_site):
    if entered_site == 'ALL':
        # Use all rows to render a pie chart showing total success launches
        fig = px.pie(
            spacex_df,
            values='class',
            names='Launch Site',
            title='Total Success Launches By Site'
        )
        return fig
    else:
        # Filter dataframe for the selected site
        filtered_df = spacex_df[spacex_df['Launch Site'] == entered_site]
        
        # Create a pie chart showing success (class=1) vs failed (class=0) counts
        success_counts = filtered_df['class'].value_counts().reset_index()
        success_counts.columns = ['class', 'count']
        success_counts['outcome'] = success_counts['class'].map({0: 'Failed', 1: 'Success'})
        
        fig = px.pie(
            success_counts,
            values='count',
            names='outcome',
            title=f'Total Success vs Failed Launches for {entered_site}'
        )
        return fig

# TASK 4: Add a callback function for `site-dropdown` and `payload-slider` as inputs, 
# `success-payload-scatter-chart` as output
@app.callback(
    Output(component_id='success-payload-scatter-chart', component_property='figure'),
    [Input(component_id='site-dropdown', component_property='value'),
     Input(component_id='payload-slider', component_property='value')]
)
def get_scatter_chart(entered_site, payload_range):
    try:
        low, high = payload_range
        
        # Filter dataframe by payload range
        filtered_df = spacex_df[
            (spacex_df['Payload Mass (kg)'] >= low) & 
            (spacex_df['Payload Mass (kg)'] <= high)
        ]
        
        if entered_site == 'ALL':
            # Render scatter plot for all sites
            fig = px.scatter(
                filtered_df,
                x='Payload Mass (kg)',
                y='class',
                color='Booster Version',
                title='Correlation between Payload and Success for All Sites',
                labels={'class': 'Launch Outcome'},
                hover_data=['Launch Site']
            )
            return fig
        else:
            # Filter by selected site
            site_filtered_df = filtered_df[filtered_df['Launch Site'] == entered_site]
            
            # Check if filtered dataframe is empty
            if site_filtered_df.empty:
                fig = px.scatter(title=f'No data available for {entered_site} in selected payload range')
                return fig
            
            fig = px.scatter(
                site_filtered_df,
                x='Payload Mass (kg)',
                y='class',
                color='Booster Version',
                title=f'Correlation between Payload and Success for {entered_site}',
                labels={'class': 'Launch Outcome'}
            )
            return fig
    except Exception as e:
        # Return an empty figure with error message if something goes wrong
        print(f"Error in scatter chart callback: {str(e)}")
        fig = px.scatter(title=f'Error loading chart: {str(e)}')
        return fig

# Run the app
if __name__ == '__main__':
    app.run(debug=True, port=8050)