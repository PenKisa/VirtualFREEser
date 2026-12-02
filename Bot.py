import vk_api
from vk_api.longpoll import VkLongPoll, VkEventType, Event
from Baza_Dannix import *
from keyboards import *
from funktii import *
import uuid

def zapros(event : Event) :
    if event.type == VkEventType.MESSAGE_NEW and event.to_me :
        zaprs: str = event.text.lower()
        if zaprs == "вывести всё" :
            vivod = baza.read("айди", event.user_id)
            producti = gruppa.read("код", vivod[1])
            for prod in producti[1] :
                vk.messages.send(
                    user_id = event.user_id,
                    message = prod,
                    random_id = 0
                )
            user_states[event.user_id] = "Написал"
        elif zaprs == "поделиться своим" :
            read = baza.read("айди", event.user_id)
            vk.messages.send(
                user_id = event.user_id,
                message = read[1],
                random_id = 0
            )
        elif zaprs == "подключиться к чужому" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Прекрасно! Жду пароль от другого холодильника",
                random_id = 0
            )
            user_states[event.user_id] = "Жду код"
        elif user_states.get(event.user_id) == "Жду код" :
            kod(event=event, zaprs=zaprs, vk=vk)
            user_states[event.user_id] = "Закончил код"
        elif zaprs == "удалить" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Прекрасно! Напишите имя продукта, который хотите удалить",
                random_id = 0
            )
            user_states[event.user_id] = "Процесс удаления"
        elif user_states.get(event.user_id) == "Процесс удаления" :
            ydalenie(event=event, zaprs=zaprs, vk=vk)
            user_states[event.user_id] = "Очистился"
        elif zaprs == "начать" or zaprs == "/start" :
            if is_new_user(user_id= event.user_id) :
                add_user(user_id=event.user_id,user_uuid=uuid.uuid4())
            vk.messages.send(
                user_id = event.user_id,
                message = "Привет! Добро пожаловать в бота Виртуальный холодильник",
                random_id = 0,
                keyboard = keyboard_in_main()
            )

        elif zaprs == "изменить" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Замечательно! Напишите имя продукта, который хотите изменить",
                random_id = 0
            )
            user_states[event.user_id] = "Ждёт названия для изменения"
            user_izmenenie[event.user_id] = {"name" : None}
        elif user_states.get(event.user_id) == "Ждёт названия для изменения" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Теперь напишите новое количество",
                random_id = 0
            )
            user_states[event.user_id] = "Ждёт кол-во для изменения"
            user_izmenenie[event.user_id] = {"name" : zaprs}
        elif user_states.get(event.user_id) == "Ждёт кол-во для изменения" :
            izmenenie(event=event, vk=vk, user_izmenenie=user_izmenenie, zaprs=zaprs)
            user_states[event.user_id] = "Закончил код"
        elif zaprs == f"вывести тип" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Прекрасно! Выберете тип продукта, который хотите просмотреть",
                random_id = 0,
                keyboard = keyboard_in_types()
            )
            user_states[event.user_id] = "Ждёт тип для списков"
        elif user_states.get(event.user_id) == "Ждёт тип для списков" :
            tipi(event = event, zaprs = zaprs, user_states = user_states, vk=vk)
        elif zaprs == "добавить" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Отлично! Теперь напишите название продукта",
                random_id = 0
            )
            user_states[event.user_id] = "Ждёт название"
            user_product[event.user_id] = {"name" : None, "date" : None, "type" : None, "kol-vo" : None}
        elif user_states.get(event.user_id) == "Ждёт название" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Теперь напишите срок годности",
                random_id = 0
            )
            user_product[event.user_id]["name"] = zaprs
            user_states[event.user_id] = "Ждёт срок годности"
        elif user_states.get(event.user_id) == "Ждёт срок годности" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Отлично! Теперь выберете тип продукта",
                random_id = 0,
                keyboard = keyboard_in_types()
            )
            user_product[event.user_id]["date"] = zaprs
            user_states[event.user_id] = "Ждёт тип"
        elif user_states.get(event.user_id) == "Ждёт тип" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Отлично! Теперь напишите текущее количество продукта",
                random_id = 0
            )
            user_product[event.user_id]["type"] = zaprs
            user_states[event.user_id] = "Ждёт кол-во"
        elif user_states.get(event.user_id) == "Ждёт кол-во" :
            vk.messages.send(
                user_id = event.user_id,
                message = "Мы завершили создание продукта, теперь он добавлен в ваш виртуальный холодильник",
                random_id = 0
            )
            user_product[event.user_id]["kol-vo"] = zaprs
            user_states[event.user_id] = "Отслужил"
            sozdanie(event=event, user_product=user_product)
        if user_states.get(event.user_id) == "Отслужил" or user_states.get(event.user_id) == "Готово" or user_states.get(event.user_id) == "Написал" or user_states.get(event.user_id) == "Очистился" or user_states.get(event.user_id) == "Закончил код" :
            user_states[event.user_id] = "завершение"
            vk.messages.send(
                user_id = event.user_id,
                message = "выберите следующее действие:",
                random_id = 0,
                keyboard = keyboard_in_main()
            )
                


token = "vk1.a.rwJRnpcvgnLdkGMNvbmWuojYXt0epOciaX4aYqAg9hgsbjHuydRGRdpN4brgdcE4clyqC7K7-a7K07zgYt4897kiyx1f81rmLf-aOy8dD1BmXZoAxfirQU8aRAIrPYOKUtNXkx5m1erJOHDL22MU2gxxrv-LuSRU-I8xPtch31ikcomwn23XpyTxuQzPeBKrMCkhPDNxWpfQJJzCdPEz7Q"
vk_session = vk_api.VkApi(token=token)
vk = vk_session.get_api()
longpool = VkLongPoll(vk_session)

print("Приступил к работе")

user_states = {}
user_product = {}
user_izmenenie = {}
for event in longpool.listen() :
    zapros(event=event)