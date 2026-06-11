infra-analyzer
Библиотека для оценки доступности социальной инфраструктуры (школы, поликлиники, остановки) от жилых домов. Предназначена для использования в геоаналитических проектах, связанных с городскими исследованиями (urban studies).

Установка
Из PyPI (рекомендуемый способ)
bash
Копировать
pip install infra-analyzer
Из TestPyPI (для тестирования)
bash
Копировать
pip install --index-url https://test.pypi.org/simple infra-analyzer
Требования

Python: 3.11 и выше
Зависимости: geopandas, pandas, loguru (устанавливаются автоматически)
Пример использования
python
Копировать
from infra_analyzer import count_within_radius, unserved_objects, accessibility_ratio
import geopandas as gpd
from shapely.geometry import Point

# Создаём тестовые данные (пример)
houses = gpd.GeoDataFrame(
    {"id": [1, 2], "geometry": [Point(0, 0), Point(200, 0)]},
    crs="EPSG:4326"
)
objects = gpd.GeoDataFrame(
    {"type": ["school", "clinic", "stop"], "geometry": [Point(100, 0), Point(50, 0), Point(250, 0)]},
    crs="EPSG:4326"
)

# Подсчёт количества объектов в радиусе 500 метров
result = count_within_radius(houses, objects, radius=500)
print(result[["id", "count_within_radius"]])

# Дома без инфраструктуры
unserved = unserved_objects(houses, objects, 500)
print("Необслуженные дома:", unserved["id"].tolist())

# Доля домов, имеющих доступность
ratio = accessibility_ratio(houses, objects, 500)
print(f"Доля доступности: {ratio:.2%}")
Публичное API
Функция	Описание	Возвращаемое значение
count_within_radius(...)	Добавляет колонку с количеством объектов инфраструктуры в радиусе (метры) для каждого дома	GeoDataFrame (копия houses_gdf)
unserved_objects(...)	Возвращает дома, у которых нет ни одного объекта в радиусе	GeoDataFrame
accessibility_ratio(...)	Доля домов, имеющих хотя бы один объект в радиусе (от 0 до 1)	float
Исключения
EmptyDataError – если один из входных GeoDataFrame пуст.
CRSMismatchError – если системы координат домов и объектов не совпадают.
InvalidRadiusError – если радиус меньше или равен нулю.
Ссылки
Пакет на PyPI: https://pypi.org/project/infra-analyzer
Пакет на TestPyPI: https://test.pypi.org/project/infra-analyzer
Исходный код на GitHub: https://github.com/ahataevaanna-hash/infra_analyzer
Лицензия
MIT