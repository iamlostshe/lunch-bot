# [🍜 lunch-bot](https://t.me/cute_lunch_bot/)

Простой бот, для подбора рецепта обеда. На деле тестовое задание для работы в компании и челендж по скорости программирования (тут будет время за которое я уложился).

## Как развернуть?

1. Установить [`uv`](https://docs.astral.sh/uv/):

```bash
# linux and macos
curl -LsSf https://astral.sh/uv/install.sh | sh

# windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

2. Указать токен бота полученый у BotFather в `.env`:

```python
BOT_TOKEN=<YOUR_TOKEN_HERE>
```

3. Запустить бота:

```bash
uv run -m lunch_bot
```
