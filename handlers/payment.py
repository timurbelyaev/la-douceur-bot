from aiogram import Router, F, Bot
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery, Message,
    LabeledPrice, PreCheckoutQuery,
)
from config import PAYMENT_TOKEN, ADMIN_ID
from states.order import OrderState

router = Router()


@router.callback_query(F.data == "pay", OrderState.confirming)
async def send_invoice(call: CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()

    if not PAYMENT_TOKEN:
        await call.message.answer(
            "⚠️ Платёжный провайдер пока не подключён.\n"
            "Наш менеджер свяжется с вами для оплаты! 🌸"
        )
        await call.answer()
        return

    await bot.send_invoice(
        chat_id=call.from_user.id,
        title=data["item_name"],
        description=(
            f"Заказ из кондитерской La Douceur ✨\n"
            f"Доставка: {data['delivery_time']}"
        ),
        payload=f"order_{call.from_user.id}",
        provider_token=PAYMENT_TOKEN,
        currency="RUB",
        prices=[LabeledPrice(label=data["item_name"], amount=data["price"] * 100)],
        start_parameter="ladouceur_order",
        photo_url=None,
        need_name=False,
        need_phone_number=False,
        need_email=False,
        need_shipping_address=False,
    )
    await call.answer()


@router.pre_checkout_query()
async def pre_checkout(query: PreCheckoutQuery):
    await query.answer(ok=True)


@router.message(F.successful_payment)
async def successful_payment(message: Message, state: FSMContext, bot: Bot):
    data = await state.get_data()
    await state.clear()

    await message.answer(
        "🎉 <b>Merci beaucoup!</b> Оплата прошла успешно!\n\n"
        "Наши пекари уже приступают к приготовлению вашего десерта 🍰✨\n\n"
        f"Ждите доставку: <b>{data.get('delivery_time', '—')}</b>\n\n"
        "С любовью, <b>La Douceur</b> 🌸",
        parse_mode="HTML",
    )

    card_text = data.get("card_text", "—")
    admin_text = (
        "🔔 <b>Новый заказ — La Douceur</b>\n\n"
        f"🍰 Товар: {data.get('item_name', '—')}\n"
        f"💰 Сумма: {data.get('price', '—')} ₽\n\n"
        f"👤 Имя: {data.get('name', '—')}\n"
        f"📞 Телефон: {data.get('phone', '—')}\n"
        f"📍 Адрес: {data.get('address', '—')}\n"
        f"⏰ Время доставки: {data.get('delivery_time', '—')}\n"
        f"💌 Открытка: {card_text}\n\n"
        f"🆔 Telegram ID: {message.from_user.id}"
    )
    await bot.send_message(ADMIN_ID, admin_text, parse_mode="HTML")
