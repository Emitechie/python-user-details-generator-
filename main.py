import requests

def gen_user():
    url = "https://randomuser.me/api/"
    data = requests.get(url)
    success = data.json()
    spec = f"frist name: {success["results"][0]["name"]["first"]}\nLast name: {success["results"][0]["name"]["last"]}\nEmail: {success["results"][0]["email"]}\nCountry: {success["results"][0]["location"]["country"]}"
    print(spec)

def run():
    print("Random User Generation")
    gen_user()

run()