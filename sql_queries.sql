SELECT `Traffic Source`,
SUM(`Page Views`) AS Total_Views
FROM website_data
GROUP BY `Traffic Source`;

SELECT `Traffic Source`,
AVG(`Conversion Rate`) AS Avg_Conversion
FROM website_data
GROUP BY `Traffic Source`;

SELECT AVG(`Bounce Rate`)
FROM website_data;