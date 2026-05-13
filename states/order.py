from aiogram.fsm.state import State, StatesGroup


class OrderState(StatesGroup):
    entering_name = State()
    entering_address = State()
    entering_phone = State()
