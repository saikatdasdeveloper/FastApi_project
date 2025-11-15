from fastapi import FastAPI

app = FastAPI()

@app.get('/{path}')
def main(path:str) :
    return {'Path' : path}