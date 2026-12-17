"""Demostración independiente. Solo cifras agregadas, sin archivos del usuario."""
import json,os
from decimal import Decimal
from pathlib import Path
from typing import TypedDict,Literal
from fastapi import FastAPI
from fastapi.responses import FileResponse
from langchain.tools import tool
from langgraph.graph import StateGraph,START,END

BASE=Path(__file__).resolve().parent
DATA=json.loads((BASE/'publico.json').read_text(encoding='utf8'))
app=FastAPI(title='CONCORDIA 12 · Demostración pública')
class State(TypedDict,total=False):
    tema:str
    pasos:list
    secop:dict
    furag:list
    brecha:str
    nota:str

@tool
def leer_publico(nombre:str)->dict:
    """Recupera solamente indicadores agregados del corte de demostración."""
    if nombre not in ['furag','secop']:raise ValueError
    return {nombre:DATA[nombre]}

def iniciar(s):
    pasos=['Archivo','Planeación'] if s['tema']=='integral' else []
    if s['tema']!='furag':pasos.append('Contratación')
    if s['tema']!='secop':pasos.append('Desempeño')
    return {'pasos':['Coordinador']+pasos+['Estadística','Verificador']}
def siguiente(actual):
    def decidir(s):
        return s['pasos'][s['pasos'].index(actual)+1]
    return decidir
class Flujo(State,total=False):
    archivo:str
    plan:str

def medir(s):
    if 'furag' in s:
        r=s['furag'][-1]
        return {'brecha':str(round(Decimal(r['entidad'])-Decimal(r['par']),2))}
    return {'brecha':''}
def validar(s):
    if 'secop' in s and sum(s['secop']['estados'].values())!=s['secop']['total']:
        raise ValueError('El total no coincide')
    return {'nota':'La contratación de 2026 es posterior a FURAG 2025. Estos datos no permiten atribuir el puntaje a esos pagos.' if s['tema']=='integral' else 'Comprueba los resultados con el corte y los filtros de la fuente.'}

g=StateGraph(Flujo)
nodes={'Coordinador':iniciar,
       'Archivo':lambda s:{'archivo':'El PINAR y el PGD del caso comparten la vigencia 2023–2026.'},
       'Planeación':lambda s:{'plan':'El PAI registra dos indicadores de producto y uno de gestión para Gestión Documental.'},
       'Contratación':lambda s:leer_publico.invoke({'nombre':'secop'}),
       'Desempeño':lambda s:leer_publico.invoke({'nombre':'furag'}),
       'Estadística':medir,'Verificador':validar}
for k,func in nodes.items():g.add_node(k,func)
g.add_edge(START,'Coordinador')
for k in list(nodes)[:-1]:g.add_conditional_edges(k,siguiente(k))
g.add_edge('Verificador',END)
flujo=g.compile()

@app.get('/health')
def health():return {'estado':'ok','modo':'demo','version':'12.0'}

@app.get('/api/demo')
def demo(tema:Literal['integral','furag','secop']='integral'):
    return {**flujo.invoke({'tema':tema}),'corte':DATA['corte']}

@app.get('/')
def inicio():return FileResponse(BASE/'index.html')

if __name__=='__main__':
    import uvicorn
    uvicorn.run(app,host='0.0.0.0',port=int(os.getenv('PORT','8080')),access_log=False)
