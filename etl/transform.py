from pydantic import ValidationError

from etl.models import Order


def validate_rows(rows):
    valid = []
    rejected = []
    for row in rows:
        try:
           order = Order.model_validate(row)
           valid.append(order)
        except ValidationError as e:
             rejected.append({**row, "error": "; ".join(
               f"{err['loc'][0]}: {err['msg']}" for err in e.errors()
                )})
    return valid, rejected