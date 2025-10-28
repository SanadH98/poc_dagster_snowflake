from dagster import op
from pathlib import Path

@op(required_resource_keys={"snowflake"})
def validate_recipe_required_fields_op(context):
    """
    -------------------------------
    PURPOSE:
    -------------------------------
    Validate that all required fields in the Recipe_stageing table are filled.
    Fields validated: Recipe, Ingredient, Quantity, Unit.

    -------------------------------
    BEHAVIOR:
    -------------------------------
    1. Reads the SQL query from a file in the 'queries' folder.
    2. Executes the query directly on Snowflake using the Snowflake resource.
    3. Logs all failing rows as key:value pairs in the Dagster UI for easy inspection.
    4. Raises a ValueError if any invalid rows are found (fails the Dagster step).
    5. If all rows pass, logs a success message and returns True.
    """

    # -------------------------------
    # Step 1: Locate SQL query file
    # -------------------------------
    query_path = Path(__file__).parent.parent / "queries" / "check_recipes_required_fields.sql"
    if not query_path.exists():
        raise FileNotFoundError(f"❌ SQL file not found: {query_path}")

    # Read the SQL query text from file
    query = query_path.read_text()

    # Log start of validation
    context.log.info("Running Required Fields check on Recipe_stageing table...")

    # -------------------------------
    # Step 2: Execute SQL query in Snowflake
    # -------------------------------
    with context.resources.snowflake.get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()  # Fetch all rows that violate the validation
            columns = [desc[0] for desc in cursor.description]  # Get column names dynamically

    # -------------------------------
    # Step 3: Handle query results
    # -------------------------------
    if results:
        # Log all invalid rows in key:value format
        context.log.error(f"⚠️ Found rows with missing required fields ({len(results)} rows):")
        for row in results:
            row_dict = dict(zip(columns, row))
            row_str = ", ".join(f"{k}: {v}" for k, v in row_dict.items())
            context.log.error(row_str)

        # Raise an exception to mark the Dagster step as failed
        raise ValueError("Required fields validation failed! See logs for details.")
    else:
        # Log success if no rows failed the validation
        context.log.info("✅ All required fields are filled.")

    # Return True for downstream ops or to indicate success
    return True
