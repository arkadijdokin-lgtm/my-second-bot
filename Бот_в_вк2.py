import json
import os
from random import randrange
from urllib.request import Request, urlopen
import vk_api
from dotenv import load_dotenv
from vk_api import VkEventType, VkLongPoll
from youtubesearchpython import VideosSearch
from pyexpat.errors import messages

load_dotenv()
TOKEN = os.getenv('token_1')
vk_session = vk_api.VkApi(token=TOKEN)
longpoll = VkLongPoll(vk_session)
vk = vk_session.get_api()

def open_pokemon():
    req = Request ('', headers={'User-Agent': 'Mozilla/5.0'})
    response = urlopen(req)
    pokemons = json.load(response.read())['results']
    return pokemons

def find_pokemon(name, pokemones):
    req = Request(pokemon['url'], headers={'User':'Mozilla/5.0'})
    response = urlopen(req)
    desc = json(response.read())
    message = f"Имя:{desc['name']}\nРост:{desc['height']}\nВес:{desc['weight']}"
    return message

def find_video(name):
    link = VideosSearch(event.text, limit=1).result()['result'][0]['link']
    return link

pokemons = open_pokemon()

for event in longpoll.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text:
        vk.messages.send(user_id=event.user_id, message='Привет, готов к работе!', random_id=randrange(1,100000000))
        vk.messages.send(user_id=event.user_id, message='Я разбираюсь в покемонах и умею искать видео через ютуб! Для поиска видео введи слово "ютуб", а затем название видео для поиска ссылки. Для поиска покемона введи слово "покемон" и его название на английском языке', random_id=randrange(1,100000000))
        if event.from_user:
            command = event.text.split()[0].lower
            event.text = event.text[len(command) + 1:]
            if command == 'покемон':
                for pokemon in pokemons:
                    if pokemon['name'] == event.text:
                        message = find_pokemon(event.text, pokemons)
                        vk.messages.send(user_id=event.user_id, message=message, random_id=randrange(1, 10000000000))
                        break
            elif command == 'ютуб':
                link = find_video(event.text)
                vk.messages.send(user_id=event.user_id, message=link, random_id=randrange(1, 10000000000))