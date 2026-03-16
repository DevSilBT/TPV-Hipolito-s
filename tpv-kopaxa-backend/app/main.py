from fastapi import FastAPI

app = FastAPI(title="TPV KOPAXA API")

@app.get("/")
def read_root():
    return {"message": "TPV KOPAXA Backend funcionando"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}