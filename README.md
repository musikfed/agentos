# AgentOS · PegiNelab
Self-hosted AI agent control plane / Универсальная панель управления AI-агентами и интеграциями.

**Статус:** интерактивный UI-прототип, без работающего агентного ядра и внешних коннекторов. Не production-ready. Данные не отправляются наружу; настройки в preview не сохраняются. Метрики токенов — ручной калькулятор, не телеметрия.

[Веб-витрина](https://musikfed.github.io/view_my_prj/agentos/) · [Дорожная карта](ROADMAP.md) · [Промпты](PROMPTS.md) · [Исходный UI](web/index.html)

## Запуск preview на Linux
Требуется Python 3.12+ и uv либо Docker с Compose.
```bash
git clone https://github.com/musikfed/agentos.git
cd agentos
uv sync
uv run python server.py
```
Открыть http://127.0.0.1:8080 . uv создаёт .venv; зависимостей сторонних нет. Для Docker:
```bash
docker compose up --build
```
Тот же адрес и GET /healthz. Остановка: Ctrl+C / docker compose down. Привязка хостового порта к loopback. Не выставлять preview в интернет как защищённый сервер. Обе установки требуют фактической проверки на целевом Linux; никаких внешних аккаунтов не нужно.

## Интерфейс
Overview, integrations, model routing, token calculator, prompt templates, security, VPN/proxy, deployment, project profiles. Навигация на 11 языках; основная техническая часть пока RU/EN. Все интеграции запланированы. Настраиваемые JSON-черновики — без реальных секретов.
