# Q4: Application Structure – Mini Data Pipeline
#
# Task: Implement a simple data pipeline that:
#   1. Ingests a list of records (provided as Python dicts)
#   2. Filters records based on a minimum age
#   3. Transforms each record to a CSV-style string "name,age"
#   4. Returns the transformed results as a list
#
# Implement the three stage functions and run_pipeline which wires them together.
#
# Discussion questions (no code needed – be ready to talk through these):
#   - How would you split this into separate modules in a larger project?
#   - Where would you add error handling and logging?
#   - How would you read from a real JSON file and write to a real CSV file?


def load_records(data: list) -> list:
    """Ingestion step – return the records as-is."""
    # Implement
    return data


def filter_records(records: list, min_age: int) -> list:
    """Return only records where age >= min_age."""
    # Implement
    return [record for record in records if record["age"] >= min_age]


def to_csv_rows(records: list) -> list:
    """
    Transform each record dict into a CSV string "name,age".
    Example: {"name": "alice", "age": 30} → "alice,30"
    """
    # Implement
    return [f"{record['name']},{record['age']}" for record in records]


def run_pipeline(data: list, min_age: int) -> list:
    """Load, filter, then convert records to CSV rows."""
    # Call the three functions above in sequence
    records = load_records(data)
    filtered = filter_records(records, min_age)
    csv_rows = to_csv_rows(filtered)
    return csv_rows
