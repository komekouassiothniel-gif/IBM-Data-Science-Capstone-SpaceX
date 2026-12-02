"""IBM historical launch dashboard. Run from the repository root."""
from pathlib import Path
import pandas as pd
from dash import Dash,dcc,html,Input,Output
import plotly.express as px
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'data/raw/spacex_launch_dash.csv')
app=Dash(__name__)
app.layout=html.Main([
 html.H1('SpaceX Launch Records Dashboard'),
 html.P('Historical IBM sample • Explore landing outcomes by launch site and payload'),
 html.Label('Launch site',htmlFor='site-dropdown'),
 dcc.Dropdown(id='site-dropdown',options=[{'label':'All Sites','value':'ALL'}]+[{'label':s,'value':s} for s in sorted(df['Launch Site'].unique())],value='ALL',clearable=False),
 dcc.Graph(id='success-pie-chart'),
 html.Label('Payload mass range (kg)'),
 dcc.RangeSlider(id='payload-slider',min=0,max=10000,step=1000,value=[0,10000],marks={i:str(i) for i in range(0,10001,1000)},tooltip={'placement':'bottom','always_visible':True}),
 dcc.Graph(id='success-payload-scatter-chart'),
],style={'maxWidth':'1200px','margin':'30px auto','fontFamily':'Arial','padding':'0 20px'})
@app.callback(Output('success-pie-chart','figure'),Input('site-dropdown','value'))
def get_pie_chart(site):
 if site=='ALL':
  s=df.groupby('Launch Site',as_index=False)['class'].sum()
  return px.pie(s,names='Launch Site',values='class',title='Successful landings by launch site')
 s=df[df['Launch Site']==site]['class'].value_counts().reindex([0,1],fill_value=0).rename_axis('Outcome').reset_index(name='Count')
 s['Outcome']=s.Outcome.map({0:'Failure',1:'Success'})
 return px.pie(s,names='Outcome',values='Count',title=f'Landing outcomes — {site}')
@app.callback(Output('success-payload-scatter-chart','figure'),Input('site-dropdown','value'),Input('payload-slider','value'))
def get_scatter_chart(site,payload):
 s=df[df['Payload Mass (kg)'].between(*payload)]
 if site!='ALL':s=s[s['Launch Site']==site]
 return px.scatter(s,x='Payload Mass (kg)',y='class',color='Booster Version Category',hover_data=['Launch Site'],title='Payload mass vs landing outcome',labels={'class':'Landing outcome (0=failure, 1=success)'})
if __name__=='__main__':app.run(host='127.0.0.1',port=8050,debug=False)
