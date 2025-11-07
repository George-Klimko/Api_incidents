Простой API-сервис для учета инцидентов. Позволяет операторам и системам регистрировать проблемы и отслеживать их статус.
Быстрый запуск

1. Установка зависимостей
ПИТОН ВЕРСИИ 3.12

pip install -r requirements.txt

2. Запуск сервера

python3 -m app.main // в одном терминале 
python3 test_api.py // в другом терминале 

Сервер запустится на http://localhost:8000
3. Проверка работы

Откройте в браузере:

    Документация API: http://localhost:8000/docs

    Альтернативная документация: http://localhost:8000/redoc

📡 Основные эндпоинты
Создать инцидент

POST /incidents/
bash

curl -X POST "http://localhost:8000/incidents/" \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Самокат не в сети уже 2 часа",
    "source": "operator"
  }'

Получить список инцидентов

GET /incidents/
bash

# Все инциденты
curl "http://localhost:8000/incidents/"

# С фильтром по статусу
curl "http://localhost:8000/incidents/?status=new"

# С фильтром по источнику  
curl "http://localhost:8000/incidents/?source=monitoring"

# С пагинацией
curl "http://localhost:8000/incidents/?skip=0&limit=10"

Получить инцидент по ID

GET /incidents/{id}
bash

curl "http://localhost:8000/incidents/1"

Обновить инцидент

PATCH /incidents/{id}
bash

curl -X PATCH "http://localhost:8000/incidents/1" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "in_progress",
    "description": "Обновленное описание проблемы"
  }'

Обновить только статус

PUT /incidents/{id}/status
bash

curl -X PUT "http://localhost:8000/incidents/1/status?status=resolved"

Проверка здоровья

GET /health
bash

curl "http://localhost:8000/health"

🎯 Примеры использования
Создание инцидента от оператора:
json

{
  "description": "Точка продаж не отвечает на запросы",
  "source": "operator"
}

Создание инцидента от мониторинга:
json

{
  "description": "Сервис отчетов недоступен", 
  "source": "monitoring"
}

Ответ API:
json

{
  "id": 1,
  "description": "Самокат не в сети уже 2 часа",
  "status": "new",
  "source": "operator",
  "created_at": "2024-01-15T10:30:00.000Z",
  "updated_at": "2024-01-15T10:30:00.000Z"
}

📊 Статусы инцидентов

    new - новый

    in_progress - в работе

    resolved - решен

    closed - закрыт

🔧 Источники инцидентов

    operator - оператор

    monitoring - система мониторинга

    partner - партнер

    system - внутренняя система

🧪 Тестирование
bash

# Запустите тесты
python test_api.py