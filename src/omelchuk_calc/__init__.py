"""Расчётные функции для обработки полевых измерений. Все аргументы — в указанных единицах."""
from math import isfinite, sqrt


def _number(value, name):
    if isinstance(value, bool) or not isinstance(value, (float, int)):
        raise TypeError(f"{name}: требуется число")
    if not isfinite(value):
        raise ValueError(f"{name}: требуется конечное значение")
    return value


def _positive(value, name):
    if _number(value, name) <= 0:
        raise ValueError(f"{name}: требуется положительное значение")
    return value


def airflow_m3h(area_m2, mean_velocity_ms):
    """Объёмный расход в м³/ч. Скорость — средняя по площади, знак сохраняется."""
    return 3600 * _positive(area_m2, "area_m2") * _number(mean_velocity_ms, "mean_velocity_ms")


def pitot_velocity_ms(dynamic_pa, density_kg_m3, velocity_coefficient=1.0):
    """Модуль скорости по динамическому давлению. Коэффициент скорости стоит перед корнем."""
    if _number(dynamic_pa, "dynamic_pa") < 0:
        raise ValueError("Динамическое давление должно быть неотрицательным")
    return _positive(velocity_coefficient, "velocity_coefficient") * sqrt(
        2 * dynamic_pa / _positive(density_kg_m3, "density_kg_m3")
    )


def pipe_gradient_permille(upstream_m, downstream_m, horizontal_length_m):
    """Уклон лотка в промилле, положительный при падении по направлению потока."""
    fall = _number(upstream_m, "upstream_m") - _number(downstream_m, "downstream_m")
    return 1000 * fall / _positive(horizontal_length_m, "horizontal_length_m")


def linear_signal_value(current_ma, lower_value, upper_value):
    """Пересчёт линейного сигнала 4…20 мА. Обратная шкала поддерживается."""
    if not 4 <= _number(current_ma, "current_ma") <= 20:
        raise ValueError("Ток за пределами рабочего диапазона 4…20 мА")
    low = _number(lower_value, "lower_value")
    high = _number(upper_value, "upper_value")
    if high == low:
        raise ValueError("Пределы шкалы совпадают")
    return low + (current_ma-4) * (high-low) / 16


def deviation_mm(actual_m, design_m):
    """Знаковое отклонение координаты или отметки от проекта, мм."""
    return 1000 * (_number(actual_m, "actual_m") - _number(design_m, "design_m"))
