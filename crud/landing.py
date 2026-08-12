from sqlalchemy.orm import Session
from sqlalchemy import func, case, text

from models.models import *

def get_landing_success_rate(db: Session):
    result = (
        db.query(
            (
                    func.sum(
                        case(
                            (LandingFact.success_flag.is_(True), 1),
                            else_=0
                        )
                    )
                    * 100.0
                    / func.count(LandingFact.success_flag)
            ).label("success_rate")

        )
        .first()
    )

    return result.success_rate if result else 0

def get_success_rate_per_spacecraft(db: Session):
    success_rate = (
            func.sum(
                case(
                    (LandingFact.success_flag.is_(True), 1),
                    else_=0
                )
            ) * 100.0
            / func.count(LandingFact.landing_fact_key)
    ).label("success_rate")
    result = (
        db.query(
            SpacecraftDimension.spacecraft_type.label("spacecraft_type"),
            success_rate
        )
        .join(
            SpacecraftDimension,
            LandingFact.spacecraft_key == SpacecraftDimension.spacecraft_key
        )
        .group_by(SpacecraftDimension.spacecraft_type)
        .order_by(success_rate.desc())
        .all()
    )

    return [
        {
            "spacecraft_type": row.spacecraft_type,
            "success_rate": float(row.success_rate or 0)
        }
        for row in result
    ]

def get_fail_rate_per_location(db: Session):
    fail_count = (
        func.sum(
            case(
                (LandingFact.success_flag.is_(False), 1),
                else_=0
            )
        )
    ).label("fail_count")

    result = (
        db.query(
            LocationDimension.name.label("location_name"),
            fail_count
        )
        .join(
            LocationDimension,
            LandingFact.location_key == LocationDimension.location_key
        )
        .group_by(LocationDimension.name)
        .order_by(fail_count.desc())
        .all()
    )

    return [
        {
            "fail_count": row.fail_count or 0,
            "location_name": row.location_name
        }
        for row in result
    ]

def get_success_rate_per_landing_type(db: Session):
    success_rate = (
        func.sum(
            case(
                (LandingFact.success_flag.is_(True), 1),
                else_=0
            )
        ) * 100.0
        / func.count(LandingFact.landing_fact_key)
    ).label("success_rate")

    result = (
        db.query(
            LandingTypeDimension.landing_type_name.label("landing_type_name"),
            success_rate
        )
        .join(
            LandingTypeDimension,
            LandingFact.landing_type_key == LandingTypeDimension.landing_type_key
        )
        .group_by(LandingTypeDimension.landing_type_name)
        .order_by(success_rate.desc())
        .all()
    )

    return [
        {
            "landing_type_name": row.landing_type_name,
            "success_rate": float(row.success_rate or 0)
        }
        for row in result
    ]