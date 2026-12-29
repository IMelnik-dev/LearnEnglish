# LearnEnglish

## Запуск через Docker Compose

Нужны Docker и Docker Compose. Если файла `.env` ещё нет, скопируй `.env.example` в `.env` и задай `DB_PASSWORD` до первого запуска. Для существующего тома PostgreSQL сохрани прежний пароль.

Из корня проекта выполни

```bash
docker compose up -d --build --wait
```

Compose запускает PostgreSQL, применяет миграции Alembic перед стартом FastAPI и поднимает Nginx с собранным React. Порты доступны только на локальном компьютере.

- [Тренировка](http://127.0.0.1:5173/)
- [Swagger UI](http://127.0.0.1:8017/docs)

После изменения кода повтори команду запуска. Для просмотра логов используй `docker compose logs -f`. Для остановки выполни `docker compose down`. Словарь останется в томе `words`.

## Словарь

При запуске и затем раз в минуту API проверяет запас по уровням A1–C2. Если на уровне меньше 50 слов без правильного ответа, из локального каталога выбирается до 100 новых пар. Когда запас исчерпан, остаётся повторение. Один верный ответ отмечает слово для всей локальной базы. Раздельных профилей нет.

Каталог работает офлайн. Для обновления из сети выполни `poetry run python -m src.infrastructure.vocabulary.importer` и пересобери контейнеры. Импортёр сопоставляет слова по части речи и первому переводу, исключает повторы и многословные варианты. Уровень относится к английскому слову. При неоднозначном переводе словарь может отклонить допустимый синоним.

Источники каталога `src/infrastructure/vocabulary/catalog.tsv`

- [OpenRussian](https://github.com/Badestrand/russian-dictionary), русские существительные, глаголы и прилагательные с переводами. Использованы открытые CSV из репозитория.
- [The CEFR-J Wordlist Version 1.5](https://github.com/openlanguageprofiles/olp-en-cefrj), compiled by Yukio Tono, Tokyo University of Foreign Studies, © Tono Laboratory at TUFS. Уровни A1–B2.
- [Octanove Vocabulary Profile C1/C2 v1.0](https://github.com/openlanguageprofiles/olp-en-cefrj), Octanove Labs. Уровни C1–C2.

Данные OpenRussian, Octanove и полученный каталог распространяются по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Указанные права CEFR-J сохраняются.

В Swagger UI добавляй слова через `POST /words`. Заполни `russian` и `english`. Словарь хранит один перевод на слово.

Для автоматического перевода укажи в `.env` полный адрес метода [LibreTranslate](https://docs.libretranslate.com/api/operations/translate/) в `TRANSLATE_URL` и при необходимости ключ в `TRANSLATE_API_KEY`. Адрес должен быть доступен из контейнера API. Повтори команду запуска. Для тренировки по каталогу переводчик не нужен.

## Разработка без контейнеров приложений

Для локальной разработки с Python 3.12–3.14, Poetry 2 и Node.js 24 сначала останови контейнеры приложений командой `docker compose stop frontend api`. Из корня проекта выполни

```bash
docker compose up -d --wait db
poetry install
poetry run alembic upgrade head
poetry run uvicorn main:app --host 127.0.0.1 --port 8017 --reload
```

В другом терминале из корня проекта выполни

```bash
cd frontend
npm ci
npm run dev
```
