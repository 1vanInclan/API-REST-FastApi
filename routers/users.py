from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(
  prefix='/user',
  tags=['Users'],
  responses={404: {'Message':"No encontrado"}}
)

# Inicia el server: uvicorn main:app -reload

# Entidad Users (Modelo)

class User(BaseModel):
  id: int
  name: str
  surname: str
  url: str
  age: int


users_list = [User( id=1, name='Ivan', surname='IA', url='https://ivan.com', age=35),
              User( id=2, name='Juan', surname='PA', url='https://juan.com', age=35),
              User( id=3, name='Mourse', surname='JH', url='https://mourse.com', age=35)]


# @router.get('/usersjson')
# async def usersjson():
#   return [
#     { 
#       'name': 'Brais',
#       'surname': 'Stone',
#       'url': 'https://manioso.com',
#       'age': 35
#     },
#     { 
#       'name': 'Juan',
#       'surname': 'Piedra',
#       'url': 'https://juan.com',
#       'age': 35
#     },
#     { 
#       'name': 'Ivan',
#       'surname': 'IA',
#       'url': 'https://ivan.com',
#       'age': 35
#     },
#   ]

@router.get('/')
async def users():
  return users_list

#PATH
@router.get('/{id}')
async def user(id: int):
  return search_user(id)
  

#QUERY
@router.get('/')
async def user(id: int):
  return search_user(id)

@router.post('/', response_model=User, status_code=201)
async def user(user: User):
  if type(search_user(user.id)) == User:
    raise HTTPException(status_code=404, detail='El usuario ya existe')
  
  users_list.append(user)
  return user
  
@router.put('/')
async def user(user: User):

  found = False

  for index, saved_user in enumerate(users_list):
    if saved_user.id == user.id:
      users_list[index] = user
      found = True
  
  if not found:
    return {'error': 'No se ha actualizado el usuario el usuario'}

  return user


@router.delete('/{id}')
async def user(id: int):
  
  found = False

  for index, saved_user in enumerate(users_list):
    if saved_user.id == id:
      del users_list[index]
      found = True

  if not found:
    return {'error': 'No se ha eliminado el usuario'}
  
def search_user(id: int):
    users = filter(lambda user: user.id == id, users_list)
    try:
      return list(users)[0]
    except:
      return {'error': 'No se ha encontrado el usuario'}
    
