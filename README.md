# Дневник настроения (Mood Tracker)

Простое консольное приложение на Python, которое позволяет записывать оценки прошедшего дня (от 1 до 5), добавлять комментарии и смотреть статистику. Данные сохраняются в файл _mood.json.
_

## Требования

- Установленный [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows/macOS).

## Как развернуть и запустить

1. Склонируйте репозиторий в папку lab_mood:

   git clone <https://github.com/juunaarrr/mood-tracker>
   
   cd <ваш путь> до lab_mood

3. Убедитесь, что Docker Desktop запущен (статус «Engine running»).
3.Запустите приложение в контейнере:

Windows (PowerShell):

  docker run -it --rm -v "${PWD}:/app" -w /app python:3.12-slim python mood.py 

4.Следуйте инструкциям в терминале:

1 — добавить запись (оценка 1–5 + комментарий);
2 — показать статистику;
3 — выйти.
