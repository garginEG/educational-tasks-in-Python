from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


users = [
    {"id": 1, "name": "Egor", "age": 19},
    {"id": 2, "name": "Alex", "age": 24},
    {"id": 3, "name": "Maria", "age": 21},
    {"id": 4, "name": "Ivan", "age": 32},
    {"id": 5, "name": "Sofia", "age": 27}
]


app = FastAPI()

@app.get("/health")
def get_health():
    return {"status": "ok"}

@app.get("/users")
def get_users():
    return {"users": users}

@app.get("/users/{user_id}")
def get_user_id(user_id: int):
    for user in users:  
        if  user_id == user['id']:
            return user 
    raise HTTPException(
        status_code=404,
        detail='User not found'
    ) 

class UserCreate(BaseModel):
    name: str
    age: int

@app.post('/users')
def create_use(usercreate: UserCreate):
    new_user = usercreate.model_dump()
    ids = [user_all_id['id'] for user_all_id in users]
    new_max_id = max(ids)+ 1
    new_user['id'] = new_max_id
    users.append(new_user)
    return new_user