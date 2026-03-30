import requests
import csv
from dotenv import load_dotenv
import os

load_dotenv()  

api_key = os.getenv("OMDB_KEY")


movies = [
    {"title": "Casino", "year": "1995"}, {"title": "The Departed", "year": "2006"}, {"title": "Cape Fear", "year": "1991"}, {"title": "Raging Bull", "year": "1980"}, {"title": "GoodFellas", "year": "1990"}, {"title": "The Aviator", "year": "2004"}, {"title": "After Hours", "year": "1985"}, {"title": "Gangs of New York", "year": "2002"}, {"title": "The Last Temptation of Christ", "year": "1988"}, {"title": "The Key to Reserva", "year": "2007"}, {"title": "Shutter Island", "year": "2010"}, {"title": "The Last Waltz", "year": "1978"}, {"title": "No Direction Home: Bob Dylan", "year": "2005"}, {"title": "My Voyage to Italy", "year": "1999"}, {"title": "The Wolf of Wall Street", "year": "2013"}, {"title": "The Irishman", "year": "2019"}, {"title": "Killers of the Flower Moon", "year": "2023"}, {"title": "Michael Jackson Video Greatest Hits: HIStory", "year": "1995"}, {"title": "Feel Like Going Home", "year": "2003"}, {"title": "The King of Comedy", "year": "1982"}, {"title": "Martin Scorsese's Quarantine Short Film", "year": "2020"}, {"title": "Taxi Driver", "year": "1976"}
]



with open("movies_actors.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    
    writer.writerow(["title", "actor"])
    
    for movie in movies:
        res = requests.get(
            f"http://www.omdbapi.com/?t={movie['title']}&y={movie['year']}&apikey={api_key}"
        ).json()
        
        if res.get("Response") == "True":
            rating = float(res.get("imdbRating", 0))
            if rating >= 7.5:
                actors = res["Actors"].split(", ")
                
                for actor in actors:
                    print(movie["title"], actor)
                    writer.writerow([movie["title"], actor])
        else:
            print("ERROR:", movie["title"], res.get("Error"))

print("CSV napravljen!")