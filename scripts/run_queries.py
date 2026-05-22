from google.cloud import bigquery
import pandas as pd

# Initialize client
client = bigquery.Client()

# Queries
queries = {
    "top_attack": """
        SELECT Name, Attack, Type1, Type2
        FROM `your_project.pokemon_analysis.pokemon_stats`
        ORDER BY Attack DESC
        LIMIT 10
    """,
    "avg_hp": """
        SELECT Type1, AVG(HP) AS avg_hp
        FROM `your_project.pokemon_analysis.pokemon_stats`
        GROUP BY Type1
        ORDER BY avg_hp DESC
    """,
    "legendary_count": """
        SELECT Generation, COUNT(*) AS legendary_count
        FROM `your_project.pokemon_analysis.pokemon_stats`
        WHERE Legendary = TRUE
        GROUP BY Generation
        ORDER BY Generation
    """
}

# Run queries and save results
for name, query in queries.items():
    df = client.query(query).to_dataframe()
    df.to_csv(f"../results/{name}.csv", index=False)
    print(f"Saved results/{name}.csv")