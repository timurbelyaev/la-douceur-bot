from pathlib import Path
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

IMAGES_DIR = Path(__file__).resolve().parent.parent / "images"

CATALOG = {
    "cake": {
        "name": "🍰 Мини-торт",
        "price": 2300,
        "description": (
            "Воздушный мини-торт с нежным муссом и сезонными ягодами. "
            "Создан с любовью в лучших традициях французского прованса. ✨"
        ),
        "photo": "cake.jpg",
    },
    "eclair": {
        "name": "🧁 Эклеры",
        "price": 1600,
        "description": (
            "Хрустящее заварное тесто и шёлковый крем — классика, "
            "которую обожает вся Франция. 🌸"
        ),
        "photo": "eclair.jpg",
    },
    "strawberry": {
        "name": "🍓 Клубника в шоколаде",
        "price": 2100,
        "description": (
            "Спелая клубника в бельгийском шоколаде — маленькое "
            "удовольствие, которое тает на языке. ✨"
        ),
        "photo": "strawberry.jpg",
    },
}


def get_photo_path(item_key: str) -> Path | None:
    photo_name = CATALOG.get(item_key, {}).get("photo")
    if not photo_name:
        return None
    path = IMAGES_DIR / photo_name
    return path if path.exists() else None


def start_nav_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🍰 Витрина", callback_data="nav:menu")],
        [InlineKeyboardButton(text="📞 Контакты", callback_data="nav:contacts")],
        [InlineKeyboardButton(text="📍 Адрес", callback_data="nav:address")],
    ])


def main_menu_kb() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(
            text=f"{item['name']} — {item['price']} ₽",
            callback_data=f"show:{key}"
        )]
        for key, item in CATALOG.items()
    ]
    buttons.append([InlineKeyboardButton(text="⬅️ Назад", callback_data="nav:start")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def back_to_start_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="nav:start")],
    ])


def address_kb(map_url: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🗺 Открыть на карте", url=map_url)],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="nav:start")],
    ])


def order_item_kb(item_key: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Заказать", callback_data=f"order:{item_key}")],
        [InlineKeyboardButton(text="⬅️ К витрине", callback_data="nav:menu")],
    ])


def confirm_order_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💳 Перейти к оплате", callback_data="pay")],
        [InlineKeyboardButton(text="❌ Отменить заказ", callback_data="cancel")],
    ])


def skip_card_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⏭ Пропустить", callback_data="skip_card")],
    ])


def share_phone_kb():
    from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="📱 Поделиться номером", request_contact=True)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )
