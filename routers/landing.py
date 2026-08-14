from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from crud.landing import get_landing_success_rate, get_success_rate_per_spacecraft, get_fail_rate_per_location, \
    get_success_rate_per_landing_type, get_landing_type_percentage
from schemas.launch import LaunchResponse


router = APIRouter(
    prefix="/landing",
    tags=["Landings"]
)

@router.get(
    "/success_rate",
    status_code=status.HTTP_200_OK,
)
def read_landing_success_rate(db: Session = Depends(get_db)):
    return get_landing_success_rate(db)

@router.get(
    "/success_rate_by_spacecraft",
    status_code=status.HTTP_200_OK
)
def read_landing_success_rate(db: Session = Depends(get_db)):
    return get_success_rate_per_spacecraft(db)

@router.get(
    "/success_count_per_location",
    status_code=status.HTTP_200_OK
)
def read_landing_success_count_per_location(db: Session = Depends(get_db)):
    return get_fail_rate_per_location(db)

@router.get(
    "/success_count_by_landing_type",
    status_code=status.HTTP_200_OK
)
def read_landing_success_count_by_landing_type(db: Session = Depends(get_db)):
    return get_success_rate_per_landing_type(db)

@router.get(
    "/landing_type_percentage",
    status_code=status.HTTP_200_OK
)
def read_landing_type_percentage(db: Session = Depends(get_db)):
    return get_landing_type_percentage(db)