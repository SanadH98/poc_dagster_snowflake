-- models/total_amount_with_tax.sql
SELECT
    id,
    name,
    amount,
    amount * 1.1 AS amount_with_tax
FROM POC_SCHEMA2.RAW_DATA2