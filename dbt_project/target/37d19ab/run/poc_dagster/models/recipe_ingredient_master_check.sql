
  
    

create or replace transient table POC_DB2.POC_SCHEMA2.recipe_ingredient_master_check
    
    
    
    as (-- ------------------------------------------------------------------------
-- DBT Model: recipe_ingredient_status.sql
-- Purpose:
--   This query validates the ingredients listed in the Recipe_stageing table
--   against the master Ingredient table.
--
--   For each recipe ingredient:
--     - Checks if the ingredient exists in the Ingredient master table.
--     - Marks the status as "✅ Exists in Ingredient Master" or
--       "❌ Missing in Ingredient Master".
--
-- Usage:
--   - This model is executed via DBT.
--   - The resulting table can be used by Dagster ops for validation and
--     business rule enforcement.
--   - Helps track data quality and completeness of recipe ingredients.
--
-- Notes:
--   - RecipeId is included for unique identification.
--   - Quantity and Unit are included to give context for potential validations.
--   - The model is materialized as a table or view in Snowflake depending on DBT configuration.
-- ------------------------------------------------------------------------

SELECT 
    r.RecipeId,                       -- Unique identifier for each recipe
    r.Recipe,                         -- Recipe name
    r.Ingredient,                      -- Ingredient name
    r.Quantity,                        -- Quantity used in the recipe
    r.Unit AS Recipe_Unit,             -- Unit of measure for the quantity
    CASE 
        WHEN r.Ingredient IN (SELECT Ingredient FROM POC_DB2.POC_SCHEMA2.Ingredient) 
        THEN '✅ Exists in Ingredient Master'  -- Ingredient exists in master table
        ELSE '❌ Missing in Ingredient Master' -- Ingredient is missing in master table
    END AS Ingredient_Status
FROM POC_DB2.POC_SCHEMA2.Recipe_stageing r
ORDER BY r.Recipe, r.Ingredient;        -- Sort for readability
    )
;


  