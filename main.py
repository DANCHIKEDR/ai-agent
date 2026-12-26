from playwright.sync_api import sync_playwright

track_number = input("Введите трек-номер: ")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto("https://www.cse.ru/mow/track/")

    field = page.get_by_placeholder("Введите номер заказа")

    field.fill(track_number)

    field.press("Enter")
    page.get_by_text("Статус доставки", exact=False).first.wait_for()

    text = page.locator("body").inner_text()

    lines = text.splitlines()

    for index, line in enumerate(lines):
        if line.strip() == "Откуда":
            sender_city = lines[index + 1].strip()
            sender_date = lines[index + 2].strip()

        if line.strip() == "Куда":
            receiver_city = lines[index + 1].strip()
            receiver_date = lines[index + 2].strip()

        if line.strip() == "Статус доставки":
            status = lines[index + 1].strip()
            break

    print("Номер заказа:", track_number)
    print("Город отправления:", sender_city)
    print("Дата отправления:", sender_date)
    print("Город получения:", receiver_city)
    print("Дата получения:", receiver_date)
    print("Статус доставки:", status)

    browser.close()