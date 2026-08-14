from sqlalchemy.orm import Session
from sqlalchemy import func, case

from models.models import *


def get_launches(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(LaunchFact)
        .offset(skip)
        .limit(limit)
        .all()
    )

def get_launch_success_rate(db: Session):
    result = (
        db.query(
            (
                func.sum(
                    case(
                        (LaunchFact.success.is_(True), 1),
                        else_=0
                    )
                )
                * 100.0
                / func.count(LaunchFact.success)
            ).label("success_rate")
        )
        .first()
    )

    return result.success_rate

def get_launch_success_rate_by_mission_type(
    db: Session,
):
    result = (
        db.query(
            MissionDimension.mission_type.label("mission_type"),
            (
                func.sum(
                    case(
                        (LaunchFact.success.is_(True), 1),
                        else_=0
                    )
                )
                * 100.0
                / func.count(LaunchFact.success)
            ).label("success_rate")
        )
        .join(
            MissionDimension,
            LaunchFact.mission_key == MissionDimension.mission_key
        )
        .group_by(MissionDimension.mission_type)
        .order_by(
            (
                func.sum(
                    case(
                        (LaunchFact.success.is_(False), 1),
                        else_=0
                    )
                )
                / func.count(LaunchFact.success)
            ).desc()
        )
        .all()
    )

    return [
        {
            "mission_type": row.mission_type,
            "success_rate": float(row.success_rate or 0)
        }
        for row in result
    ]


def get_launch_success_rate_by_orbit(
        db: Session,
):
    result = (
        db.query(
            OrbitDimension.name.label("orbit"),

            func.sum(
                case(
                    (LaunchFact.success.is_(True), 1),
                    else_=0
                )
            ).label("successful_launches"),

            func.count(LaunchFact.success).label("total_launches"),
        )
        .join(
            OrbitDimension,
            LaunchFact.orbit_key == OrbitDimension.orbit_id
        )
        .group_by(OrbitDimension.name)
        .order_by(
            (
                    func.sum(
                        case(
                            (LaunchFact.success.is_(True), 1),
                            else_=0
                        )
                    )
                    / func.count(LaunchFact.success)
            ).desc()
        )
        .all()
    )

    return [
        {
            "orbit": row.orbit,
            "success_rate": (
                row.successful_launches / row.total_launches * 100
                if row.total_launches > 0
                else 0
            ),
        }
        for row in result
    ]


def get_launch_success_rate_by_rocket_variant(
    db: Session,
):
    successful_launches = func.count().filter(
        LaunchFact.success.is_(True)
    )

    total_launches = func.count(LaunchFact.date_key)

    success_rate = (
        successful_launches * 100.0 / total_launches
    ).label("success_rate")

    result = (
        db.query(
            RocketDimension.variant.label("rocket_variant"),
            RocketDimension.name.label("rocket_name"),
            RocketDimension.family.label("rocket_family"),
            successful_launches.label("successful_launches"),
            total_launches.label("total_launches"),
            success_rate,
        )
        .join(
            RocketDimension,
            LaunchFact.rocket_key == RocketDimension.rocket_key
        )
        .group_by(RocketDimension.variant, RocketDimension.name, RocketDimension.family)
        .order_by(
            successful_launches.desc()
        ).limit(10)
        .all()
    )

    return [
        {
            "rocket_variant": row.rocket_variant,
            "rocket_name": row.rocket_name,
            "rocket_family": row.rocket_family,
            "successful_launches": row.successful_launches,
            "total_launches": row.total_launches,
            "success_rate": float(row.success_rate or 0),
        }
        for row in result
    ]

def get_launches_by_year_quarter(db: Session):
    result = (
        db.query(
            DateDimension.year.label("year"),
            DateDimension.quarter.label("quarter"),
            func.count(LaunchFact.success).label("total_launches"))
        .join(
            DateDimension,
            LaunchFact.date_key == DateDimension.date_key
        )
        .group_by(
            DateDimension.year,
            DateDimension.quarter
        )
        .order_by(
            DateDimension.year,
            DateDimension.quarter
        )
        .all()
    )

    return [
        {
            "year": row.year,
            "quarter": row.quarter,
            "total_launches": row.total_launches or 0,
        }
        for row in result
    ]