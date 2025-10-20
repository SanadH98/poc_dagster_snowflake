
  
    

create or replace transient table POC_DB2.POC_SCHEMA2.recipe_ingredient_master_check
    
    
    
    as (-- models/recipe_ingredient_status.sql
-- models/recipe_ingredient_status.sql
SELECT 
    r.RecipeId,                      
    r.Recipe,
    r.Ingredient,
    r.Quantity,
    r.Unit AS Recipe_Unit,
    CASE 
        WHEN r.Ingredient IN (SELECT Ingredient FROM POC_DB2.POC_SCHEMA2.Ingredient) 
        THEN '✅ Exists in Ingredient Master'
        ELSE '❌ Missing in Ingredient Master'
    END AS Ingredient_Status
FROM POC_DB2.POC_SCHEMA2.Recipe_stageing r
ORDER BY r.Recipe, r.Ingredient;
    )
;


  