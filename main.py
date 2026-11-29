from fastapi.responses import FileResponse
from fastapi import FastAPI, Form, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Connect CSS folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Connect HTML templates
templates = Jinja2Templates(directory=".")

# Display Registration Form
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )


# Receive Form Data
@app.post("/submit")
def submit_form(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    age: int = Form(...),
    course: str = Form(...)
):
    return templates.TemplateResponse(
        request=request,
        name="success.html",
        context={
            "request": request,
            "name": name,
            "email": email,
            "age": age,
            "course": course
        }
    )


