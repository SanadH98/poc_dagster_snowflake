-- Fails if any required field is NULL or blank
SELECT *
FROM POC_DB2.POC_SCHEMA2.Recipe_stageing
WHERE
      Recipe IS NULL OR TRIM(Recipe) = ''
   OR Ingredient IS NULL OR TRIM(Ingredient) = ''
   OR Quantity IS NULL
   OR Unit IS NULL OR TRIM(Unit) = ''