from pydantic import BaseModel,EmailStr
from typing import Optional

class ClienteCreate(BaseModel):
    documento_numero: str
    email: EmailStr
    telefono: Optional[str] = None
    estado_lead: Optional[str]= None


class ClienteUpdate(BaseModel):
    documento_numero: Optional[str]
    email: Optional[EmailStr]
    telefono: Optional[str]
    estado_lead: Optional[str]