import random
from aiogram import Router, F, Bot
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, ReplyKeyboardRemove

from config import ADMIN_ID
from keyboards.inline import CATALOG, share_phone_kb
from states.order import OrderState

router = Router()


@router.callback_query(F.data.startswith("order:"))
async def order_start(call: CallbackQuery, state: FSMContext):
    key = call.data.split(":")[1]
    item = CATALOG.get(key)
    if not item:
        await call.answer("Десерт не найден", show_alert=True)
        return

    await state.update_data(
        item_key=key,
        item_name=item["name"],
        price=item["price"],
    )
    await state.set_state(OrderState.entering_name)
    await call.message.answer(
        f"✨ Прекрасный выбор — <b>{item['name']}</b>!\n\n"
        "Как вас зовут? 🌸",
        parse_mode="HTML",
    )
    await call.answer()


@router.message(OrderState.entering_name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text.strip())
    await state.set_state(OrderState.entering_address)
    await message.answer("📍 Укажите, пожалуйста, адрес доставки:")


@router.message(OrderState.entering_address)
async def process_address(message: Message, state: FSMContext):
    await state.update_data(address=message.text.strip())
    await state.set_state(OrderState.entering_phone)
    await message.answer(
        "📞 И ваш номер телефона, чтобы менеджер мог связаться:",
        reply_markup=share_phone_kb(),
    )


@router.message(OrderState.entering_phone, F.contact)
async def process_phone_contact(message: Message, state: FSMContext, bot: Bot):
    await _finalize(message, state, bot, message.contact.phone_number)


@router.message(OrderState.entering_phone, F.text)
async def process_phone_text(message: Message, state: FSMContext, bot: Bot):
    await _finalize(message, state, bot, message.text.strip())


async def _finalize(message: Message, state: FSMContext, bot: Bot, phone: str):
    data = await state.get_data()
    await state.clear()

    order_id = random.randint(1_000_000, 9_999_999)

    await message.answer(
        f"✨ Ваш заказ <b>#{order_id}</b> успешно принят!\n\n"
        "Наши менеджеры свяжутся с Вами в ближайшее время.\n\n"
        "Спасибо, что выбрали нас! 🌸",
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="HTML",
    )

    admin_text = (
        f"🔔 <b>Новый заказ #{order_id}</b>\n\n"
        f"🍰 Товар: {data.get('item_name', '—')}\n"
        f"💰 Сумма: {data.get('price', '—')} ₽\n\n"
        f"👤 Имя: {data.get('name', '—')}\n"
        f"📍 Адрес: {data.get('address', '—')}\n"
        f"📞 Телефон: {phone}\n\n"
        f"🆔 Telegram ID: {message.from_user.id}"
    )
    try:
        await bot.send_message(ADMIN_ID, admin_text, parse_mode="HTML")
    except Exception:
        pass
