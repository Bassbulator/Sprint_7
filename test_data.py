# Файл с тестовыми данными для создания заказа

BASE_ORDER_DATA = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2020-06-06",
    "comment": "Saske, come back to Konoha",
}

# Один цвет: BLACK или GREY
ORDER_ONE_COLOR_PAYLOADS = [
    {**BASE_ORDER_DATA, "color": ["BLACK"]},
    {**BASE_ORDER_DATA, "color": ["GREY"]},
]
ORDER_ONE_COLOR_IDS = ["color_black", "color_grey"]

# Оба цвета
ORDER_BOTH_COLORS_PAYLOAD = {**BASE_ORDER_DATA, "color": ["BLACK", "GREY"]}

# Без цвета (пустой массив)
ORDER_NO_COLOR_PAYLOAD = {**BASE_ORDER_DATA, "color": []}
