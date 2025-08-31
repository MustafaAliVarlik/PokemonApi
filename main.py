from tkinter import *
import requests

window = Tk()
window.title("PokeDEx")
window.minsize(width=350,height=375)

enter_poke = Label(text="Enter Your Pokemon")
enter_poke.pack(pady=5)

names_pokemon = Entry()
names_pokemon.pack(pady=10)

def on_click_search():
    pokemon_name = names_pokemon.get().lower()
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        sprite_url = data["sprites"]["front_default"]
        lbl = Label(text=fr"{sprite_url}", fg="blue", cursor="hand2")
        lbl.pack()

    else:
        print("Pokemon not found!")

pokemon_button = Button(text="Search Pokemon",command=on_click_search)
pokemon_button.pack(pady=5)

window.mainloop()