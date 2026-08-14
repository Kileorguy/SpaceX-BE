from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from crud.payload import get_avg_payload_cost_mass_per_type, get_payload_count_per_manufacturer, \
    get_payload_count_per_operator, get_avg_cost_mass_per_manufacturer, get_total_payload
from database import get_db

router = APIRouter(
    prefix="/payload",
    tags=["Payload"]
)

@router.get(
    "/avg_payload_per_type",
    status_code=status.HTTP_200_OK,
)
def get_avg_payload_per_type(db:Session = Depends(get_db)):
    return get_avg_payload_cost_mass_per_type(db)

@router.get('/payload_count_per_manufacturer')
def payload_count_per_manufacturer(db:Session = Depends(get_db)):
    return get_payload_count_per_manufacturer(db)

@router.get('/payload_count_per_operator')
def payload_count_per_operator(db:Session = Depends(get_db)):
    return get_payload_count_per_operator(db)

@router.get('/avg_payload_cost_mass_per_manufacturer')
def payload_avg_cost_mass_per_manufacturer(db:Session = Depends(get_db)):
    return get_avg_cost_mass_per_manufacturer(db)

@router.get('/count')
def payload_count(db:Session = Depends(get_db)):
    return get_total_payload(db)