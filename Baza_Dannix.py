import s_taper
from s_taper.consts import *

class Product :
    def __init__(self, name, srok, type, kol_vo):
        self.name:str = name
        self.srok:str = srok
        self.type:str = type
        self.kol_vo:str = kol_vo
    def __str__(self):
        stroka = f"Название:{self.name},\nСрок годности:{self.srok},\nтип:{self.type},\nкол-во:{self.kol_vo}"
        return stroka

scheme = {
    "айди" : INT + KEY,
    "код" : TEXT
}
scheme2 = {
    "код" : TEXT + KEY,
    "список" : TEXT
}


baza = s_taper.Taper("Baza_dannix", "data.db").create_table(scheme)
gruppa = s_taper.Taper("Baza_grupp", "data.db").create_table(scheme2)
def add_user(user_id,user_uuid) :
    baza.write([user_id, str(user_uuid)])
    update_frezzer(str(user_uuid), [])

def update_frezzer(uuid, producti) :
    gruppa.write([str(uuid), producti])

def update_kod(uuid, user_id) :
    baza.write([user_id, str(uuid)])

def is_new_user(user_id: int):
    all_data = baza.read_all()
    for i in all_data:
        if i[0] == user_id:
            return False
    return True

