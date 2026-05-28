from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.database import SessionLocal, engine, Base
from app.models import Supplier
from app.schemas import SupplierCreate

Base.metadata.create_all(bind=engine)

router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"]
)

@router.post("/")
def add_supplier(data: SupplierCreate):

    db: Session = SessionLocal()

    supplier = Supplier(
        name=data.name,
        region=data.region,
        compliance_status=data.compliance_status,
        risk_level=data.risk_level
    )

    db.add(supplier)
    db.commit()

    return {"message": "Supplier Added Successfully"}

@router.get("/")
def get_suppliers():

    db: Session = SessionLocal()

    suppliers = db.query(Supplier).all()

    return suppliers