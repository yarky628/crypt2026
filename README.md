# VoteChain — Blockchain Voting System

# AI-assisted development project

VoteChain - экспериментальная система электронного голосования на базе блокчейн-технологий. Проект объединяет Solidity smart contract, локальную Ethereum-сеть Hardhat и Django REST API с интеграцией через web3.py.

# AI-Assisted Development

Проект разработан с активным использованием современных AI/LLM-инструментов на всех основных этапах разработки. AI применялся для генерации и доработки программного кода, проектирования отдельных компонентов, анализа ошибок, поиска технических решений и оптимизации реализации.

При этом AI использовался как инструмент разработки, а не как замена инженерной работе: архитектура проекта, постановка задач, выбор технологий, проверка сгенерированного кода, его интеграция и тестирование выполнялись и контролировались мной.

Проект представляет практический пример подхода AI-assisted software engineering, где LLM используются для ускорения разработки при сохранении контроля разработчика над архитектурой, корректностью и безопасностью программного решения.
# VoteChain — Blockchain Voting System

Проект состоит из двух частей:
1. **Смарт-контракт** (Solidity + Hardhat) — уже развёрнут локально
2. **Бэкенд** (Django + Django REST Framework + web3.py) — REST API для управления голосованиями

---

## Структура проекта

```
blockchain-main/
├── contracts/
│   └── VoteChain.sol          # Смарт-контракт
├── artifacts/                 # Скомпилированный ABI контракта
├── api/                       # Django-приложение с REST API
│   ├── blockchain.py          # Подключение к web3 и контракту
│   ├── views.py               # Обработчики запросов (views)
│   └── urls.py                # Маршруты API
├── votechain_backend/         # Настройки Django-проекта
│   ├── settings.py
│   └── urls.py
├── manage.py                  # Точка входа Django
├── .env                       # Переменные окружения (не коммитить!)
├── .env.example               # Пример .env
└── requirements.txt           # Python-зависимости
```

---

## Быстрый старт

### 1. Убедитесь, что локальный узел Hardhat запущен

В отдельном терминале должен быть запущен:
```bash
npx hardhat node
```

Контракт уже развёрнут по адресу: `0x5FbDB2315678afecb367f032d93F642f64180aa3`

### 2. Проверьте файл .env

Файл `.env` должен содержать:
```
PRIVATE_KEY=0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80
RPC_URL=http://127.0.0.1:8545
CONTRACT_ADDRESS=0x5FbDB2315678afecb367f032d93F642f64180aa3
```

### 3. Установите зависимости (если ещё не установлены)

```bash
pip install -r requirements.txt
```

### 4. Запустите Django-сервер

```bash
python manage.py migrate
python manage.py runserver
```

Сервер запустится на `http://127.0.0.1:8000`

> **Примечание:** Миграции нужны только для встроенных приложений Django (admin, auth).
> Наш API не использует базу данных — все данные хранятся в блокчейне.

---

## API Эндпоинты

| Метод | URL | Описание |
|-------|-----|----------|
| POST | `/api/elections/` | Создать новое голосование |
| GET | `/api/elections/<id>/` | Получить данные голосования |
| POST | `/api/elections/<id>/whitelist/` | Добавить адрес в белый список |
| POST | `/api/elections/<id>/close/` | Закрыть голосование |
| GET | `/api/elections/<id>/results/` | Результаты голосования |
| GET | `/api/elections/<id>/voters/<address>/status/` | Статус избирателя |

---

## Примеры curl-запросов

### 1. Получить данные о голосовании с id=0 (создано в конструкторе)

```bash
curl http://127.0.0.1:8000/api/elections/0/
```

Ответ:
```json
{
    "election_id": 0,
    "title": "Genesis Election",
    "is_open": true,
    "total_votes": 0
}
```

---

### 2. Создать новое голосование

```bash
curl -X POST http://127.0.0.1:8000/api/elections/ \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"Выборы президента 2024\", \"candidates\": [\"Иванов\", \"Петров\", \"Сидоров\"]}"
```

Ответ:
```json
{
    "election_id": 1,
    "message": "Голосование успешно создано",
    "tx_hash": "0x..."
}
```

---

### 3. Добавить адрес в белый список

```bash
curl -X POST http://127.0.0.1:8000/api/elections/0/whitelist/ \
  -H "Content-Type: application/json" \
  -d "{\"userAddress\": \"0x70997970C51812dc3A010C7d01b50e0d17dc79C8\"}"
```

Ответ:
```json
{
    "message": "Адрес 0x70997970C51812dc3A010C7d01b50e0d17dc79C8 успешно добавлен в белый список",
    "tx_hash": "0x..."
}
```

---

### 4. Проверить статус избирателя

```bash
curl http://127.0.0.1:8000/api/elections/0/voters/0x70997970C51812dc3A010C7d01b50e0d17dc79C8/status/
```

Ответ:
```json
{
    "election_id": 0,
    "address": "0x70997970C51812dc3A010C7d01b50e0d17dc79C8",
    "whitelisted": true,
    "has_voted": false,
    "can_vote": true
}
```

---

### 5. Получить результаты голосования

```bash
curl http://127.0.0.1:8000/api/elections/0/results/
```

Ответ:
```json
{
    "election_id": 0,
    "results": [
        {"candidate": "Иванов", "votes": 0},
        {"candidate": "Петров", "votes": 0}
    ]
}
```

---

### 6. Закрыть голосование

```bash
curl -X POST http://127.0.0.1:8000/api/elections/0/close/
```

Ответ:
```json
{
    "message": "Голосование 0 успешно закрыто",
    "tx_hash": "0x..."
}
```

---

## Тестовые адреса Hardhat

Локальный узел Hardhat предоставляет готовые тестовые аккаунты:

| Адрес | Приватный ключ |
|-------|----------------|
| `0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266` | `0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80` (owner) |
| `0x70997970C51812dc3A010C7d01b50e0d17dc79C8` | `0x59c6995e998f97a5a0044966f0945389dc9e86dae88c7a8412f4603b6b78690d` |
| `0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC` | `0x5de4111afa1a4b94908f83103eb1f1706367c2e68ca870fc3fb9a804cdab365a` |

---

## Обработка ошибок

API возвращает понятные HTTP-статусы:

| Статус | Описание |
|--------|----------|
| `200 OK` | Успешный запрос |
| `201 Created` | Голосование создано |
| `400 Bad Request` | Неверные данные или ошибка контракта |
| `404 Not Found` | Голосование не существует |
| `500 Internal Server Error` | Ошибка сервера или соединения |

---

## Технологии

- **Python 3.13** — язык программирования
- **Django 6.0** — веб-фреймворк
- **Django REST Framework 3.17** — для создания REST API
- **web3.py 7.x** — для взаимодействия с Ethereum/Hardhat
- **python-dotenv** — для чтения переменных из .env
- **Hardhat** — локальная Ethereum-сеть для разработки
