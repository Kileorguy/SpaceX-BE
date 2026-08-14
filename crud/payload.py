from sqlalchemy.orm import Session
from sqlalchemy import func, case
from sqlalchemy.orm import aliased

from models.models import *


def get_avg_payload_cost_mass_per_type(db: Session):
    result = (
        db.query(
            PayloadFact.payload_type.label("payload_type"),

            func.avg(
                case(
                    (
                        PayloadFact.cost.notin_([0, -1]),
                        PayloadFact.cost
                    )
                )
            ).label("avg_cost"),

            func.avg(
                case(
                    (
                        PayloadFact.mass_kg.notin_([0, -1]),
                        PayloadFact.mass_kg
                    )
                )
            ).label("avg_mass")
        )
        .group_by(PayloadFact.payload_type)
        .order_by(PayloadFact.payload_type)
        .all()
    )

    return {
        "types" : [row.payload_type for row in result],
        "averageCost" : [float(row.avg_cost or 0) for row in result],
        "averageMass" : [float(row.avg_mass or 0) for row in result]
    }
def get_payload_count_per_manufacturer(db: Session):
    manufacturer = aliased(AgencyDimension)

    result = (
        db.query(
            manufacturer.agency_name.label("manufacturer"),
            func.count(PayloadFact.payload_fact_key).label("payload_count")
        )
        .join(
            manufacturer,
            PayloadFact.manufacturer_key == manufacturer.agency_key
        )
        .group_by(manufacturer.agency_name)
        .order_by(
            func.count(PayloadFact.payload_fact_key).desc()
        )
        .all()
    )

    return {
        "manufacturers" : [row.manufacturer for row in result],
        "count" : [row.payload_count for row in result]
    }

def get_payload_count_per_operator(db: Session):
    operator = aliased(AgencyDimension)

    result = (
        db.query(
            operator.agency_name.label("operator"),
            func.count(PayloadFact.payload_fact_key).label("payload_count")
        )
        .join(
            operator,
            PayloadFact.operator_key == operator.agency_key
        )
        .group_by(operator.agency_name)
        .order_by(
            func.count(PayloadFact.payload_fact_key).desc()
        )
        .all()
    )

    return {
        "operators" : [row.operator for row in result],
        "count" : [row.payload_count for row in result]
    }
def get_avg_cost_mass_per_manufacturer(db: Session):
    manufacturer = aliased(AgencyDimension)

    result = (
        db.query(
            manufacturer.agency_name.label("manufacturer"),
            func.avg(PayloadFact.cost).label("avg_cost"),
            func.avg(PayloadFact.mass_kg).label("avg_mass")
        )
        .join(
            manufacturer,
            PayloadFact.manufacturer_key == manufacturer.agency_key
        )
        .group_by(manufacturer.agency_name)
        .order_by(
            func.avg(PayloadFact.cost).desc()
        )
        .filter(
            PayloadFact.payload_type == "Commercial"
        )
        .all()
    )

    return {
        "manufacturers" : [row.manufacturer for row in result],
        "averageCost" : [row.avg_cost for row in result],
        "averageMass" : [row.avg_mass for row in result]
    }

def get_total_payload(db:Session):
    result = (
        db.query(
            func.count(PayloadFact.payload_fact_key).label("payload_count")
        ).scalar()
    )

    return {
        "count": result or 0
    }
