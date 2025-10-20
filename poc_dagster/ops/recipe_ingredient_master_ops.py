from dagster import op
from dagster_dbt import DbtCliResource
from poc_dagster.resources.snowflake_resource import snowflake
import time

# -----------------------------
# STEP 1: Run DBT model
# -----------------------------
@op(required_resource_keys={"dbt"})
def run_recipe_ingredient_check_op(context):
    """
    ✅ Purpose:
    Run a DBT model to create the RECIPE_INGREDIENT_STATUS table.
    
    🔹 Steps:
    1. Uses the DBT CLI resource provided by Dagster.
    2. Executes the model 'recipe_ingredient_master_check' in your DBT project.
    3. Logs progress and completion in Dagster UI.
    
    🔹 Returns:
    True (dummy output) to enforce dependency for downstream validation op.
    """
    context.log.info("🔄 Running DBT model: recipe_ingredient_master_check...")
    
    # Run the DBT model
    context.resources.dbt.cli(["run", "--select", "recipe_ingredient_master_check"])
    
    context.log.info("✅ DBT execution completed. Table RECIPE_INGREDIENT_STATUS should exist now.")
    return True  # Dummy output to enforce downstream dependency

# -----------------------------
# STEP 2: Validate the table with waiter
# -----------------------------
@op(required_resource_keys={"snowflake"})
def validate_recipe_ingredient_status_op(context, dbt_done: bool):
    """
    ✅ Purpose:
    Poll Snowflake to ensure RECIPE_INGREDIENT_STATUS table exists, 
    then validate ingredient status for each recipe.

    🔹 Steps:
    1. Connect to Snowflake using the centralized Snowflake resource.
    2. Wait up to 60 seconds for the table to exist (poll every 5 seconds).
    3. Once table exists, fetch all rows.
    4. Log total rows checked and details of each row in Dagster UI.
    5. Identify missing ingredients ('❌') and raise an error if any exist.
    6. Log a warning if the table has no rows.

    🔹 Parameters:
    dbt_done: bool - Dummy input from the DBT run op to enforce dependency.

    🔹 Returns:
    results: list of rows from RECIPE_INGREDIENT_STATUS table.
    """
    # Use Snowflake resource context manager correctly
    with context.resources.snowflake.get_connection() as conn:
        cursor = conn.cursor()

        # Polling parameters
        timeout = 60  # Maximum wait time in seconds
        interval = 5  # Check interval in seconds
        elapsed = 0

        # Step 1: Wait for table existence
        while elapsed < timeout:
            cursor.execute("""
                SELECT COUNT(*)
                FROM INFORMATION_SCHEMA.TABLES
                WHERE TABLE_SCHEMA='POC_SCHEMA2'
                  AND TABLE_NAME='RECIPE_INGREDIENT_STATUS'
            """)
            exists = cursor.fetchone()[0]

            if exists:
                context.log.info("✅ Table RECIPE_INGREDIENT_STATUS exists. Continuing validation...")
                break  # Exit loop as soon as table exists

            context.log.info(f"⏳ Waiting for table RECIPE_INGREDIENT_STATUS... {elapsed}/{timeout}s")
            time.sleep(interval)
            elapsed += interval
        else:
            raise ValueError("❌ Table RECIPE_INGREDIENT_STATUS not found after 60 seconds.")

        # Step 2: Fetch data for validation
        cursor.execute("""
            SELECT Recipe, Ingredient, Ingredient_Status
            FROM POC_DB2.POC_SCHEMA2.RECIPE_INGREDIENT_STATUS
        """)
        results = cursor.fetchall()
        cursor.close()

    # Step 3: Log and validate results
    if results:
        context.log.info(f"Total rows checked: {len(results)}")
        for row in results:
            context.log.info(row)

        # Identify missing ingredients
        missing = [r for r in results if r[-1].startswith("❌")]
        if missing:
            context.log.error(f"❌ Found {len(missing)} missing ingredients!")
            raise ValueError("Some ingredients are missing in the master Ingredient table!")
    else:
        context.log.warning("⚠️ No rows found in RECIPE_INGREDIENT_STATUS!")

    # Return all rows for downstream assets or reporting
    return results
