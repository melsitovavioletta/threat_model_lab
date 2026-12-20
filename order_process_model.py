#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Этап 3. Программное описание архитектуры бизнес-процесса
«Оформление и оплата заказа в интернет-магазине» с помощью pytm.

Запуск:
    python order_process_model.py --dfd > model.dot     (DFD, требуется Graphviz для рендера в картинку)
    python order_process_model.py --json model.json     (JSON-выгрузка модели)
"""
from pytm import (
    TM, Actor, Server, Datastore, Dataflow, Boundary, Classification
)

tm = TM("Модель угроз: оформление заказа в интернет-магазине")
tm.description = "Упрощённая архитектура процесса онлайн-покупки"
tm.isOrdered = True

# ---------------- Границы доверия ----------------
internet         = Boundary("Интернет (недоверенная зона)")
dmz              = Boundary("DMZ")
internal_net     = Boundary("Внутренняя сеть")
external_payment = Boundary("Внешний платёжный шлюз")

# ---------------- Акторы и компоненты ----------------
customer = Actor("Клиент (браузер)")
customer.inBoundary = internet
customer.storesSensitiveData = True
customer.classification = Classification.PUBLIC

web_app = Server("Веб-приложение (Frontend)")
web_app.inBoundary = dmz
web_app.OS = "Linux"
web_app.isHardened = False
web_app.maxAuthenticates = 10000

api_gateway = Server("API-шлюз")
api_gateway.inBoundary = internal_net
api_gateway.OS = "Linux"
api_gateway.isHardened = True

order_service = Server("Сервис заказов")
order_service.inBoundary = internal_net
order_service.OS = "Linux"
order_service.isHardened = True

payment_gateway = Server("Платёжный шлюз (внешний)")
payment_gateway.inBoundary = external_payment
payment_gateway.OS = "Linux"
payment_gateway.isHardened = True

order_db = Datastore("БД заказов (персональные данные)")
order_db.inBoundary = internal_net
order_db.isEncrypted = False
order_db.storesSensitiveData = True
order_db.classification = Classification.RESTRICTED

session_store = Datastore("Хранилище сессий (Redis)")
session_store.inBoundary = internal_net
session_store.isEncrypted = False
session_store.storesSensitiveData = True

# ---------------- Потоки данных ----------------
Dataflow(customer, web_app, "HTTP-запрос (поиск, корзина, оформление заказа)",
         protocol="HTTPS", isEncrypted=True)

Dataflow(web_app, api_gateway, "Вызов бизнес-логики",
         protocol="REST/HTTPS", isEncrypted=True)

Dataflow(api_gateway, order_service, "Создание заказа",
         protocol="gRPC", isEncrypted=True)

Dataflow(order_service, order_db, "Запись/чтение заказа",
         protocol="SQL", isEncrypted=False)

Dataflow(order_service, payment_gateway, "Инициирование платежа",
         protocol="HTTPS", isEncrypted=True)

Dataflow(payment_gateway, order_service, "Результат оплаты (callback)",
         protocol="HTTPS", isEncrypted=True)

Dataflow(web_app, session_store, "Проверка сессии",
         protocol="Redis", isEncrypted=False)

Dataflow(order_db, order_service, "Данные заказа для подтверждения",
         protocol="SQL", isEncrypted=False)

tm.process()