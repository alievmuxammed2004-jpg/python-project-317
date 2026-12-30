# Анализатор страниц на FastAPI

[![hexlet-check](https://github.com/alievmuxammed2004-jpg/python-project-317/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/alievmuxammed2004-jpg/python-project-317/actions)

Создадите полноценное веб-приложение, которое выполняет запросы по сети и сохраняет данные в базу. Настроите CI и выполните деплой.

Учебный проект Хекслета: https://ru.hexlet.io/programs/python
Как это должно работать: https://files.hexlet.app/a/vfyo3a

## Стек

- Python

## Установка

Склонируйте репозиторий и установите зависимости:

```bash
git clone https://github.com/alievmuxammed2004-jpg/python-project-317.git
cd python-project-317
make setup
```

Приложению нужна PostgreSQL. Создайте базу `page_analyzer`, скопируйте `.env.example` в `.env` и укажите в `DATABASE_URL` адрес базы, а в `SECRET_KEY` — случайный секрет. Запустите миграции и сервер:

```bash
uv run alembic upgrade head
make dev
```

## Использование

Откройте `http://localhost:8000`, добавьте адрес сайта и просмотрите список зарегистрированных сайтов по адресу `/urls`.

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.
