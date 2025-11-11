# sdet_practicum_2
API autotests

## инструкция по локальному запуску тестов

1. Клонируйте данный репозиторий (странно, что еще не склонировали)) )
2. Устанавливаете Python, если он у вас не установлен (проверка: `python --version` в консоли)
3. Открываем данный репозиторий в IDE, либо в VisualStudioCode
4. Открываем командную строку проекта (ctrl + shift + `)
5. Создаем окружение python: `python -m venv .venv`
6. Активируем окружение `.venv\Scripts\Activate.ps1`
7. Устанавливаем зависимости `pip install -r requirements.txt`
8. Если не установлен Allure, устанавливаем

## ВНИМАНИЕ! если не был установлен Докер, устанавливаем, 
## клонируем к себе репозиторий с запускаемым проектом: `https://github.com/bondarenkokate73/simbirsoft_sdet_project.git`
## там в консоли запускаем `docker-compose up --build -d`
## ждем, когда сбилдится контейнер и переходим в прошлый проект с тестами для запуска тестов

9. Запускаем тесты: `pytest`
10. Для формирования отчета вводим `allure serve`
11. По завершению нажимаем Ctrl + C, Y



## Точки доступа API

- Создание сущности: POST /api/create
- Удаление сущности: DELETE /api/delete/{id}
- Получение сущности: GET /api/get/{id}
- Получение всех сущностей: POST /api/getAll`
- Обновление сущности: PATCH /api/patch/{id}
  
  
#### HOST http://localhost:8080
#### SWAGGER документация http://localhost:8080/api/_/docs/swagger/