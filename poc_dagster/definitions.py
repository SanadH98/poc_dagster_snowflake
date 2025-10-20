from dagster import Definitions
from poc_dagster.resources.snowflake_resource import snowflake
from poc_dagster.resources.dbt_resource import dbt_resource  # <-- Centralized DBT resource
from poc_dagster.jobs.job_recipe_required_fields import recipe_required_fields_job
from poc_dagster.jobs.job_recipe_unit_validation import recipe_unit_validation_job
from poc_dagster.schedules import daily_recipe_required_fields_schedule
from poc_dagster.jobs.recipe_ingredient_status_job import run_and_validate_recipe_ingredient_status_job

# ---------------------------------------
# Dagster Definitions
# ---------------------------------------
# This file centralizes the registration of all Jobs, Schedules, and Resources
# for the POC pipeline that validates Recipe_stageing data in Snowflake.
#
# ✅ Jobs:
# - recipe_required_fields_job: Checks that all required fields in Recipe_stageing are not NULL or empty.
# - recipe_unit_validation_job: Validates the 'Unit' column for business rules (only 'OZ' or 'Each').
# - run_and_validate_recipe_ingredient_status_job: Uses DBT to create a status table for recipe ingredients 
#   and validates their existence in the master Ingredient table.
#
# ✅ Schedules:
# - daily_recipe_required_fields_schedule: Automatically triggers the required fields job daily.
#
# ✅ Resources:
# - snowflake: Handles Snowflake connections for querying tables.
# - dbt_resource: Centralized DBT CLI resource used for running DBT models from Dagster Ops.
#
# Using this centralized Definitions object allows Dagster UI to:
# 1. Display all jobs and schedules in one place.
# 2. Inject shared resources (Snowflake, DBT) into all jobs automatically.
# 3. Enable monitoring and execution of jobs via UI or CLI.

defs = Definitions(
    jobs=[
        recipe_required_fields_job,
        recipe_unit_validation_job,
        run_and_validate_recipe_ingredient_status_job
    ],
    schedules=[
        daily_recipe_required_fields_schedule
    ],
    resources={
        "snowflake": snowflake,
        "dbt": dbt_resource  # Inject the centralized DBT resource
    }
)
