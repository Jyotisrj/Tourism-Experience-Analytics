USE Tourism_Experience_Analytics;
GO

-- Check total imported records
SELECT COUNT(*) AS Total_Records
FROM dbo.Tourism_Transactions;

-- Display first 10 records
SELECT TOP 10 *
FROM dbo.Tourism_Transactions;

-- Check missing CityId values
SELECT COUNT(*) AS Missing_CityId
FROM dbo.Tourism_Transactions
WHERE CityId IS NULL;