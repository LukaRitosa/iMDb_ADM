import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()  

api_key = os.getenv("MOVIEDB_KEY")

person_id = 1032  

url = f"https://api.themoviedb.org/3/person/{person_id}/movie_credits?api_key={api_key}"

res = requests.get(url).json()

movies = []
for m in res['crew']:
    if m['job'] == 'Director' and m.get('vote_average',0) >= 7.2:
        movies.append({
            "title": m['title'],
            "year": m['release_date'][:4] if m.get('release_date') else ""
        })

output = ", ".join(json.dumps(m) for m in movies)
print(output)

'''
{"title": "Casino", "year": "1995"}, {"title": "The Departed", "year": "2006"}, {"title": "Cape Fear", "year": "1991"}, {"title": "Raging Bull", "year": "1980"}, {"title": "GoodFellas", "year": "1990"}, {"title": "The Aviator", "year": "2004"}, {"title": "After Hours", "year": "1985"}, {"title": "Gangs of New York", "year": "2002"}, {"title": "The Last Temptation of Christ", "year": "1988"}, {"title": "The Key to Reserva", "year": "2007"}, {"title": "Shutter Island", "year": "2010"}, {"title": "The Last Waltz", "year": "1978"}, {"title": "No Direction Home: Bob Dylan", "year": "2005"}, {"title": "My Voyage to Italy", "year": "1999"}, {"title": "The Wolf of Wall Street", "year": "2013"}, {"title": "The Irishman", "year": "2019"}, {"title": "Killers of the Flower Moon", "year": "2023"}, {"title": "Michael Jackson Video Greatest Hits: HIStory", "year": "1995"}, {"title": "Feel Like Going Home", "year": "2003"}, {"title": "The King of Comedy", "year": "1982"}, {"title": "Martin Scorsese's Quarantine Short Film", "year": "2020"}, {"title": "Taxi Driver", "year": "1976"}
'''