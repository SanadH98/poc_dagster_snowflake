from dagster_snowflake import snowflake_resource as base_snowflake_resource

# ------------------------------------------------------------------------
# Configured Snowflake resource
# ------------------------------------------------------------------------
# Purpose:
#   - Defines a reusable Snowflake connection resource for Dagster pipelines.
#   - Allows Ops and Jobs to connect to Snowflake using the credentials below.
#   - Centralizes Snowflake configuration, making it easier to update or reuse.
# ------------------------------------------------------------------------

snowflake = base_snowflake_resource.configured({
    # Snowflake account identifier (subdomain before .snowflakecomputing.com)
    "account": "cksytio-jt18874",

    # Snowflake username for authentication
    "user": "SANAD99",

    # Password for the Snowflake user
    "password": "SanadSnow@1999",

    # Role used to control permissions (SYSADMIN, etc.)
    "role": "SYSADMIN",

    # Database name where the tables live
    "database": "POC_DB2",

    # Schema inside the database where queries will run
    "schema": "POC_SCHEMA2",

    # Snowflake warehouse used for compute resources
    "warehouse": "POC_WH2",
})

# Notes:
# - This resource can be injected into any Dagster Op or Job that requires Snowflake access.
# - Updating the resource here will automatically update all pipelines using it.
# - For security, consider using environment variables or a secrets manager for credentials instead of hardcoding them.
