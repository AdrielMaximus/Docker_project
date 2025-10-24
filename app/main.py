from fastapi import FastAPI

app = FastAPI()

@app.get("/to_do")
def to_do_list():
    return {"message": "Your todo list for Today"}
@app.post("/to_do")
def to_do_create():
    return {"message": "New task to do added"}
@app.delete("/to_do")
def to_do_delete():
    return {"message": "Task Erased"}