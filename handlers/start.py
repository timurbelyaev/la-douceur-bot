from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.exceptions import TelegramBadRequest
from keyboards.inline import (
    main_menu_kb, start_nav_kb, order_item_kb,
    back_to_start_kb, address_kb,
    CATALOG, get_photo_path,
)

router = Router()

WELCOME_TEXT = (
    "🌸 <b>Bonjour!</b> Добро пожаловать в уютную кондитерскую <b>La Douceur</b>...\n\n"
    "Здесь каждый десерт — маленькое произведение искусства, "
    "созданное с любовью и щепоткой французского шарма. ✨\n\n"
    "Выберите, что вас интересует 🍰"
)

CONTACTS_TEXT = (
    "📞 <b>Связаться с нами</b>\n\n"
    "Телефон: <a href=\"tel:+79197223122\">+7 (919) 722-31-22</a>\n\n"
    "Будем рады вашему звонку! 🌸"
)

ADDRESS_LAT = 55.768081
ADDRESS_LON = 37.632655
MAP_URL = f"https://yandex.ru/maps/?pt={ADDRESS_LON},{ADDRESS_LAT}&z=17&l=map"

ADDRESS_TEXT = (
    "📍 <b>Наша кондитерская</b>\n\n"
    "Москва, Луков переулок, 2с1\n"
    f"Координаты: <code>{ADDRESS_LAT}, {ADDRESS_LON}</code>\n\n"
    "Ждём вас с распростёртыми объятиями! ✨"
)

MENU_TEXT = (
    "🍰 <b>Витрина La Douceur</b>\n\n"
    "Выберите десерт вашей мечты ✨"
)


async def _safe_edit(call: CallbackQuery, text: str, reply_markup):
    try:
        await call.message.edit_text(
            text, reply_markup=reply_markup,
            parse_mode="HTML", disable_web_page_preview=True,
        )
    except TelegramBadRequest:
        # Сообщение содержит фото или подпись — редактировать как текст нельзя.
        # Удаляем старое и шлём новое.
        try:
            await call.message.delete()
        except TelegramBadRequest:
            pass
        await call.message.answer(
            text, reply_markup=reply_markup,
            parse_mode="HTML", disable_web_page_preview=True,
        )


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(WELCOME_TEXT, reply_markup=start_nav_kb(), parse_mode="HTML")


@router.message(Command("menu"))
async def cmd_menu(message: Message):
    await message.answer(MENU_TEXT, reply_markup=main_menu_kb(), parse_mode="HTML")


@router.callback_query(F.data == "nav:start")
async def cb_back_start(call: CallbackQuery):
    await _safe_edit(call, WELCOME_TEXT, start_nav_kb())
    await call.answer()


@router.callback_query(F.data == "nav:menu")
async def cb_menu(call: CallbackQuery):
    await _safe_edit(call, MENU_TEXT, main_menu_kb())
    await call.answer()


@router.callback_query(F.data == "nav:contacts")
async def cb_contacts(call: CallbackQuery):
    await _safe_edit(call, CONTACTS_TEXT, back_to_start_kb())
    await call.answer()


@router.callback_query(F.data == "nav:address")
async def cb_address(call: CallbackQuery):
    await _safe_edit(call, ADDRESS_TEXT, address_kb(MAP_URL))
    await call.answer()


@router.callback_query(F.data.startswith("show:"))
async def cb_show_item(call: CallbackQuery):
    key = call.data.split(":")[1]
    item = CATALOG.get(key)
    if not item:
        await call.answer("Десерт не найден", show_alert=True)
        return

    caption = (
        f"<b>{item['name']}</b>\n\n"
        f"{item['description']}\n\n"
        f"💰 Цена: <b>{item['price']} ₽</b>"
    )
    photo_path = get_photo_path(key)
    kb = order_item_kb(key)

    # Фото нельзя добавить через edit_text — удаляем старое и шлём новое сообщение.
    try:
        await call.message.delete()
    except TelegramBadRequest:
        pass

    if photo_path:
        await call.message.answer_photo(
            photo=FSInputFile(str(photo_path)),
            caption=caption,
            reply_markup=kb,
            parse_mode="HTML",
        )
    else:
        await call.message.answer(caption, reply_markup=kb, parse_mode="HTML")
    await call.answer()
