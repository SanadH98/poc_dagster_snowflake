from dagster_dbt import DbtCliResource
from pathlib import Path

# ------------------------------------------------------------------------
# Centralized DBT Project Path
# ------------------------------------------------------------------------
# Purpose:
#   - Defines the location of the dbt_project folder.
#   - This folder contains all DBT models and dbt_project.yml.
#   - Centralizing the path ensures all Dagster jobs use the same DBT project.
# ------------------------------------------------------------------------
DBT_PROJECT_DIR = Path(r"C:\Users\Sanad Hamad\Documents\sanadpoc\poc_dagster_snowflake\dbt_project")

# ------------------------------------------------------------------------
# Configure DBT CLI Resource
# ------------------------------------------------------------------------
# Purpose:
#   - Creates a reusable DBT resource for Dagster.
#   - Allows Ops or Jobs to execute DBT models, run transformations, and materialize tables/views.
#   - Supports centralized configuration, so any changes propagate to all pipelines.
# ------------------------------------------------------------------------
dbt_resource = DbtCliResource(
    # Absolute path to the DBT project folder (not the YAML file)
    project_dir=str(DBT_PROJECT_DIR),

    # Path to DBT profiles.yml which contains connection info (Snowflake credentials, targets, etc.)
    profiles_dir=r"C:\Users\Sanad Hamad\.dbt"
)

# Notes:
# - Any Dagster Op requiring DBT can declare this resource in its required_resource_keys.
# - Ensures consistency between local development and production pipelines.
# - For security, sensitive connection details are stored in profiles.yml and not hard-coded here.
