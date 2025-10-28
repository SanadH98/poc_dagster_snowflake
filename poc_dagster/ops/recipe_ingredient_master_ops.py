from dagster import op
from dagster_dbt import DbtCliResource
from poc_dagster.resources.snowflake_resource import snowflake
import time

# -----------------------------
# STEP 1: Run DBT model
# -----------------------------
@op(required_resource_keys={"dbt"})
def run_recipe_ingredient_check_op(context):
    context.log.info("🔄 Running DBT model: recipe_ingredient_master_check...")

    context.resources.dbt.cli([
        "run",
        "--select",
        "recipe_ingredient_master_check",
        "--full-refresh"
    ])

    context.log.info("✅ DBT execution completed. RECIPE_INGREDIENT_STATUS view should exist now.")
    return True  # Dummy output for downstream dependency

# -----------------------------
# STEP 2: Validate the view directly
# -----------------------------
@op(required_resource_keys={"snowflake"})
def validate_recipe_ingredient_status_op(context, dbt_done: bool):
    with context.resources.snowflake.get_connection() as conn:
        cursor = conn.cursor()
        timeout = 60
        interval = 5
        elapsed = 0

        # Poll until the view exists
        while elapsed < timeout:
            try:
                cursor.execute("""
                    SELECT 1
                    FROM POC_DB2.POC_SCHEMA2.RECIPE_INGREDIENT_MASTER_CHECK
                    LIMIT 1
                """)
                context.log.info("✅ RECIPE_INGREDIENT_MASTER_CHECK view exists. Continuing validation...")
                break
            except Exception:
                context.log.info(f"⏳ Waiting for RECIPE_INGREDIENT_MASTER_CHECK view... {elapsed}/{timeout}s")
                time.sleep(interval)
                elapsed += interval
        else:
            raise ValueError("❌ RECIPE_INGREDIENT_MASTER_CHECK view not found after 60 seconds.")

        # Fetch all rows for validation
        cursor.execute("""
            SELECT ID, Recipe, Ingredient, Ingredient_Status
            FROM POC_DB2.POC_SCHEMA2.RECIPE_INGREDIENT_MASTER_CHECK
        """)
        results = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        cursor.close()

    # Log and validate results as key:value pairs
    missing = []
    if results:
        context.log.info(f"Total rows checked: {len(results)}")
        for row in results:
            row_dict = dict(zip(columns, row))
            row_str = ", ".join(f"{k}: {v}" for k, v in row_dict.items())
            context.log.info(row_str)

            # 🔹 Use robust original check for missing ingredients
            if str(row[-1]).startswith("❌"):
                missing.append(row_dict)

        if missing:
            context.log.error(f"❌ Found {len(missing)} missing ingredients!")
            for r in missing:
                row_str = ", ".join(f"{k}: {v}" for k, v in r.items())
                context.log.error(row_str)
            raise ValueError("Some ingredients are missing in the master Ingredient table!")

    else:
        context.log.warning("⚠️ No rows found in RECIPE_INGREDIENT_MASTER_CHECK view!")

    return results
