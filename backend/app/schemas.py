from pydantic import BaseModel

class SupplierCreate(BaseModel):
    name: str
    region: str
    compliance_status: str
    risk_level: str