
from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc

app = Dash(__name__, external_stylesheets=[dbc.themes.SOLAR])

app.layout = dbc.Container([
    html.H2("Text Input Example"),

    dcc.Input(
        id='my_input',
        value='Type Text here now',
        type='text'
    ),

    dcc.Markdown(id='my_output', children='')
])

@app.callback(
    Output('my_output', 'children'),
    Input('my_input', 'value')
)
def update_text(el_texto):
    return el_texto

if __name__ == '__main__':
    app.run(debug=True)
    server = app.server

