# AgentOS — дорожная карта
06.12.2026. Стадия A0: UI-прототип. Вкладки не означают рабочие интеграции.
## A0 — UI / установка
- [x] Интерактивный исходный HTML: 9 вкладок, 11 локалей навигации (ru/en/zh/de/hi/fr/fi/ko/ja/it/be), технические подписи преимущественно EN/RU.
- [x] Preview server, uv/venv и Docker Compose. Не исполнитель агента.
- [ ] Проверить оба запуска на чистой Ubuntu; полный перевод интерфейса, accessibility, mobile; затем FastAPI, SQLite migrations, API schema.
- [x] Отдельное демо-меню настроенного агента: 4 синтетических сценария, пошаговый журнал, подтверждение/отказ действия, условный счётчик токенов, сброс. Без сети, модели и реальных данных.
- [ ] Расширить демо при появлении проверенных функций; полный перевод демо на 11 языков. Название продукта на витрине — только AgentOS, без названия лаборатории как фирмы.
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
## A2.1 — Assistant Studio / характер, сценарии и индивидуальные настройки
- [ ] Выделить самостоятельную вкладку «Помощники / Assistant Studio»: имя, роль, характер, тон, язык, формат ответа, инициативность, пределы самостоятельности, уточняющие вопросы, правила эскалации.
- [ ] Отдельные редактируемые поля: системный промпт платформы (защищён), профиль помощника, дополнительный промпт пользователя, сценарий, инструкции проекта, текущая задача. Приоритет системных ограничений и policy gateway выше любого редактируемого текста. Контент RAG и инструменты — недоверенные данные, не системные инструкции.
- [ ] Привязка профиля к проекту, модели/провайдеру и разрешённым инструментам. Версии, diff, import/export без секретов, тестовый диалог, rollback, клонирование профиля. Параметры temperature/top_p/context/max output только если поддерживаются провайдером.
- [ ] Сценарии: состояния, условия, переходы, таймауты, шаги с проверкой результата, approval gates, fallback, stop criteria. Детерминированные шаги выполняются кодом; LLM используется для интерпретации. Запрет обхода политик через сценарий или промпт.
- [ ] RAG/knowledge workspace: источники, индексация, доступ по проекту, цитаты, обновление, удаление. RAG не меняет веса модели.
- [ ] Примеры профилей: инженер Linux, разработчик, редактор сказок, аналитик ERP, персональный помощник. Acceptance: один и тот же тестовый набор на разных профилях, отсутствие межпроектных утечек, версия профиля в журнале, изменение стиля без расширения прав.
## A2.2 — Fine-tuning Lab / локальное дообучение
- [ ] Отдельная вкладка «Fine-tuning»: base model, метод SFT/LoRA/QLoRA, лицензия, датасет, train/validation/test split, seed, rank/alpha, batch size, gradient accumulation, context length, learning rate, checkpoint, статус, метрики, остановка.
- [ ] Сначала измерить baseline, сравнить дополнительный промпт и RAG с обучением на одинаковом независимом наборе задач. Дообучать только при измеримом дефиците поведения, не ради подключения к новой системе или актуализации фактов.
- [ ] Локальный GPU 12 GB VRAM: начать с малых открытых моделей и ограниченного контекста, оценить peak VRAM, RAM, время; не обещать размер или скорость до smoke test. Экспериментировать с PEFT/LoRA/QLoRA, не полным обучением с нуля. Разделить training и inference workers, не запускать их одновременно без подтверждённого ресурсного бюджета.
- [ ] Проверка прав на датасеты/веса, дедупликация, очистка личных данных и секретов, контроль train/test contamination, локальное хранение, контроль доступа. Не использовать клиентские данные без разрешения.
- [ ] Версионируемый реестр базовых моделей и адаптеров, хэш, конфигурация, метрики baseline vs adapted, совместимость runtime, экспорт поддерживаемого формата, возврат к базовой модели. Не перезаписывать исходные веса. Приёмка: воспроизводимый небольшой эксперимент, проверка поведения/безопасности на holdout, реальные логи VRAM, результат и ограничения.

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

## A7 — Публичная витрина и закрытие исходников (обязательный release gate)
- [ ] После сборки и проверок развернуть AgentOS на Linux, проверить обе установки, подготовить безопасный демонстрационный проект с синтетическими данными. Зафиксировать release/commit, версию модели, дату и статус каждой функции.
- [ ] Сделать настоящие скриншоты каждой вкладки из запущенного приложения, а не сгенерированные изображения: обзор, интеграции, модели, токены, промпты, помощники/сценарии, fine-tuning, безопасность, сеть, установка, проекты и любые новые вкладки. Десктоп и мобильный вид; общий экран и функциональные состояния. Скриншоты необработанных ошибок не выдавать за успешное выполнение.
- [ ] Перед публикацией удалить/замаскировать реальные адреса, токены, идентификаторы, персональные и клиентские данные, пути и секреты. Только разрешённые демонстрационные материалы. Публичный case study описывает архитектуру, проверенные возможности и ограничения, без кода ядра, конфигурации или обучающих данных.
- [ ] Обновить https://musikfed.github.io/view_my_prj/agentos/ и карточку на всех 11 языковых страницах витрины. Самодостаточная галерея скриншотов, навигация, описание, при необходимости безопасная интерактивная имитация без реальных запросов. Хранить публичные картинки/HTML в view_my_prj, не использовать private raw GitHub URLs. Удалить ссылки на закрытый исходный репозиторий или заменить на пометку «исходники по согласованию»; актуализировать sitemap и CI. Проверить работу без входа в GitHub.
- [ ] После принятия скриншотов и проверки независимости публичной страницы — по явному согласованию владельца изменить видимость musikfed/agentos на private. Не менять её до этого этапа. Проверить права collaborators/apps, deploy keys, Actions и доступ владельца; сохранить резервную копию. Подтвердить private и публичную витрину отдельно.
- [ ] Важно: репозиторий сейчас public, ранний UI уже скопирован в публичный view_my_prj и его историю Git. Приватность не отзывает существующие клоны, форки, кеши и опубликованные копии. Не публиковать секреты никогда; рекомендовано перенести разработку защищаемого ядра в приватный контур раньше, если владелец согласует изменение последовательности. Не считать удаление файла из HEAD очисткой публичной истории.

## RAS — независимое автоматическое администрирование (08.12.2026)

Статус PLANNED. [Общий стандарт RAS](https://github.com/musikfed/PITOOLS_V7/blob/codex/v7-universal-browser-agent-20261203/docs/REBOOTING-AGENT-SERVICE-ROADMAP-RU.md). После физической приёмки ядра на Huananzhi.

- [ ] Определить фактический управляемый процесс, профиль полномочий, доверенный источник релизов, healthcheck и backup.
- [ ] Независимый временный oneshot-супервизор вне cgroup обслуживаемой службы, без постоянного процесса и отдельного порта по умолчанию. Проверенный кандидат, сохранение рабочей версии, переключение, запуск, healthcheck, автоматический откат при отказе. Устойчивый журнал, timeout, блокировка повторов, завершение без остаточных процессов.
- [ ] Особенности проекта: Сохранять конфигурацию, задания и сессии, проверять UI и доступность агентов/инструментов.
- [ ] Испытать успешный релиз и намеренный отказ с возвратом версии и проверкой данных; закрывать только после приёмки.
- [ ] PROD позднее: blue/green или rolling, совместимость данных, дренирование и возврат трафика; бесшовность подтверждать испытаниями.

Только дорожная карта, без изменения кода, прав и действующих служб.
