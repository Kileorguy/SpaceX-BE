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

    return {
        "types": [row.spacecraft_type for row in result],
        "success_rate" : [row.success_rate or 0 for row in result]
    }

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
        .limit(10)
    )

    return {
        "locations": [
            row.location_name
            for row in result
        ],
        "failures": [
            row.fail_count or 0
            for row in result
        ]
    }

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
        .limit(5)
    )

    return {
        "types": [row.landing_type_name for row in result],
        "failures": [row.success_rate or 0 for row in result]
    }

def get_landing_type_percentage(db: Session):
    result = (
        db.query(
            LandingTypeDimension.landing_type_name.label("landing_type"),
            func.count(LandingFact.landing_fact_key).label("count")
        )
        .join(
            LandingTypeDimension,
            LandingFact.landing_type_key == LandingTypeDimension.landing_type_key
        )
        .group_by(
            LandingTypeDimension.landing_type_name
        )
        .order_by(
            func.count(LandingFact.landing_fact_key).desc()
        )
        .all()
    )

    total = sum(row.count for row in result)

    return {
        "series" : [row.count/total*100 for row in result],
        "labels" : [row.landing_type for row in result],
        "count" : [row.count for row in result]
    }

    #     [
    #     {
    #         "landing_type": row.landing_type,
    #         "percentage": (
    #             (row.count / total * 100)
    #             if total > 0
    #             else 0
    #         )
    #     }
    #     for row in result
    # ]