import os
import json
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")
script_dir = os.path.dirname(__file__)
static_path = os.path.join(script_dir, "static")

app.mount("/static", StaticFiles(directory=static_path), name="static")
@app.get("/", response_class=HTMLResponse)
async def ana_sayfa(request: Request):
    # JSON dosyasını aç ve oku
    with open("data.json", "r", encoding="utf-8") as f:
        veri = json.load(f)
    
    # Okunan veriyi context içine koy
    context = {"request": request, **veri} 
    
    return templates.TemplateResponse("index.html", context)