# AgentOS — дорожная карта
06.12.2026. Стадия A0: UI-прототип. Вкладки не означают рабочие интеграции.
## A0 — UI / установка
- [x] Интерактивный исходный HTML: 9 вкладок, 11 локалей навигации (ru/en/zh/de/hi/fr/fi/ko/ja/it/be), технические подписи преимущественно EN/RU.
- [x] Preview server, uv/venv и Docker Compose. Не исполнитель агента.
- [ ] Проверить оба запуска на чистой Ubuntu; полный перевод интерфейса, accessibility, mobile; затем FastAPI, SQLite migrations, API schema.
## A1 — Agent Core
- [ ] Project ID, task ID, trace, idempotency, durable queue, lease/ACK, bounded retry, cancellation, DLQ.
- [ ] Plan → select tool → policy check → approval → execute → verify → result. Детерминированные задачи выполняют обычные алгоритмы; LLM только где нужна интерпретация.
- [ ] Контекст проекта, SQLite FTS5, RAG, память с retention/удалением, изоляция проектов; тест на отсутствие утечек.
- [ ] Локальная Ollama/Qwen и 12 GB VRAM: выбрать модель по тесту, ограничивать context, concurrency и загрузку; при нехватке возможностей — согласованная эскалация.
## A2 — Модельный шлюз и ресурсы
- [ ] Ollama, OpenAI API, Anthropic, Gemini, OpenAI-compatible endpoints; capability registry, streaming, tool calls, timeouts, rate limits, retries.
- [ ] GitHub relay для авторизованных внешних агентов/ручного обмена: PR/issue с задачами и результатами, подпись, lease, ACK, replay prevention, retention. Не обещать прямой доступ к конкретному текущему чату ChatGPT. API и подписка различаются; использовать доступные официальные механизмы.
- [ ] Actual input/output/cached/reasoning tokens (если поставщик возвращает), estimated отдельно; расходы по проекту/модели/задаче, валюта и датированная таблица тарифов, hard/soft budgets. Локально — время GPU/CPU, VRAM, электричество отдельно.
- [ ] Acceptance: тестовые ответы поставщика, сверка учёта, превышение лимита блокирует следующие запросы, failover только при разрешении.
## A3 — Интеграционная шина
- [ ] Adapter contract: capabilities(), health(), invoke(), validate(), normalize_event(); webhook signature, auth, schema, versioning, retry, дедупликация, correlation. Раздельные read/write scopes.
- [ ] Telegram Bot API; WhatsApp Business Cloud API (доступ, согласие, templates и webhook verification).
- [ ] 1С: OData/HTTP-сервисы и регламентированный обмен по конфигурации; Bitrix24: REST/OAuth/webhooks; Галактика ERP: уточнить версию и контракт, не обещать универсальный API.
- [ ] GitHub App с минимальными repo permissions, webhook signature; Linux worker/SSH с host-key verification, sandbox и allowlist, без произвольного root.
- [ ] MCP и generic REST/webhook, read-only SQL; версионируемые плагины, контрактные тесты, mock/sandbox before production.
- [ ] Acceptance: roundtrip in test tenant, duplicate webhook does not repeat effect, writes require approvals, no secrets in logs.
## A4 — Сеть и безопасность
- [ ] Сетевые профили direct/VPN/WireGuard/HTTP(S)/SOCKS5 на уровне каждого коннектора, авторизованные маршруты для доступности сервисов. TLS verification, DNS и egress allowlist, health diagnostics, fail-closed, исключить утечки при отказе маршрута; учитывать условия поставщиков.
- [ ] Custom policy per project: scopes, tool allow/deny, FS root, hosts/ports, data classification, cloud permission, execution time, cost, retention, approval rules. Default deny, least privilege, RBAC.
- [ ] Secret store (env/OS vault/external secret manager), encryption at rest, rotation, no secrets in Git/prompt/UI/logs; separate credentials per adapter.
- [ ] Prompt-injection defense: retrieved content untrusted, tool arguments validated, policy outside LLM, human approval before messages, mutations, commands or financial actions. SSRF protection, XSS/CSRF, authentication, rate limiting, immutable audit.
- [ ] Acceptance: adversarial tests for cross-project leakage, forged webhook, path traversal, SSRF, unsafe command and secret redaction.
## A5 — Установка и эксплуатация
- [ ] Ubuntu 24.04: uv.lock, uv sync --frozen, non-root service account, systemd, permissions, rollback; Docker pinned images, non-root, read-only FS where possible, volumes, healthcheck, no Docker socket, Compose.
- [ ] Separate worker for local GPU, no privileged mode; optional VPN gateway outside app; reverse proxy/TLS, backups and restoration, upgrade/rollback.
- [ ] Monitoring: request latency, task queue, error count, token/cost, CPU/RAM/GPU/VRAM, adapter status; no sensitive payload logging.
- [ ] Complete 11 UI translations, accessibility, mobile and desktop; versioned configuration import/export without secrets.
- [ ] Acceptance: reproduce both installs on fresh Linux, test recovery after reboot, verify permissions and network routes.
## A6 — Pilot and portfolio
- [ ] End-to-end demos: Telegram → agent → read-only ERP/CRM summary; GitHub task → Linux sandbox → reviewed result; custom project assistant.
- [ ] Report actual execution logs, model/version, timings, tests and limitations. Screenshots from real UI; update portfolio status only after verification.
