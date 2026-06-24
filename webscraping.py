import requests as r
from bs4 import BeautifulSoup as bs

url = "https://pokemondb.net/pokedex/all"

page = r.get(url)

soup = bs(page.text, "html.parser")

print (soup.title.text)

