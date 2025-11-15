from fastapi import FastAPI, Request, HTTPException

users = [
    {'id' : 1 , 'Name' : "Saikat"},
    {'id' : 2 , 'Name' : "Mark"},
    {'id' : 3 , 'Name' : "Andrew"},
    {'id' : 4 , 'Name' : "John"},
]
app = FastAPI()
@app.post('/add')
async def add_user(request: Request):
    try:
        data = await request.json()
        count = len(users)
        append_data = {'id' : count+1, 'Name': data['name']}
        users.append(append_data)
        print(users)
        return {'Message' : 'User Added'}
    except Exception as e :
        print(e)
        return {'Error' : e}

@app.delete('/delete_user')
async def del_users(request: Request):
    try:
        data = await request.json()
        index = 0
        for user in users:
            if user['Name'] == data['name']:
                users.pop(index)
                print(users)
                return {'Message' : f'{data['name']} has been removed'}
            index += 1

    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail=f'Error: {e}')

@app.get('/users')
def get_all_users(request: Request):
    names = []
    for user in users:
        names.append(user['Name'])

    print(names)
    return names

