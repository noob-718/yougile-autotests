# YouGile autotests

Дипломный проект по тестированию веб-приложения [YouGile](https://ru.yougile.com):
автотесты на Python для REST API и веб-интерфейса.

## Стек

- Python 3, pytest
- requests (API-тесты)
- selenium, паттерн Page Object (UI-тесты)
- allure-pytest (отчёты)
- python-dotenv (секреты из `.env`)
- flake8 (проверка PEP8)

## Что покрыто

- **API (6 тестов):** создание проекта, получение по ID, изменение названия,
  создание без токена (401), создание с пустым названием (400),
  получение несуществующего проекта (404).
- **UI (5 тестов):** вход, выход, создание проекта, переименование проекта,
  создание задачи.

## Документация проекта

Тест-план, тест-кейсы, чек-лист, API-кейсы, баг-репорты и итоговый отчёт:
https://awesome-skypro.yonote.ru/share/4c17bb6e-23b3-44bf-92a1-336043f55fd2

## Структура проекта

```
api/            клиент YouGile API (YouGileClient)
config/         настройки, чтение переменных из .env
pages/          Page Object: login_page, main_page, projects_page
tests/api/      API-тесты
tests/ui/       UI-тесты и их фикстуры
conftest.py     общие фикстуры (один API-ключ на запуск, удаляется в конце)
requirements.txt
```

## Установка

Нужны Python 3 и установленный браузер Google Chrome. Драйвер скачивается
автоматически (Selenium Manager).

```powershell
git clone https://github.com/noob-718/yougile-autotests.git
cd yougile-autotests
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Настройка

Создайте в корне проекта файл `.env` (в репозиторий он не попадает):

```
YOUGILE_LOGIN=ваш_логин
YOUGILE_PASSWORD=ваш_пароль
YOUGILE_COMPANY_ID=id_компании
```

Тесты создают и удаляют данные в указанной компании, поэтому используйте
тестовый аккаунт.

## Запуск

```powershell
pytest -m api -v             # только API-тесты
pytest -m ui -v              # только UI-тесты (открывается Chrome)
pytest -v                    # все тесты (API и UI)
```

## Отчёт Allure

Нужен Node.js. Утилита Allure 3 ставится один раз:

```powershell
npm install -g allure
```

Запуск тестов с сохранением результатов, построение и просмотр отчёта:

```powershell
pytest tests --alluredir=allure-results
npx allure generate allure-results
npx allure open
```

Отчёт откроется в браузере (адрес вида `http://localhost:50650`).
Папки `allure-results` и `allure-report` в репозиторий не попадают.

```powershell
pip install flake8
flake8 api config pages tests conftest.py
```

## Особенности

- YouGile разрешает не больше 30 API-ключей на пользователя, поэтому ключ
  создаётся один раз за запуск и удаляется в конце.
- Chrome запускается с русским интерфейсом (`--lang=ru`).
