from dagster import schedule
from poc_dagster.jobs.job_recipe_required_fields import recipe_required_fields_job

# ---------------------------------------
# Daily Schedule: Recipe Required Fields Check
# ---------------------------------------
# This schedule automatically triggers the `recipe_required_fields_job` every day.
# Purpose:
# - Ensure that all required fields in the Recipe_stageing table are not NULL or empty.
# - Keeps data quality in check by performing automated daily validation.
#
# Configuration:
# - cron_schedule="40 19 * * *": Run daily at 19:40 UTC (7:40 PM UTC).
# - execution_timezone="Asia/Jerusalem": Converts cron time to local timezone for execution.
# - job: Links this schedule to the `recipe_required_fields_job`.
# - return {}: Optional run configuration; can be used to pass parameters or override settings.
#
# Dagster UI:
# - This schedule will appear under the "Automation" tab in Dagster UI.
# - Allows monitoring, triggering manually, or pausing if needed.

@schedule(
    cron_schedule="40 19 * * *",  # Run daily at 7:40 PM UTC
    job=recipe_required_fields_job,
    execution_timezone="Asia/Jerusalem"  # Local timezone
)
def daily_recipe_required_fields_schedule(_context):
    """
    Schedule to run the recipe_required_fields_job daily at 7:40 PM UTC (Jerusalem time).
    """
    return {}  # Optional: pass run config here
