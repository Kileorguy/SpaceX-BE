from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from crud.launch import get_launches, get_launch_success_rate, get_launch_success_rate_by_mission_type, \
    get_launch_success_rate_by_orbit, get_launch_success_rate_by_rocket_variant, get_launches_by_year_quarter
from schemas.launch import LaunchResponse


router = APIRouter(
    prefix="/launches",
    tags=["Launches"]
)


@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    # response_model=list[LaunchResponse]
)
def read_launches(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return get_launches(
        db=db,
        skip=skip,
        limit=limit
    )

@router.get(
    "/success_rate",
    status_code=status.HTTP_200_OK
)
def read_success_rate(db: Session = Depends(get_db)):
    return get_launch_success_rate(db=db)

@router.get(
    "/success_rate_by_mission",
    status_code=status.HTTP_200_OK
)
def read_success_rate_by_mission(db: Session = Depends(get_db)):
    return get_launch_success_rate_by_mission_type(db=db)

@router.get(
    "/sucess_rate_by_orbit",
    status_code=status.HTTP_200_OK
)
def read_success_rate_by_orbit(db: Session = Depends(get_db)):
    return get_launch_success_rate_by_orbit(db=db)

@router.get(
    "/success_rate_by_rocket",
    status_code=status.HTTP_200_OK
)
def read_success_rate_by_rocket(db: Session = Depends(get_db)):
    return get_launch_success_rate_by_rocket_variant(db=db)

@router.get(
    "/launch_count_by_date",
    status_code=status.HTTP_200_OK
)
def read_launch_count_by_date(db: Session = Depends(get_db)):
    return get_launches_by_year_quarter(db=db)