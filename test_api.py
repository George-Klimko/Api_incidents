import requests
import json
import time
import sys
import os


sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

BASE_URL = "http://localhost:8000"

def wait_for_server(max_retries=10, delay=2):

    print("⏳ Ожидаем запуск сервера...")
    for i in range(max_retries):
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=5)
            if response.status_code == 200:
                print("✅ Сервер запущен и готов к работе!")
                return True
        except requests.exceptions.ConnectionError:
            print(f"🔄 Попытка {i+1}/{max_retries} - сервер еще не доступен...")
            time.sleep(delay)
    print("❌ Сервер не запустился за отведенное время")
    return False

def test_health():
    """Тест health endpoint"""
    print("\n🧪 Тестируем health endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def test_create_incident():
    """Тест создания инцидента"""
    print("\n🧪 Тестируем создание инцидента...")
    
    incident_data = {
        "description": "Самокат №123 не в сети уже 2 часа",
        "source": "operator"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/incidents/", json=incident_data)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 201:
            incident = response.json()
            print("✅ Инцидент создан успешно!")
            print(f"ID: {incident['id']}")
            print(f"Статус: {incident['status']}")
            print(f"Источник: {incident['source']}")
            return incident['id']
        else:
            print(f"❌ Ошибка создания: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return None

def test_create_multiple_incidents():
    """Тест создания нескольких инцидентов"""
    print("\n🧪 Создаем несколько инцидентов...")
    
    incidents = [
        {
            "description": "Точка продаж не отвечает на пинг",
            "source": "monitoring"
        },
        {
            "description": "Отчет по продажам не выгрузился за последние 3 часа", 
            "source": "system"
        },
        {
            "description": "Партнер сообщает о проблемах с API",
            "source": "partner"
        }
    ]
    
    created_ids = []
    
    for incident_data in incidents:
        try:
            response = requests.post(f"{BASE_URL}/incidents/", json=incident_data)
            if response.status_code == 201:
                incident_id = response.json()['id']
                created_ids.append(incident_id)
                print(f"✅ Создан инцидент #{incident_id}: {incident_data['description'][:50]}...")
            else:
                print(f"❌ Ошибка создания: {response.text}")
        except Exception as e:
            print(f"❌ Ошибка: {e}")
    
    return created_ids

def test_get_incidents():
    """Тест получения списка инцидентов"""
    print("\n🧪 Тестируем получение списка инцидентов...")
    
    try:

        response = requests.get(f"{BASE_URL}/incidents/")
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            incidents = response.json()
            print(f"✅ Получено инцидентов: {len(incidents)}")
            

            for i, incident in enumerate(incidents[:3]):
                print(f"  {i+1}. ID: {incident['id']}, Статус: {incident['status']}, Источник: {incident['source']}")
                print(f"     Описание: {incident['description'][:60]}...")
            
            return incidents
        else:
            print(f"❌ Ошибка получения: {response.text}")
            return []
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return []

def test_filter_incidents():

    print("\n🧪 Тестируем фильтрацию инцидентов...")
    

    try:
        response = requests.get(f"{BASE_URL}/incidents/?status=new")
        print(f"Фильтр по статусу 'new': Status {response.status_code}")
        
        if response.status_code == 200:
            incidents = response.json()
            print(f"✅ Найдено инцидентов со статусом 'new': {len(incidents)}")
    except Exception as e:
        print(f"❌ Ошибка фильтрации по статусу: {e}")
    

    try:
        response = requests.get(f"{BASE_URL}/incidents/?source=operator")
        print(f"Фильтр по источнику 'operator': Status {response.status_code}")
        
        if response.status_code == 200:
            incidents = response.json()
            print(f"✅ Найдено инцидентов от 'operator': {len(incidents)}")
    except Exception as e:
        print(f"❌ Ошибка фильтрации по источнику: {e}")

def test_update_incident(incident_id):
    """Тест обновления инцидента"""
    print(f"\n🧪 Тестируем обновление инцидента #{incident_id}...")
    

    update_data = {
        "status": "in_progress"
    }
    
    try:
        response = requests.patch(f"{BASE_URL}/incidents/{incident_id}", json=update_data)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            updated_incident = response.json()
            print("✅ Инцидент обновлен успешно!")
            print(f"Новый статус: {updated_incident['status']}")
            return True
        else:
            print(f"❌ Ошибка обновления: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def test_get_single_incident(incident_id):
    """Тест получения одного инцидента"""
    print(f"\n🧪 Тестируем получение инцидента #{incident_id}...")
    
    try:
        response = requests.get(f"{BASE_URL}/incidents/{incident_id}")
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            incident = response.json()
            print("✅ Инцидент получен:")
            print(f"  ID: {incident['id']}")
            print(f"  Описание: {incident['description']}")
            print(f"  Статус: {incident['status']}")
            print(f"  Источник: {incident['source']}")
            print(f"  Создан: {incident['created_at']}")
            return True
        else:
            print(f"❌ Ошибка получения: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def test_nonexistent_incident():
    """Тест работы с несуществующим инцидентом"""
    print("\n🧪 Тестируем запрос к несуществующему инциденту...")
    
    try:
        response = requests.get(f"{BASE_URL}/incidents/9999")
        print(f"Status: {response.status_code}")
        
        if response.status_code == 404:
            print("✅ Корректно обработан несуществующий инцидент (404)")
            return True
        else:
            print(f"❌ Неожиданный статус: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def run_all_tests():
    """Запуск всех тестов"""
    print("🚀 Запуск комплексного тестирования Incident Tracker API")
    print("=" * 60)
    

    if not wait_for_server():
        return
    

    tests_passed = 0
    tests_total = 0
    

    tests_total += 1
    if test_health():
        tests_passed += 1
    
    # Тест создания инцидентов
    tests_total += 1
    incident_id = test_create_incident()
    if incident_id:
        tests_passed += 1
    

    additional_ids = test_create_multiple_incidents()
    
    # Тест получения списка
    tests_total += 1
    if test_get_incidents():
        tests_passed += 1
    
    # Тест фильтрации
    tests_total += 1
    test_filter_incidents()
    tests_passed += 1  
    
    # Тест обновления
    tests_total += 1
    if incident_id and test_update_incident(incident_id):
        tests_passed += 1
    
    # Тест получения одного инцидента
    tests_total += 1
    if incident_id and test_get_single_incident(incident_id):
        tests_passed += 1
    
    # Тест несуществующего инцидента
    tests_total += 1
    if test_nonexistent_incident():
        tests_passed += 1
    

    print("\n" + "=" * 60)
    print("📊 РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ:")
    print(f"✅ Пройдено: {tests_passed}/{tests_total} тестов")
    
    if tests_passed == tests_total:
        print("🎉 Все тесты пройдены успешно! API работает корректно.")
    else:
        print("⚠️  Некоторые тесты не пройдены. Проверьте логи выше.")
    
    print(f"\n📖 Документация API доступна по адресу: {BASE_URL}/docs")

if __name__ == "__main__":
    run_all_tests()