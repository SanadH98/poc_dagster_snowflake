-- =========================================================
-- Purpose: Validate required fields in Recipe_stageing table
-- Business rule: Recipe, Ingredient, Quantity, and Unit must be filled
-- Returns all rows that violate the rule (missing or invalid values)
-- =========================================================

SELECT *
FROM POC_DB2.POC_SCHEMA2.Recipe_stageing
WHERE
    -- Check if Recipe field is NULL or empty after trimming spaces
    Recipe IS NULL OR TRIM(Recipe) = ''
    
    -- Check if Ingredient field is NULL or empty after trimming spaces
    OR Ingredient IS NULL OR TRIM(Ingredient) = ''
    
    -- Check if Quantity field is NULL
    OR Quantity IS NULL  OR TRIM(Quantity) = '0'
    
    -- Check if Unit field is NULL, empty, or zero (invalid value)
    OR Unit IS NULL OR TRIM(Unit) = '' OR TRIM(Unit) = '0'
