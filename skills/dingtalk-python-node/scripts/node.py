def main(params):
    if not isinstance(params, dict) or not isinstance(params.get("records"), list):
        raise ValueError("Expected records array")
    values = []
    missing = 0
    for index, row in enumerate(params["records"]):
        if not isinstance(row, dict) or "amount" not in row:
            raise ValueError(f"records[{index}].amount is missing")
        if row["amount"] is None:
            missing += 1
        else:
            values.append(row["amount"])
    return {"values": values, "missing": missing}
