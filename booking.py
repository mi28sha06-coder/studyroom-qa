"""Проверки интервала бронирования без обращения к БД."""
from datetime import datetime, time, timedelta

def validate_interval(start: datetime, end: datetime) -> tuple[bool, str]:
    if start.date() != end.date():
        return False, "Бронь должна находиться в пределах одного дня"
    duration = end - start
    if not timedelta(hours=1) <= duration <= timedelta(hours=4):
        return False, "Длительность должна составлять от 1 до 4 часов"
    if start.time() < time(9) or end.time() > time(21):
        return False, "Аудитория доступна с 09:00 до 21:00"
    return True, "Интервал допустим"

def overlaps(start: datetime, end: datetime,
             existing_start: datetime, existing_end: datetime) -> bool:
    """Полуоткрытые интервалы [начало, конец); входные интервалы уже проверены."""
    return start < existing_end and existing_start < end
