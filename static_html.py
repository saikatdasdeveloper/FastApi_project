from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

template = Jinja2Templates(directory='templates')

@app.get('/hello', response_class=HTMLResponse)
def main_html(request : Request):
    return template.TemplateResponse('index.html', {'request' : request})