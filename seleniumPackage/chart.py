import plotly.graph_objects as go

from seleniumPackage.weatherfetch import weather_df


def create_geo_chart(weather_df):
    fig = go.Figure(data=go.Scattergeo(
        lon = weather_df['Longitude'],
        lat = weather_df['Latitude'],
        text = weather_df['City'] + ': ' + weather_df['Temperature (F)'].astype(str) + ' F, ' + weather_df['Description'],
        mode = 'markers',
        marker = dict(
            size = 8,
            opacity = 0.8,
            reversescale = True,
            autocolorscale = False,
            symbol = 'square',
            line = dict(
                width=1,
                color='rgba(102, 102, 102)'
            ),
            colorscale = 'Blues',
            cmin = weather_df['Temperature (F)'].min(),
            color = weather_df['Temperature (F)'],
            cmax = weather_df['Temperature (F)'].max(),
            colorbar_title="Temperature (F)"
        )))

    fig.update_layout(
        title = 'Weather Conditions of Top 50 US Cities',
        geo = dict(
            scope='usa',
            projection_type='albers usa',
            showland = True,
            landcolor = "rgb(250, 250, 250)",
            subunitcolor = "rgb(217, 217, 217)",
            countrycolor = "rgb(217, 217, 217)",
            countrywidth = 0.5,
            subunitwidth = 0.5
        ),
    )

    fig.show()

# Call the function to create a Geo Chart
create_geo_chart(weather_df)
