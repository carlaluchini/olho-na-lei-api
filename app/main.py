from fastapi import FastAPI

app = FastAPI(
    title="Olho na Lei",
    description="API para consulta e simplificação de leis municipais de São Paulo",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Olho na Lei API está funcionando!"}