import requests
from dotenv import load_dotenv
import os

load_dotenv()  

api_key = os.getenv("MOVIEDB_KEY")

query = "Martin Scorsese"

url = f"https://api.themoviedb.org/3/search/person?api_key={api_key}&query={query}"
res = requests.get(url).json()

for person in res.get("results", []):
    print(person["name"], "-> ID:", person["id"])

'''
Martin Scorsese -> ID: 1032
Matt Farley -> ID: 1209151
'''