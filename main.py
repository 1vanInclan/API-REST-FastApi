from fastapi import FastAPI
from routers import products, users, jwt_auth_users
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Routers
app.include_router(products.router)
app.include_router(users.router)
app.include_router(jwt_auth_users.router)



app.mount('/static', StaticFiles(directory="static"), name="statico")

@app.get('/')
async def root():
  return 'Hola FastApi'


@app.get('/url')
async def url():
  return { "url":"https://ivancillo.com/python" }

# Inicia el server: uvicorn main:app -reload

# Documentación con Swagger: http://127.0.0.1:8000/docs
# Documentación con Redocly: http://127.0.0.1:8000/redoc


