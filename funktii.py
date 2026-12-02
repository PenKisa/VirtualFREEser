from vk_api.longpoll import VkLongPoll, VkEventType, Event
from Baza_Dannix import *
from keyboards import * 



def tipi(event : Event, zaprs, user_states, vk) :
    user_kod = baza.read("айди", event.user_id)
    productis = gruppa.read("код", user_kod[1])
    if zaprs == "молочные продукты" :
        for a in productis[1] :
            if a.type == "молочные продукты" :
                vk.messages.send(
                    user_id = event.user_id,
                    message = a,
                    random_id = 0
                )
        user_states[event.user_id] = "Готово"
    elif zaprs == "зелень" :
        for a in productis[1] :
            if a.type == "зелень" :
                vk.messages.send(
                    user_id = event.user_id,
                    message = a,
                    random_id = 0
                )
        user_states[event.user_id] = "Готово"
    elif zaprs == "мясо" :
        for a in productis[1] :
            if a.type == "мясо" :
                vk.messages.send(
                    user_id = event.user_id,
                    message = a,
                    random_id = 0
                )
        user_states[event.user_id] = "Готово"
    elif zaprs == "морепродукты" :
        for a in productis[1] :
            if a.type == "морепродукты" :
                vk.messages.send(
                    user_id = event.user_id,
                    message = a,
                    random_id = 0
                )
        user_states[event.user_id] = "Готово"
    elif zaprs == "хлебобулочные изделия" :
        for a in productis[1] :
            if a.type == "хлебобулочные изделия" :
                vk.messages.send(
                    user_id = event.user_id,
                    message = a,
                    random_id = 0
                )
        user_states[event.user_id] = "Готово"
    elif zaprs == "остальное" :
        for a in productis[1] :
            if a.type == "остальное" :
                vk.messages.send(
                    user_id = event.user_id,
                    message = a,
                    random_id = 0
                )
        user_states[event.user_id] = "Готово"


def sozdanie(event : Event, user_product) :
    dict_product = user_product[event.user_id]
    procitan = baza.read("айди", event.user_id)
    producta = gruppa.read("код", procitan[1])
    producta[1].append(Product(name = dict_product["name"], srok = dict_product["date"], type = dict_product["type"], kol_vo = dict_product["kol-vo"]))
    update_frezzer(producta[0], producta[1])

def ydalenie(event : Event, zaprs, vk) :
    reading = baza.read("айди", event.user_id)
    prodici = gruppa.read("код", reading[1])
    for i in range(0, len(prodici[1])) :
        if prodici[1][i].name == zaprs :
            vk.messages.send(
                user_id = event.user_id,
                message = f"{prodici[1][i].name} успешно удалён",
                random_id = 0
            )
            del prodici[1][i]
            update_frezzer(prodici[0] ,prodici[1])
            return
    vk.messages.send(
        user_id = event.user_id,
        message = "Не удалось найти продукт",
        random_id = 0
    )


def izmenenie(event : Event, vk, user_izmenenie, zaprs) :
    chitanie = baza.read("айди", event.user_id)
    productora = gruppa.read("код", chitanie[1])
    for i in range(0, len(productora[1])) :
        if productora[1][i].name == user_izmenenie.get(event.user_id)["name"] :
            productora[1][i].kol_vo = zaprs
            vk.messages.send(
                user_id = event.user_id,
                message = f"Количество {productora[1][i].name} успешно изменено",
                random_id = 0
            )
            update_frezzer(productora[0], productora[1])
            return
    vk.messages.send(
        user_id = event.user_id,
        message = "Не удалось найти продукт",
        random_id = 0
    )


def kod(event : Event, zaprs, vk) :
    chtenie = gruppa.read_all()
    for i in chtenie :
        if str(i[0]) == str(zaprs) :
            vk.messages.send(
                user_id = event.user_id,
                message = "Холодильник успешно найден",
                random_id = 0
            )
            update_kod(str(zaprs), event.user_id)
            return
    vk.messages.send(
        user_id = event.user_id,
        message = "Не удалось найти холодильник((",
        random_id = 0
    )