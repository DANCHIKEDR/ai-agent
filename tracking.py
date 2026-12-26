from playwright.sync_api import sync_playwright, TimeoutError


def get_tracking_status(track_number: str) -> dict | None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.cse.ru/mow/track/")

        field = page.get_by_placeholder("Введите номер заказа")

        field.fill(track_number)

        field.press("Enter")
        try:
            page.get_by_text(
                "Статус доставки",
                exact=False
            ).first.wait_for(timeout=10000)

        except TimeoutError:
            browser.close()
            return None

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


        browser.close()
    return {
        "track_number": track_number,
        "sender_city": sender_city,
        "sender_date": sender_date,
        "receiver_city": receiver_city,
        "receiver_date": receiver_date,
        "status": status
    }