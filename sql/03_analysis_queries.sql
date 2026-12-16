USE Tourism_Experience_Analytics;
GO

-- =====================================================
-- SECTION 1: BASIC DATA OVERVIEW
-- =====================================================

-- Query 1: Total Tourism Transactions
SELECT COUNT(*) AS Total_Transactions
FROM dbo.Tourism_Transactions;
GO

-- Query 2: Total Unique Users
SELECT COUNT(DISTINCT UserId) AS Total_Unique_Users
FROM dbo.Tourism_Transactions;
GO

-- Query 3: Total Unique Attractions
SELECT COUNT(DISTINCT AttractionId) AS Total_Attractions
FROM dbo.Tourism_Transactions;
GO

-- Query 4: Overall Dataset Summary
SELECT
    COUNT(*) AS Total_Transactions,
    COUNT(DISTINCT UserId) AS Unique_Users,
    COUNT(DISTINCT AttractionId) AS Unique_Attractions,
    MIN(VisitYear) AS First_Visit_Year,
    MAX(VisitYear) AS Last_Visit_Year,
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Average_Rating
FROM dbo.Tourism_Transactions;
GO


-- =====================================================
-- SECTION 2: RATING ANALYSIS
-- =====================================================

-- Query 5: Rating Distribution
SELECT
    Rating,
    COUNT(*) AS Total_Ratings,
    CAST(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER ()
        AS DECIMAL(5,2)
    ) AS Rating_Percentage
FROM dbo.Tourism_Transactions
GROUP BY Rating
ORDER BY Rating;
GO

-- Query 6: Average Rating
SELECT
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Overall_Average_Rating
FROM dbo.Tourism_Transactions;
GO

-- Query 7: Average Rating by Visitor Mode
SELECT
    VisitModeName,
    COUNT(*) AS Total_Transactions,
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Average_Rating
FROM dbo.Tourism_Transactions
GROUP BY VisitModeName
ORDER BY Average_Rating DESC;
GO


-- =====================================================
-- SECTION 3: VISITOR MODE ANALYSIS
-- =====================================================

-- Query 8: Visitor Mode Distribution
SELECT
    VisitModeName,
    COUNT(*) AS Total_Visits,
    CAST(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER ()
        AS DECIMAL(5,2)
    ) AS Visit_Percentage
FROM dbo.Tourism_Transactions
GROUP BY VisitModeName
ORDER BY Total_Visits DESC;
GO

-- Query 9: Most Popular Visitor Mode
SELECT TOP 1
    VisitModeName,
    COUNT(*) AS Total_Visits
FROM dbo.Tourism_Transactions
GROUP BY VisitModeName
ORDER BY Total_Visits DESC;
GO


-- =====================================================
-- SECTION 4: ATTRACTION ANALYSIS
-- =====================================================

-- Query 10: Most Visited Attractions
SELECT TOP 10
    AttractionId,
    Attraction,
    COUNT(*) AS Total_Visits
FROM dbo.Tourism_Transactions
GROUP BY AttractionId, Attraction
ORDER BY Total_Visits DESC;
GO

-- Query 11: Highest Rated Attractions
-- Minimum 50 transactions to reduce small-sample effects
SELECT
    Attraction,
    COUNT(*) AS Total_Visits,
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Average_Rating
FROM dbo.Tourism_Transactions
GROUP BY Attraction
HAVING COUNT(*) >= 50
ORDER BY Average_Rating DESC;
GO

-- Query 12: Attraction Type Performance
SELECT
    AttractionType,
    COUNT(*) AS Total_Visits,
    COUNT(DISTINCT AttractionId) AS Unique_Attractions,
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Average_Rating
FROM dbo.Tourism_Transactions
GROUP BY AttractionType
ORDER BY Total_Visits DESC;
GO

-- Query 13: Top 5 Attractions by Average Rating
SELECT TOP 5
    Attraction,
    COUNT(*) AS Total_Visits,
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Average_Rating
FROM dbo.Tourism_Transactions
GROUP BY Attraction
HAVING COUNT(*) >= 50
ORDER BY Average_Rating DESC;
GO


-- =====================================================
-- SECTION 5: TIME-BASED ANALYSIS
-- =====================================================

-- Query 14: Yearly Tourism Trends
SELECT
    VisitYear,
    COUNT(*) AS Total_Transactions,
    COUNT(DISTINCT UserId) AS Unique_Visitors,
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Average_Rating
FROM dbo.Tourism_Transactions
GROUP BY VisitYear
ORDER BY VisitYear;
GO

-- Query 15: Monthly Tourism Trends
SELECT
    VisitMonth,
    COUNT(*) AS Total_Transactions,
    COUNT(DISTINCT UserId) AS Unique_Visitors,
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Average_Rating
FROM dbo.Tourism_Transactions
GROUP BY VisitMonth
ORDER BY VisitMonth;
GO

-- Query 16: Most Popular Visit Month
SELECT TOP 1
    VisitMonth,
    COUNT(*) AS Total_Transactions
FROM dbo.Tourism_Transactions
GROUP BY VisitMonth
ORDER BY Total_Transactions DESC;
GO


-- =====================================================
-- SECTION 6: GEOGRAPHICAL ANALYSIS
-- =====================================================

-- Query 17: Top 10 Countries by Recorded Transactions
SELECT TOP 10
    Country,
    COUNT(*) AS Total_Transactions,
    COUNT(DISTINCT UserId) AS Unique_Visitors
FROM dbo.Tourism_Transactions
GROUP BY Country
ORDER BY Total_Transactions DESC;
GO

-- Query 18: Transactions by Continent
SELECT
    Continent,
    COUNT(*) AS Total_Transactions,
    COUNT(DISTINCT UserId) AS Unique_Visitors
FROM dbo.Tourism_Transactions
GROUP BY Continent
ORDER BY Total_Transactions DESC;
GO

-- Query 19: Top 10 Cities by Recorded Transactions
SELECT TOP 10
    CityName,
    Country,
    COUNT(*) AS Total_Transactions,
    COUNT(DISTINCT UserId) AS Unique_Visitors
FROM dbo.Tourism_Transactions
WHERE CityName <> 'Unknown'
GROUP BY CityName, Country
ORDER BY Total_Transactions DESC;
GO


-- =====================================================
-- SECTION 7: VISITOR PREFERENCE ANALYSIS
-- =====================================================

-- Query 20: Visitor Mode vs Attraction Type
SELECT
    VisitModeName,
    AttractionType,
    COUNT(*) AS Total_Visits,
    AVG(CAST(Rating AS DECIMAL(10,2))) AS Average_Rating
FROM dbo.Tourism_Transactions
GROUP BY VisitModeName, AttractionType
ORDER BY VisitModeName, Total_Visits DESC;
GO

-- Query 21: Most Popular Attraction Type for Each Visitor Mode
WITH ModePreferences AS
(
    SELECT
        VisitModeName,
        AttractionType,
        COUNT(*) AS Total_Visits,
        ROW_NUMBER() OVER (
            PARTITION BY VisitModeName
            ORDER BY COUNT(*) DESC
        ) AS Preference_Rank
    FROM dbo.Tourism_Transactions
    GROUP BY VisitModeName, AttractionType
)
SELECT
    VisitModeName,
    AttractionType,
    Total_Visits
FROM ModePreferences
WHERE Preference_Rank = 1
ORDER BY Total_Visits DESC;
GO


-- =====================================================
-- SECTION 8: DATA QUALITY CHECKS
-- =====================================================

-- Query 22: Check Missing Values in Important Columns
SELECT
    SUM(CASE WHEN UserId IS NULL THEN 1 ELSE 0 END) AS Missing_UserId,
    SUM(CASE WHEN AttractionId IS NULL THEN 1 ELSE 0 END) AS Missing_AttractionId,
    SUM(CASE WHEN Rating IS NULL THEN 1 ELSE 0 END) AS Missing_Rating,
    SUM(CASE WHEN CityId IS NULL THEN 1 ELSE 0 END) AS Missing_CityId,
    SUM(CASE WHEN CityName IS NULL THEN 1 ELSE 0 END) AS Missing_CityName
FROM dbo.Tourism_Transactions;
GO

-- Query 23: Check Duplicate Transaction IDs
SELECT
    TransactionId,
    COUNT(*) AS Duplicate_Count
FROM dbo.Tourism_Transactions
GROUP BY TransactionId
HAVING COUNT(*) > 1;
GO

-- Query 24: Check Invalid Ratings
SELECT *
FROM dbo.Tourism_Transactions
WHERE Rating NOT BETWEEN 1 AND 5
   OR Rating IS NULL;
GO

-- Query 25: Check Invalid Visit Months
SELECT *
FROM dbo.Tourism_Transactions
WHERE VisitMonth NOT BETWEEN 1 AND 12
   OR VisitMonth IS NULL;
GO


-- =====================================================
-- END OF SQL ANALYSIS
-- =====================================================