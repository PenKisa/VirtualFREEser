import vk_api
from vk_api.keyboard import VkKeyboard, VkKeyboardColor

def keyboard_in_types() :
    kb = VkKeyboard(inline=True)
    kb.add_button("Молочные продукты")
    kb.add_button("Зелень")
    kb.add_button("Мясо")
    kb.add_line()
    kb.add_button("Морепродукты")
    kb.add_button("Хлебобулочные изделия")
    kb.add_button("Остальное")
    return kb.get_keyboard()


def keyboard_in_main() :
    kb = VkKeyboard(inline=True)
    kb.add_button("Вывести всё")
    kb.add_button("Вывести тип")
    kb.add_button("Добавить")
    kb.add_button("Удалить")
    kb.add_line()
    kb.add_button("Изменить")
    kb.add_button("Поделиться своим")
    kb.add_button("Подключиться к чужому")
    return kb.get_keyboard()