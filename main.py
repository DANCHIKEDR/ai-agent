from validators import validate_track_number
from tracking import get_tracking_status

track_number = input("Введите трек-номер: ").strip()

if not validate_track_number(track_number):
    print("Ошибка: некорректный трек-номер.")
    exit()
result = get_tracking_status(track_number)

if result is None:
    print("Не удалось получить статус. Проверьте номер или повторите позже.")
    exit()
print("Номер заказа:", result["track_number"])
print("Город отправления:", result["sender_city"])
print("Дата отправления:", result["sender_date"])
print("Город получения:", result["receiver_city"])
print("Дата получения:", result["receiver_date"])
print("Статус доставки:", result["status"])