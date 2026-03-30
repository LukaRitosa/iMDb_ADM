import pandas as pd

df = pd.read_csv("movies_actors.csv")

invalid_movies = [
    'The Key to Reserva', 
    'Michael Jackson Video Greatest Hits: HIStory', 
    'The Last Waltz', 
    'My Voyage to Italy'
]

df_filtered = df[~df['title'].isin(invalid_movies)]

df_filtered.to_csv("movies_actors_filtered.csv", index=False)

print("Novi CSV napravljen sa samo validnim igranim filmovima Martina Scorsesea!")