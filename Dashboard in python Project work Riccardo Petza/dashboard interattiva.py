import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

df = pd.read_csv("data/dati_simulati_agricoltura.csv", parse_dates=["Data"])

app = dash.Dash(__name__)
app.title = "Dashboard Agricoltura"

app.layout = html.Div([
    html.H1("Dashboard Prestazioni Azienda Agricola", style={'textAlign': 'center'}),

    dcc.DatePickerRange(
        id='date-range',
        start_date=df["Data"].min(),
        end_date=df["Data"].max(),
        display_format='YYYY-MM-DD',
        style={'textAlign': 'center'}
    ),

    html.Div(id='kpi-container', style={'display': 'flex', 'justifyContent': 'space-around', 'marginTop': 20}),

    dcc.Graph(id='grafico-climatico'),
    dcc.Graph(id='grafico-produzione')
])

@app.callback(
    [Output('grafico-climatico', 'figure'),
     Output('grafico-produzione', 'figure'),
     Output('kpi-container', 'children')],
    [Input('date-range', 'start_date'),
     Input('date-range', 'end_date')]
)
def aggiorna_dashboard(start_date, end_date):
    filtro = (df["Data"] >= start_date) & (df["Data"] <= end_date)
    dati_filtrati = df[filtro]

    kpi_temp = f"Temperatura Media: {dati_filtrati['Temperatura (°C)'].mean():.1f}°C"
    kpi_prec = f"Pioggia Totale: {dati_filtrati['Precipitazioni (mm)'].sum():.1f} mm"
    kpi_mais = f"Raccolto Mais Totale: {dati_filtrati['Raccolto Mais (kg)'].iloc[-1]:.0f} kg"
    kpi_grano = f"Raccolto Grano Totale: {dati_filtrati['Raccolto Grano (kg)'].iloc[-1]:.0f} kg"

    fig_clima = px.line(
        dati_filtrati, x="Data",
        y=["Temperatura (°C)", "Umidità (%)", "Precipitazioni (mm)"],
        labels={"value": "Valore", "variable": "Parametro"},
        title="Andamento delle Condizioni Ambientali"
    )

    fig_prod = px.line(
        dati_filtrati, x="Data",
        y=["Raccolto Mais (kg)", "Raccolto Grano (kg)"],
        labels={"value": "Raccolto (kg)", "variable": "Coltura"},
        title="Produzione Cumulativa"
    )

    kpi_layout = [
        html.Div(html.H4(kpi_temp)),
        html.Div(html.H4(kpi_prec)),
        html.Div(html.H4(kpi_mais)),
        html.Div(html.H4(kpi_grano))
    ]

    return fig_clima, fig_prod, kpi_layout

if __name__ == "__main__":
    app.run_server(debug=True)
