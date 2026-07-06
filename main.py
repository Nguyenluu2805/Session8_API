from fastapi import FastAPI, HTTPException
from typing import Optional
from pydantic import BaseModel,Field
from enum import Enum

class Status(str,Enum):
   ACTIVE = "ACTIVE"
   INACTIVE = "INACTIVE"
   SUSPENDED = "SUSPENDED"

class Carrier(BaseModel):
   code: str
   name:str
   max_weight_capacity: int
   status: str
class CreateCarrier(BaseModel):
    code: str = Field(...)
    name: str = Field(...,min_length=3)
    max_weight_capacity : int = Field(...,gt=0)
    status: Status

   
   
app = FastAPI()
carriers = [
{"id": 1, "code": "GHN", "name": "Giao Hang Nhanh", "max_weight_capacity": 5000, "status": "ACTIVE"},
{"id": 2, "code": "GHTK", "name": "Giao Hang Tiet Kiem", "max_weight_capacity": 3000, "status": "ACTIVE"},
{"id": 3, "code": "VTP", "name": "Viettel Post", "max_weight_capacity": 10000, "status": "SUSPENDED"}
]

shipments = [
{
"id": 1,
"carrier_id": 1,
"order_reference": "ORD-2026-001",
"total_weight": 4200,
"dispatch_date": "2026-07-01",
"shift": "MORNING"
}
]
@app.get("/carriers", response_model=list[Carrier])
def get_carriers(keyword : str | None = None, status : Optional[str] = None, min_weight: Optional[float] = None ):
    new_carriers = carriers.copy()
    if keyword:
     new_carriers = list(filter(lambda c: keyword.lower() in c["name"].lower() or  keyword.lower() in c["code"].lower(),carriers))
    if status:
        new_carriers = list(filter(lambda c: status.lower() == c["status"].lower(),new_carriers))
    if min_weight:
        new_carriers = list(filter(lambda c: min_weight <= c["max_weight_capacity"],new_carriers))
 
    return new_carriers
   
@app.get("/carriers/{carrier_id}")
def get_carrier(carrier_id : int):
    for carrier in carriers:
      if carrier_id == carrier["id"]:
         return carrier
    else:
      raise HTTPException(status_code=404, detail="Carrier not found")
@app.post("/carriers")
def create_carrier(carrier: Carrier):
    carrier_id = 1 
    for carr in carriers:
      if carrier_id <= carr["id"]:
         carrier_id = carr["id"]
    
    if carrier:
      new_carrier ={
         "id": carrier_id + 1,
         "code": carrier.code,
         "name": carrier.name,
         "max_weight_capacity": carrier.max_weight_capacity,
         "status": carrier.status
      }
      carriers.append(new_carrier)
      return new_carrier
      
   
   
   
       
       
           
           
