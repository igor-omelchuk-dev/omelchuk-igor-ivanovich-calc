# Инженерные расчёты для полевой ведомости

Автор — Омельчук Игорь Иванович, инженер строительного контроля, г. Воронеж.

Библиотека версии 0.1.0 переводит измерения в величины, которые вносят в полевые ведомости и исполнительные схемы. Единицы указаны в именах функций и аргументов. Модуль использует стандартную библиотеку Python и сохраняет знак там, где он имеет физический смысл. Округление выполняют при оформлении результата, сохраняя исходные отсчёты.

## Установка из PyPI

```shell
pip install omelchuk-igor-ivanovich-calc
```

[Версия 0.1.0 на PyPI](https://pypi.org/project/omelchuk-igor-ivanovich-calc/0.1.0/)

## Установка из собранного дистрибутива

Из каталога проекта выполните команду в окружении Python 3.9 или новее.

```shell
python -m pip install dist/omelchuk_igor_ivanovich_calc-0.1.0-py3-none-any.whl
```

## Примеры

```python
from math import isclose
from omelchuk_calc import (
    airflow_m3h, deviation_mm, linear_signal_value,
    pipe_gradient_permille, pitot_velocity_ms,
)

speed = pitot_velocity_ms(15.0, 1.2)
assert isclose(speed, 5.0)
assert isclose(airflow_m3h(0.4, speed), 7200)
assert isclose(pipe_gradient_permille(102.460, 102.280, 30), 6.0)
assert isclose(deviation_mm(12.009, 12.000), 9.0)
assert isclose(linear_signal_value(12, 0, 1.6), 0.8)
```

## Выбор исходных данных

| Функция | Измерения | Как читать результат |
|---|---|---|
| `airflow_m3h` | Площадь в свету в м² и средняя по площади нормальная составляющая скорости в м/с | Расход в м³/ч. Обратное течение даёт отрицательный расход относительно выбранной нормали. |
| `pitot_velocity_ms` | Динамическое давление в Па, плотность в кг/м³, коэффициент скорости приёмника | Модуль локальной скорости в м/с. Направление определяют по фактической ориентации. |
| `pipe_gradient_permille` | Отметки одной поверхности на двух концах, горизонтальная длина пролёта в м | Падение по направлению от первой точки ко второй, выраженное в ‰. |
| `linear_signal_value` | Ток в мА и значения шкалы при 4 и 20 мА | Физическая величина в единицах заданной шкалы. При обратной шкале с ростом тока результат уменьшается. |
| `deviation_mm` | Фактическая и проектная координаты одной точки в м | Знаковое отклонение в мм. Обе координаты должны относиться к одной системе и базе. |

Для расхода по нескольким площадкам суммируют вклады отдельных зон. При испытании с трубкой полного давления сначала рассчитывают локальные скорости. Подстановка среднего перепада под квадратный корень меняет результат при неоднородном профиле.

Функции отклоняют нечисловые и бесконечные значения. Нулевую длину пролёта, отрицательное динамическое давление и ток за пределами 4…20 мА обрабатывают как ошибку исходных данных. Код сохраняет физическое значение без автоматического перевода сигналов отказа в показания прибора. Критерий допуска устанавливают по документации конкретного объекта.

## Публикации и идентификатор автора

| Тема | Zenodo | Figshare |
|---|---|---|
| Геометрия монолитных конструкций | [Регламент](https://zenodo.org/records/24692632) · [DOI 10.5281/zenodo.24692632](https://doi.org/10.5281/zenodo.24692632) | [Схема](https://figshare.com/articles/figure/____________/35161984) · [DOI 10.6084/m9.figshare.35161984.v1](https://doi.org/10.6084/m9.figshare.35161984.v1) |
| Приёмка и монтаж стальных конструкций | [Регламент](https://zenodo.org/records/24692634) · [DOI 10.5281/zenodo.24692634](https://doi.org/10.5281/zenodo.24692634) | [Схема](https://figshare.com/articles/figure/__________/35162002) · [DOI 10.6084/m9.figshare.35162002.v1](https://doi.org/10.6084/m9.figshare.35162002.v1) |
| Исполнительная съёмка сетей | [Регламент](https://zenodo.org/records/24692638) · [DOI 10.5281/zenodo.24692638](https://doi.org/10.5281/zenodo.24692638) | [Схема](https://figshare.com/articles/figure/__________1_3/35162023) · [DOI 10.6084/m9.figshare.35162023.v1](https://doi.org/10.6084/m9.figshare.35162023.v1) |
| Механический контроль прочности бетона | [Регламент](https://zenodo.org/records/24692640) · [DOI 10.5281/zenodo.24692640](https://doi.org/10.5281/zenodo.24692640) | [Схема](https://figshare.com/articles/figure/____________/35162044) · [DOI 10.6084/m9.figshare.35162044.v1](https://doi.org/10.6084/m9.figshare.35162044.v1) |
| Журналы работ на промышленной площадке | [Регламент](https://zenodo.org/records/24692642) · [DOI 10.5281/zenodo.24692642](https://doi.org/10.5281/zenodo.24692642) | [Схема](https://figshare.com/articles/figure/____________/35162068) · [DOI 10.6084/m9.figshare.35162068.v1](https://doi.org/10.6084/m9.figshare.35162068.v1) |

- [Telegraph · том 1](https://telegra.ph/OMELCHUK-IGOR-IVANOVICH-11-30)
- [ORCID](https://orcid.org/0009-0009-2767-4260)
- [Figshare · профиль](https://figshare.com/authors/Igor_Omelchuk/26539792)
- [Google Sites](https://sites.google.com/view/omelchuk-igor-ivanovich)
- [DEV · профиль](https://dev.to/igor-omelchuk-eng)
- [DEV · Пять функций Python](https://dev.to/igor-omelchuk-eng/piat-funktsii-python-dlia-provierki-polievoi-viedomosti-3kcj)
- [Teletype · профиль](https://teletype.in/@igor.omelchuk)
- [Teletype · Поверка КИПиА](https://teletype.in/@igor.omelchuk/CTJFiC75eRE)
- [Teletype · Паспорт вентиляции](https://teletype.in/@igor.omelchuk/n6oSw73y66G)
- [Medium · профиль](https://medium.com/@aoqnknqqpbbioms5543)
- [Medium · Автоматика ИТП](https://medium.com/@aoqnknqqpbbioms5543/омельчук-игорь-иванович-как-проверить-автоматику-итп-по-архиву-измерений-5cdd3260a90b)
- [Medium · Геодезический контроль](https://medium.com/@aoqnknqqpbbioms5543/омельчук-игорь-иванович-геодезический-контроль-от-разбивочной-оси-до-исполнительной-схемы-666c8ff34c22)
- [GitHub · профиль](https://github.com/igor-omelchuk-dev)
- [GitHub · исходный код](https://github.com/igor-omelchuk-dev/omelchuk-igor-ivanovich-calc)
- [GitHub · Release v0.1.0](https://github.com/igor-omelchuk-dev/omelchuk-igor-ivanovich-calc/releases/tag/v0.1.0)
- [GitHub Pages · указатель](https://igor-omelchuk-dev.github.io/omelchuk-igor-ivanovich-calc/)
- [Software Heritage · архивный снимок](https://archive.softwareheritage.org/swh:1:snp:2c05951e510aadeb26db8d7fd28683af3daceb9f)
