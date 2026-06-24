# Art Recognition API

Art Recognition API - это backend-сервис на FastAPI для анализа изображений произведений искусства.

Пользователь может загрузить изображение картины, а API сравнит его с визуальными отпечатками произведений, сохраненными в локальной базе данных. Если похожее произведение найдено, сервис вернет информацию о нем: название, автора, год, стиль, текущее местонахождение, описание и ссылку на источник.

Проект также поддерживает импорт метаданных и эталонных изображений из открытого API The Metropolitan Museum of Art.

## Возможности

- Загрузка изображений в форматах JPG и PNG
- Генерация простого визуального отпечатка изображения
- Хранение метаданных произведений в SQLite
- Сравнение загруженного изображения с произведениями из базы
- Настраиваемый порог похожести
- Добавление произведений вручную или через загрузку эталонного изображения
- Импорт произведений из API The Met Museum
- Пропуск дубликатов при повторном импорте
- Запуск через Docker Compose
- Базовые API-тесты с помощью pytest

## Стек технологий

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pillow
- Requests
- pytest
- Docker
- Docker Compose

## Структура проекта

```text
app/
├── routers/
│   ├── analyze.py
│   └── artworks.py
├── services/
│   ├── image_service.py
│   └── matching_service.py
├── database.py
├── main.py
├── models.py
└── schemas.py

scripts/
└── import_from_met.py

tests/
└── test_api.py
```

## Локальный запуск

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Для Windows Git Bash:

```bash
source .venv/Scripts/activate
```

Документация API будет доступна по адресу:

```text
http://127.0.0.1:8000/docs
```

## Запуск через Docker Compose

```bash
docker compose up --build
```

Документация API будет доступна по адресу:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

- GET /health - проверка работы API
- GET /artworks/ - получение списка всех произведений
- POST /artworks/ - добавление произведения вручную с готовым image hash
- POST /artworks/upload - добавление произведения вместе с эталонным изображением
- POST /analyze/ - загрузка изображения и сравнение с произведениями из базы

## Импорт произведений из The Met API

```bash
python -m scripts.import_from_met --query "van gogh" --limit 3
```

Скрипт импортирует метаданные произведений и визуальные отпечатки эталонных изображений из API The Metropolitan Museum of Art.

## Запуск тестов

```bash
pytest
```

## Текущий статус

Проект находится в состоянии MVP. Он умеет сравнивать загруженные изображения с произведениями, которые уже сохранены в базе данных, используя простой алгоритм average hash.

Такой подход лучше всего работает, когда загруженное изображение близко к эталонному. Это еще не полноценная ML-система для распознавания любых картин.
