from fastapi import FastAPI
import uvicorn

app = FastAPI(
   title="FastAPI",
   description="Este é o exemplo 1 da aula 3",
   version="0.1.0",
   contact={
       "name": "Asimov",
       "email": "asmov@exemplo.com",
   }
)

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/hello/{name}")
def read_hello_name(name: str):
    return {"menssage": f"Hello {name}"}

if __name__ == "__main__":
    uvicorn.run("exemplo1:app", host="0.0.0.0", port=8000, reload=True)