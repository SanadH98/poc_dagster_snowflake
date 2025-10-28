from dagster import op
from pathlib import Path

@op(required_resource_keys={"snowflake"})
def validate_recipe_unit_op(context):
    """
    -------------------------------
    PURPOSE:
    -------------------------------
    Validate the 'Unit' column in the Recipe_stageing table.  
    Business rule: Only 'OZ' or 'Each' ,'oz-fl', 'OZ-wt' are allowed values.  

    -------------------------------
    STEPS:
    -------------------------------
    1️⃣ Read the SQL query from the file 'check_recipe_unit_validation.sql'.
    2️⃣ Connect to Snowflake using the configured Snowflake resource.
    3️⃣ Execute the query to fetch rows that violate the UOM rule.
    4️⃣ Log all violating rows in the Dagster UI as key:value pairs.
    5️⃣ Fail the Dagster step if any invalid row is found.
    6️⃣ Log a success message if all rows are valid.
    """

    # -------------------------------
    # Step 1: Locate SQL file
    # -------------------------------
    query_path = Path(__file__).parent.parent / "queries" / "check_recipe_unit_validation.sql"
    if not query_path.exists():
        raise FileNotFoundError(f"❌ SQL file not found: {query_path}")

    # Read the SQL content from the file
    query = query_path.read_text()

    # Log start of validation
    context.log.info("🔎 Running UOM validation on Recipe_stageing table...")

    # -------------------------------
    # Step 2 & 3: Connect to Snowflake and execute query
    # -------------------------------
    with context.resources.snowflake.get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)  # Execute validation query
            results = cursor.fetchall()  # Fetch all rows violating the rule
            columns = [desc[0] for desc in cursor.description]  # Get column names

    # -------------------------------
    # Step 4: Process results
    # -------------------------------
    if results:
        # Log all invalid rows in key:value format
        context.log.error(f"⚠️ Found rows with invalid Unit values ({len(results)} rows):")
        for row in results:
            row_dict = dict(zip(columns, row))
            row_str = ", ".join(f"{k}: {v}" for k, v in row_dict.items())
            context.log.error(row_str)

        # Step 5: Fail the step to mark the job as failed
        raise ValueError("UOM validation failed! See logs for details.")
    else:
        # Step 6: Log success message
        context.log.info("✅ All Unit values are valid (OZ or Each).")

    # Return True to indicate success for downstream ops or jobs
    return True
