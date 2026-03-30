import pandas as pd

# df = pd.read_csv("movies_actors.csv")
df = pd.read_csv("movies_actors_filtered.csv")

# broj duplikata
print(df.duplicated().sum())

# koji su duplikati
print(df[df.duplicated()])

# count po title + actor
print(df.shape)

num_actors = df["actor"].nunique()
print("Broj glumaca:", num_actors)


num_movies = df["title"].nunique()
print("Broj filmova:", num_movies)


unique_titles = df["title"].unique()
print(unique_titles)

'''
'Casino',
'The Departed',
'Raging Bull',
'GoodFellas',
'The Aviator',
'After Hours',
'Gangs of New York',
'The Last Temptation of Christ',
'The Key to Reserva',
'Shutter Island',
'The Last Waltz',
'My Voyage to Italy',
'The Wolf of Wall Street',
'The Irishman',
'Killers of the Flower Moon',
'Michael Jackson Video Greatest Hits: HIStory',
'The King of Comedy',
'Taxi Driver'
'''


'''
The Key to Reserva- reklama/kratki film
Michael Jackson Video Greatest Hits: HIStory- glazbeni video
The Last Waltz- dokumentarac
My Voyage to Italy- dokumentarac
'''