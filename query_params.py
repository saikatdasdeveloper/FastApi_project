from fastapi import FastAPI, Query

app = FastAPI()

@app.get('/details')
def main(*,name:str = Query(...,min_length=2, max_length=15), age : int = Query(...,ge=1,lt=150)):
    return {'Name' : name,'Age': age,'status': 'Fetched'}
