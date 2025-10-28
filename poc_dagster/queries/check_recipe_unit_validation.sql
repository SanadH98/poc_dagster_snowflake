-- This SQL query checks the "Unit" column in Recipe_stageing
-- Business rule: Only valid values are 'OZ' or 'Each'
-- Rows where Unit is NULL, empty, or not in the allowed values will be returned

SELECT *
FROM POC_DB2.POC_SCHEMA2.Recipe_stageing
WHERE Unit NOT IN ('OZ', 'Each','oz-wt','Oz-fl','OZ-wt')
   OR Unit IS NULL
   OR TRIM(Unit) = ''
   OR TRIM(Unit) = '0'
