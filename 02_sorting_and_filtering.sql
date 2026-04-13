/* PROJECT NAME: Customer & Inventory Sorting Analysis
BUSINESS GOAL: Organize customer data by age and location, and identify high-value inventory items.
TABLES USED: Customers, Orders
DATE: April 2026
*/

-- EXERCISE 1: Sorting customers from youngest to oldest
SELECT * FROM Customers 
ORDER BY age ASC;

-- EXERCISE 2: Creating a targeted location list alphabetically
SELECT first_name AS [First Name], country AS [Location] 
FROM Customers 
ORDER BY country ASC;

-- EXERCISE 3: Identifying the most expensive items in the store
SELECT item AS [Item], amount AS [Amount NGN] 
FROM Orders 
ORDER BY amount DESC;

-- RESULT OBSERVED:
-- Successfully sorted customer demographics and identified the 'Monitor' (12,000 NGN) as the highest-value product in inventory.
