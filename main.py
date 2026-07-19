from fastapi import FastAPI,HTTPException
from schemas import Etudiant,EtudiantCreate
from data import etudiants
app=FastAPI()
@app.get('/')
def root(): return {'message':'Bienvenue'}
@app.get('/etudiants')
def all(): return etudiants
@app.get('/etudiants/{id}')
def one(id:int):
    for e in etudiants:
        if e.id==id:return e
    raise HTTPException(404,'Etudiant introuvable')
@app.post('/etudiants')
def add(x:EtudiantCreate):
    e=Etudiant(id=len(etudiants)+1,**x.model_dump());etudiants.append(e);return e
@app.put('/etudiants/{id}')
def put(id:int,x:EtudiantCreate):
    for i,e in enumerate(etudiants):
        if e.id==id:
            etudiants[i]=Etudiant(id=id,**x.model_dump());return etudiants[i]
    raise HTTPException(404,'Etudiant introuvable')
@app.delete('/etudiants/{id}')
def delete(id:int):
    for e in etudiants:
        if e.id==id:
            etudiants.remove(e);return {'message':'supprimé'}
    raise HTTPException(404,'Etudiant introuvable')
