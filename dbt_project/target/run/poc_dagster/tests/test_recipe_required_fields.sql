
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  -- Fails if any required field is NULL or blank
SELECT *
FROM POC_DB2.POC_SCHEMA2.Recipe_stageing
WHERE
      Recipe IS NULL OR TRIM(Recipe) = ''
   OR Ingredient IS NULL OR TRIM(Ingredient) = ''
   OR Quantity IS NULL
   OR Unit IS NULL OR TRIM(Unit) = ''
  
  
      
    ) dbt_internal_test