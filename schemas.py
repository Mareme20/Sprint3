from pydantic import BaseModel, EmailStr
class Etudiant(BaseModel):
    id:int; nom:str; prenom:str; age:int; email:EmailStr
class EtudiantCreate(BaseModel):
    nom:str; prenom:str; age:int; email:EmailStr
