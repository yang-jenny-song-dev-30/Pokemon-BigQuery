-- Top 10 Strongest Pokémon by Attack
SELECT Name, Attack, Type1, Type2
FROM `your_project.pokemon_analysis.pokemon_stats`
ORDER BY Attack DESC
LIMIT 10;

-- Average HP by Pokémon Type
SELECT Type1, AVG(HP) AS avg_hp
FROM `your_project.pokemon_analysis.pokemon_stats`
GROUP BY Type1
ORDER BY avg_hp DESC;

-- Legendary Pokémon Count by Generation
SELECT Generation, COUNT(*) AS legendary_count
FROM `your_project.pokemon_analysis.pokemon_stats`
WHERE Legendary = TRUE
GROUP BY Generation
ORDER BY Generation;