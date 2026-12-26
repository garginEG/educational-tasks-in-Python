from fastapi import FastAPI 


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
    for user_id in users['id']:  
        for user in users:
            if user_id == user['id']:
                return {user}
            
    return {"detail": "User not found"} 

    