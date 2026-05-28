from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.supplier_routes import router as supplier_router

app = FastAPI(title="Supplier Compliance API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(supplier_router)

@app.get("/")
def home():
    return {"message": "Supplier Compliance Monitor API"}