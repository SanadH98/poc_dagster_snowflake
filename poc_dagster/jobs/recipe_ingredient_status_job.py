from dagster import job
from poc_dagster.ops.recipe_ingredient_master_ops import run_recipe_ingredient_check_op, validate_recipe_ingredient_status_op

@job()
def run_and_validate_recipe_ingredient_status_job():
    """
    ✅ Purpose:
    Dagster Job to validate that all ingredients in the Recipe_stageing table exist 
    in the Ingredient master table.

    🔹 Scenario being tested:
    - Check that each ingredient listed in recipes exists in the master Ingredient table.
    - Any missing ingredient should be flagged for correction.

    🔹 Steps executed in this job:
    1. Run the DBT model via 'run_recipe_ingredient_check_op':
       - This DBT model creates the 'RECIPE_INGREDIENT_STATUS' table in Snowflake.
       - The table contains each recipe ingredient and its existence status.
       - DBT handles transformations or joins required to build this status table.
    2. Validate the table using 'validate_recipe_ingredient_status_op':
       - Polls Snowflake to ensure the table exists (waits up to 60 seconds, checks every 5 seconds).
       - Queries the table to read ingredient status.
       - Logs all existing and missing ingredients in Dagster UI.
       - Raises an error to fail the step if any missing ingredient is found.

    🔹 Why use a Dagster Job:
    - Combines DBT transformation and validation into a single, observable pipeline.
    - Ensures step dependency: validation only runs after DBT successfully creates the table.
    - Makes results visible in the Dagster UI with full logging.

    🔹 Expected Results:
    - Job succeeds if all recipe ingredients exist in the master table.
    - Job fails if any ingredient is missing, providing a detailed log for review.
    """
    # Step 1: Execute the DBT model op
    dbt_done = run_recipe_ingredient_check_op()  # Provides dummy output to enforce dependency

    # Step 2: Execute the validation op after DBT completes
    validate_recipe_ingredient_status_op(dbt_done)
