from src.scraper import fetch_page, parse_price
from src.state_manager import load_state, save_state
from src.notifier import send_email

URL="https://example.com/product"
SELECTOR=".price-tag"

def run_check():
    html = fetch_page(URL)
    price = parse_price(html, SELECTOR)

    state = load_state()
    old_price = state.get("price")

    if old_price != price:
        print("Change detected!")
        send_email(
            "Price Change Alert",
            f"Old: {old_price}\nNew: {price}",
            "you@example.com",
            "you@example.com",
            "password"
        )
        state["price"]=price
        save_state(state)
    else:
        print("No change.")

if __name__ == "__main__":
    run_check()
