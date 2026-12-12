<p align="center">
  <a href="https://mgram.biz/?utm_source=github&utm_medium=monetizaciya-telegram-bota&utm_campaign=ru&utm_content=banner"><img src="assets/banner.png" alt="Монетизация Telegram-бота" width="100%"></a>
</p>

<p align="center">
  <a href="https://github.com/mgram-web/monetizaciya-telegram-bota/actions/workflows/ci.yml"><img alt="tests" src="https://github.com/mgram-web/monetizaciya-telegram-bota/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-f2c94c?labelColor=111111">
  <img alt="aiogram 3" src="https://img.shields.io/badge/aiogram-3.x-f2c94c?labelColor=111111">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-f2c94c?labelColor=111111"></a>
  <a href="https://t.me/mgram?start=gh_r_ru_badge"><img alt="@mgram" src="https://img.shields.io/badge/Telegram-@mgram-f2c94c?labelColor=111111&logo=telegram&logoColor=white"></a>
</p>

# Монетизация Telegram-бота

**Готовый шаблон, который заставляет Telegram-бота зарабатывать, — в одном Python-файле.**

Репозиторий подключает Telegram-бота к рекламной сети [MGRAM](https://mgram.biz/?utm_source=github&utm_medium=monetizaciya-telegram-bota&utm_campaign=ru&utm_content=lead). Перед ответом бот показывает **задания спонсоров** (подписаться на канал, запустить бота) — это обязательная подписка; после полезного ответа — короткий **показ рекламы**. Вы получаете **70% от каждого размещения**, выплаты в USDT: задания спонсоров работают сразу после проверки бота (принимаем от 10 живых пользователей), показы — с 50 пользователей. Если MGRAM недоступен или заданий нет, пользователь просто проходит дальше — бот не ломается.

**Не программируете?** Подключите бота по токену в @mgram, остальное MGRAM сделает сам: найдёт рекламодателей, проверит рекламу и покажет её пользователям бота. Код писать и что-то менять в боте не нужно — [как это работает](https://mgram.biz/blog/monetizaciya-telegram-bota-bez-koda?utm_source=github&utm_medium=monetizaciya-telegram-bota&utm_campaign=ru&utm_content=nocode).

## Что внутри

| | |
|---|---|
| [`mgram_gate.py`](mgram_gate.py) | Вся интеграция: клиент API, обязательная подписка для aiogram 3, кнопка «Проверить», показы |
| [`bot.py`](bot.py) | Рабочий бот: подписка одной строкой, реклама после ответа |
| [`tests/`](tests/) | Тесты клиента и подписки — запускаются на каждый push |
| [`.env.example`](.env.example) | Два ключа, которые нужны |

## Как это работает

| Шаг | Что видит пользователь | Запрос к API |
|:---:|---|---|
| 1 | Пишет вашему боту | — |
| 2 | Кнопки спонсоров и «Проверить» | `POST /tasks` |
| 3 | Нажимает «Проверить» — доступ открыт | `POST /tasks/check` |
| 4 | Ответ вашего бота | — |
| 5 | Короткая реклама от вашего бота | `POST /reply-ads/show` |

Как устроен API, по шагам: [API монетизации Telegram-бота](https://mgram.biz/blog/api-monetizacii-telegram-bota?utm_source=github&utm_medium=monetizaciya-telegram-bota&utm_campaign=ru&utm_content=apiguide).

## Быстрый старт

1. Подключите бота в [@mgram](https://t.me/mgram?start=add_token-gh_r_ru) — отправьте токен из @BotFather (сообщение с токеном сразу удаляется).
2. В @mgram: **Мои ресурсы** → бот → **Задания API пользователям бота ›** → **Ключ API заданий и документация ›** — скопируйте ключ.
3. Запустите:

```bash
git clone https://github.com/mgram-web/monetizaciya-telegram-bota
cd monetizaciya-telegram-bota
pip install -r requirements.txt
BOT_TOKEN=123:ABC MGRAM_API_KEY=your_key python bot.py
```

```python
from mgram_gate import MgramClient, MgramGate

gate = MgramGate(MgramClient(MGRAM_API_KEY))
gate.setup(dp)               # задания спонсоров перед ответом
...
await gate.show_ad(message)  # показ рекламы после полезного ответа
```

## Сколько платят

| Формат | С какого размера бота | Вам |
|---|---|---|
| Задания спонсоров | от 10 живых пользователей, сразу после проверки | за каждую подписку или запуск, подтверждённые Telegram |
| Показы (включаются в @mgram) | с 50 пользователей | за каждые 1000 доставленных показов |
| Рассылки (настраиваются в @mgram) | с 50 пользователей | за каждое доставленное письмо |

Актуальные ставки — [mgram.biz/monetizaciya-telegram-bota](https://mgram.biz/monetizaciya-telegram-bota?utm_source=github&utm_medium=monetizaciya-telegram-bota&utm_campaign=ru&utm_content=rates). Фермы и повторы не оплачиваются.

## Настройки

| Параметр | По умолчанию | Что значит |
|---|---|---|
| `skip_ttl` | 600 | сколько секунд не проверять прошедшего пользователя |
| `skip_commands` | `("/help",)` | команды, которые не закрываются подпиской |
| `texts` | `TEXTS` | тексты окна на языке вашего бота |

## Вопросы

<details><summary><b>Бот не сломается?</b></summary>

Нет. Любая ошибка или задержка API MGRAM означает «пропустить пользователя».

</details>
<details><summary><b>Токен в безопасности?</b></summary>

Сообщение с токеном сразу удаляется, токен можно перевыпустить в @BotFather в любой момент. Ключ API хранится только на вашем сервере.

</details>
<details><summary><b>Как получить деньги?</b></summary>

В CryptoBot или USDT в сети TON, без документов.

</details>
<details><summary><b>Нужен большой бот?</b></summary>

Нет. Бота принимают от 10 живых пользователей, задания спонсоров работают сразу после проверки, а показы и рассылки — с 50 пользователей.

</details>

## На других языках

[English](https://github.com/mgram-web/telegram-bot-monetization) &nbsp;·&nbsp; [Español](https://github.com/mgram-web/monetizar-bot-telegram) &nbsp;·&nbsp; [Português](https://github.com/mgram-web/ganhar-dinheiro-bot-telegram) &nbsp;·&nbsp; [Bahasa Indonesia](https://github.com/mgram-web/monetisasi-bot-telegram) &nbsp;·&nbsp; [Türkçe](https://github.com/mgram-web/telegram-bot-para-kazanma)

## Контакты

| | |
|---|---|
| Бот | [@mgram](https://t.me/mgram?start=gh_r_ru_contacts) |
| Поддержка | [support@mgram.biz](mailto:support@mgram.biz) |
| Сайт | [mgram.biz](https://mgram.biz/?utm_source=github&utm_medium=monetizaciya-telegram-bota&utm_campaign=ru&utm_content=contacts) |
| Документация API | [api.mgram.biz](https://api.mgram.biz/?utm_source=github&utm_medium=monetizaciya-telegram-bota&utm_campaign=ru&utm_content=contacts) · [OpenAPI](https://mgram.biz/openapi.json) |
| Python SDK | [mgram-sdk](https://github.com/mgram-web/mgram-sdk) |
| Telegram | [@mgram_channel](https://t.me/mgram_channel) · [@mgram_chat](https://t.me/mgram_chat) |

<sub>MIT © MGRAM</sub>
