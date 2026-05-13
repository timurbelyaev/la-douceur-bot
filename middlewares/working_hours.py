from typing import Any, Awaitable, Callable
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery
import pytz
from datetime import datetime

MOSCOW_TZ = pytz.timezone("Europe/Moscow")
WORK_START = 9
WORK_END = 18

OFF_HOURS_TEXT = (
    "🌙 Наши пекари уже видят сны о круассанах...\n\n"
    "Но мы обязательно ответим вам утром!\n\n"
    "Режим работы: с 09:00 до 18:00 по московскому времени ✨"
)


def is_working_hours() -> bool:
    now = datetime.now(MOSCOW_TZ)
    return WORK_START <= now.hour < WORK_END


class WorkingHoursMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        if is_working_hours():
            return await handler(event, data)

        # В нерабочее время разрешена только навигация по витрине/контактам/адресу.
        ALWAYS_ALLOWED_COMMANDS = ("/start", "/menu")
        ALWAYS_ALLOWED_CALLBACK_PREFIXES = ("nav:", "show:")

        if isinstance(event, Message):
            if event.text and event.text.startswith(ALWAYS_ALLOWED_COMMANDS):
                return await handler(event, data)
            await event.answer(OFF_HOURS_TEXT)
            return

        if isinstance(event, CallbackQuery):
            if (event.data or "").startswith(ALWAYS_ALLOWED_CALLBACK_PREFIXES):
                return await handler(event, data)
            await event.message.answer(OFF_HOURS_TEXT)
            await event.answer()
            return

        return await handler(event, data)
