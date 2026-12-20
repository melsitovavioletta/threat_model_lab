# Моделирование угроз: оформление и оплата заказа в интернет-магазине
Практическая работа по дисциплине «Информационная безопасность бизнес-процессов».
Подход: Threat Modeling as Code (библиотека pytm), методология STRIDE.

## Запуск

```bash
pip install pytm          # установка библиотеки (+ Graphviz для DFD)
python -X utf8 order_process_model.py --report basic_template.md > report.md
python -X utf8 order_process_model.py --dfd > model.dot
dot -Tpng model.dot -o dfd.png
```

## Состав проекта

| Файл | Содержание |
|---|---|
| `order_process_model.py` | Python-модель архитектуры бизнес-процесса (pytm) |
| `basic_template.md` | Шаблон отчета для pytm |
| `report.md` | Сгенерированный отчет: findings, элементы, потоки |
| `threat_analysis.md` | Таблица анализа угроз |
| `dfd.png` | Диаграмма потоков данных (DFD) с границами доверия |
| `README.md` | Этот файл: ход работы |

## Ход работы

- Установлены: библиотека pytm (`pip install pytm`) и Graphviz для DFD
- Написан скрипт `order_process_model.py`
- Сгенерирован отчет `report.md`: `python -X utf8 order_process_model.py --report basic_template.md > report.md`
- Сгенерирована DFD: `python -X utf8 order_process_model.py --dfd > model.dot && dot -Tpng model.dot -o dfd.png`
- Отобраны 10 угроз из 224 findings. Результат: в `threat_analysis.md`

## Рефлексия

**Какой этап моделирования оказался наиболее сложным и почему?** 
Наиболее сложным оказался не запуск модели, а интерпретация сырых findings: перевод десятков техничных атак CAPEC на язык STRIDE и бизнес-последствий.

**Какие источники угроз были наименее очевидны до выполнения работы?**
Наименее очевидными источниками до работы были внутренние угрозы (инсайдер, подмена логов) и незашифрованный «доверенный» внутренний канал.



