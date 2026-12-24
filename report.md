# Модель угроз: оформление заказа в интернет-магазине

Упрощённая архитектура процесса онлайн-покупки

## Найденные угрозы (findings)

| ID | Threat ID | Элемент | Описание угрозы | Severity |
|---|---|---|---|---|
| 1 | INP03 | Веб-приложение (Frontend) | Server Side Include (SSI) Injection | High |
| 2 | INP05 | Веб-приложение (Frontend) | Command Line Execution through SQL Injection | Very High |
| 3 | AA01 | Веб-приложение (Frontend) | Authentication Abuse/ByPass | Medium |
| 4 | DS01 | Веб-приложение (Frontend) | Excavation | Medium |
| 5 | DE02 | Веб-приложение (Frontend) | Double Encoding | Medium |
| 6 | AC01 | Веб-приложение (Frontend) | Privilege Abuse | Medium |
| 7 | DO01 | Веб-приложение (Frontend) | Flooding | Medium |
| 8 | HA01 | Веб-приложение (Frontend) | Path Traversal | Very High |
| 9 | DO02 | Веб-приложение (Frontend) | Excessive Allocation | Medium |
| 10 | INP08 | Веб-приложение (Frontend) | Format String Injection | High |
| 11 | INP09 | Веб-приложение (Frontend) | LDAP Injection | High |
| 12 | INP10 | Веб-приложение (Frontend) | Parameter Injection | Medium |
| 13 | INP11 | Веб-приложение (Frontend) | Relative Path Traversal | High |
| 14 | INP14 | Веб-приложение (Frontend) | Input Data Manipulation | Medium |
| 15 | CR03 | Веб-приложение (Frontend) | Dictionary-based Password Attack | High |
| 16 | DS03 | Веб-приложение (Frontend) | Footprinting | Very Low |
| 17 | AC06 | Веб-приложение (Frontend) | Using Malicious Files | Very High |
| 18 | HA03 | Веб-приложение (Frontend) | Web Application Fingerprinting | Low |
| 19 | SC02 | Веб-приложение (Frontend) | XSS Targeting Non-Script Elements | Very High |
| 20 | AC07 | Веб-приложение (Frontend) | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 21 | SC03 | Веб-приложение (Frontend) | Embedding Scripts within Scripts | High |
| 22 | INP16 | Веб-приложение (Frontend) | PHP Remote File Inclusion | High |
| 23 | AA02 | Веб-приложение (Frontend) | Principal Spoof | Medium |
| 24 | DS04 | Веб-приложение (Frontend) | XSS Targeting Error Pages | Medium |
| 25 | SC04 | Веб-приложение (Frontend) | XSS Using Alternate Syntax | High |
| 26 | CR05 | Веб-приложение (Frontend) | Encryption Brute Forcing | Low |
| 27 | AC08 | Веб-приложение (Frontend) | Manipulate Registry Information | Medium |
| 28 | SC05 | Веб-приложение (Frontend) | Removing Important Client Functionality | High |
| 29 | INP17 | Веб-приложение (Frontend) | XSS Using MIME Type Mismatch | Medium |
| 30 | AA03 | Веб-приложение (Frontend) | Exploitation of Trusted Credentials | High |
| 31 | AC09 | Веб-приложение (Frontend) | Functionality Misuse | Medium |
| 32 | INP18 | Веб-приложение (Frontend) | Fuzzing and observing application log data/errors for application mapping | Low |
| 33 | AA04 | Веб-приложение (Frontend) | Exploiting Trust in Client | High |
| 34 | INP19 | Веб-приложение (Frontend) | XML External Entities Blowup | Medium |
| 35 | AC11 | Веб-приложение (Frontend) | Session Credential Falsification through Manipulation | Medium |
| 36 | INP21 | Веб-приложение (Frontend) | DTD Injection | Medium |
| 37 | INP22 | Веб-приложение (Frontend) | XML Attribute Blowup | High |
| 38 | INP28 | Веб-приложение (Frontend) | XSS Targeting URI Placeholders | High |
| 39 | INP29 | Веб-приложение (Frontend) | XSS Using Doubled Characters | Medium |
| 40 | INP34 | Веб-приложение (Frontend) | SOAP Array Overflow | High |
| 41 | INP36 | Веб-приложение (Frontend) | HTTP Response Smuggling | Medium |
| 42 | INP37 | Веб-приложение (Frontend) | HTTP Request Smuggling | High |
| 43 | AC16 | Веб-приложение (Frontend) | Session Credential Falsification through Prediction | High |
| 44 | AC17 | Веб-приложение (Frontend) | Session Hijacking - ServerSide | Very High |
| 45 | INP03 | API-шлюз | Server Side Include (SSI) Injection | High |
| 46 | INP05 | API-шлюз | Command Line Execution through SQL Injection | Very High |
| 47 | AA01 | API-шлюз | Authentication Abuse/ByPass | Medium |
| 48 | DS01 | API-шлюз | Excavation | Medium |
| 49 | DE02 | API-шлюз | Double Encoding | Medium |
| 50 | AC01 | API-шлюз | Privilege Abuse | Medium |
| 51 | DO01 | API-шлюз | Flooding | Medium |
| 52 | HA01 | API-шлюз | Path Traversal | Very High |
| 53 | DO02 | API-шлюз | Excessive Allocation | Medium |
| 54 | INP08 | API-шлюз | Format String Injection | High |
| 55 | INP09 | API-шлюз | LDAP Injection | High |
| 56 | INP10 | API-шлюз | Parameter Injection | Medium |
| 57 | INP11 | API-шлюз | Relative Path Traversal | High |
| 58 | INP14 | API-шлюз | Input Data Manipulation | Medium |
| 59 | CR03 | API-шлюз | Dictionary-based Password Attack | High |
| 60 | DS03 | API-шлюз | Footprinting | Very Low |
| 61 | AC06 | API-шлюз | Using Malicious Files | Very High |
| 62 | HA03 | API-шлюз | Web Application Fingerprinting | Low |
| 63 | SC02 | API-шлюз | XSS Targeting Non-Script Elements | Very High |
| 64 | AC07 | API-шлюз | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 65 | SC03 | API-шлюз | Embedding Scripts within Scripts | High |
| 66 | INP16 | API-шлюз | PHP Remote File Inclusion | High |
| 67 | AA02 | API-шлюз | Principal Spoof | Medium |
| 68 | DS04 | API-шлюз | XSS Targeting Error Pages | Medium |
| 69 | SC04 | API-шлюз | XSS Using Alternate Syntax | High |
| 70 | CR05 | API-шлюз | Encryption Brute Forcing | Low |
| 71 | AC08 | API-шлюз | Manipulate Registry Information | Medium |
| 72 | SC05 | API-шлюз | Removing Important Client Functionality | High |
| 73 | INP17 | API-шлюз | XSS Using MIME Type Mismatch | Medium |
| 74 | AA03 | API-шлюз | Exploitation of Trusted Credentials | High |
| 75 | AC09 | API-шлюз | Functionality Misuse | Medium |
| 76 | INP18 | API-шлюз | Fuzzing and observing application log data/errors for application mapping | Low |
| 77 | AA04 | API-шлюз | Exploiting Trust in Client | High |
| 78 | INP19 | API-шлюз | XML External Entities Blowup | Medium |
| 79 | AC11 | API-шлюз | Session Credential Falsification through Manipulation | Medium |
| 80 | INP21 | API-шлюз | DTD Injection | Medium |
| 81 | INP22 | API-шлюз | XML Attribute Blowup | High |
| 82 | INP28 | API-шлюз | XSS Targeting URI Placeholders | High |
| 83 | INP29 | API-шлюз | XSS Using Doubled Characters | Medium |
| 84 | INP34 | API-шлюз | SOAP Array Overflow | High |
| 85 | INP36 | API-шлюз | HTTP Response Smuggling | Medium |
| 86 | INP37 | API-шлюз | HTTP Request Smuggling | High |
| 87 | AC16 | API-шлюз | Session Credential Falsification through Prediction | High |
| 88 | AC17 | API-шлюз | Session Hijacking - ServerSide | Very High |
| 89 | INP03 | Сервис заказов | Server Side Include (SSI) Injection | High |
| 90 | INP05 | Сервис заказов | Command Line Execution through SQL Injection | Very High |
| 91 | AA01 | Сервис заказов | Authentication Abuse/ByPass | Medium |
| 92 | DS01 | Сервис заказов | Excavation | Medium |
| 93 | DE02 | Сервис заказов | Double Encoding | Medium |
| 94 | AC01 | Сервис заказов | Privilege Abuse | Medium |
| 95 | DO01 | Сервис заказов | Flooding | Medium |
| 96 | HA01 | Сервис заказов | Path Traversal | Very High |
| 97 | DO02 | Сервис заказов | Excessive Allocation | Medium |
| 98 | INP08 | Сервис заказов | Format String Injection | High |
| 99 | INP09 | Сервис заказов | LDAP Injection | High |
| 100 | INP10 | Сервис заказов | Parameter Injection | Medium |
| 101 | INP11 | Сервис заказов | Relative Path Traversal | High |
| 102 | INP14 | Сервис заказов | Input Data Manipulation | Medium |
| 103 | CR03 | Сервис заказов | Dictionary-based Password Attack | High |
| 104 | DS03 | Сервис заказов | Footprinting | Very Low |
| 105 | AC06 | Сервис заказов | Using Malicious Files | Very High |
| 106 | HA03 | Сервис заказов | Web Application Fingerprinting | Low |
| 107 | SC02 | Сервис заказов | XSS Targeting Non-Script Elements | Very High |
| 108 | AC07 | Сервис заказов | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 109 | SC03 | Сервис заказов | Embedding Scripts within Scripts | High |
| 110 | INP16 | Сервис заказов | PHP Remote File Inclusion | High |
| 111 | AA02 | Сервис заказов | Principal Spoof | Medium |
| 112 | DS04 | Сервис заказов | XSS Targeting Error Pages | Medium |
| 113 | SC04 | Сервис заказов | XSS Using Alternate Syntax | High |
| 114 | CR05 | Сервис заказов | Encryption Brute Forcing | Low |
| 115 | AC08 | Сервис заказов | Manipulate Registry Information | Medium |
| 116 | SC05 | Сервис заказов | Removing Important Client Functionality | High |
| 117 | INP17 | Сервис заказов | XSS Using MIME Type Mismatch | Medium |
| 118 | AA03 | Сервис заказов | Exploitation of Trusted Credentials | High |
| 119 | AC09 | Сервис заказов | Functionality Misuse | Medium |
| 120 | INP18 | Сервис заказов | Fuzzing and observing application log data/errors for application mapping | Low |
| 121 | AA04 | Сервис заказов | Exploiting Trust in Client | High |
| 122 | INP19 | Сервис заказов | XML External Entities Blowup | Medium |
| 123 | AC11 | Сервис заказов | Session Credential Falsification through Manipulation | Medium |
| 124 | INP21 | Сервис заказов | DTD Injection | Medium |
| 125 | INP22 | Сервис заказов | XML Attribute Blowup | High |
| 126 | INP28 | Сервис заказов | XSS Targeting URI Placeholders | High |
| 127 | INP29 | Сервис заказов | XSS Using Doubled Characters | Medium |
| 128 | INP34 | Сервис заказов | SOAP Array Overflow | High |
| 129 | INP36 | Сервис заказов | HTTP Response Smuggling | Medium |
| 130 | INP37 | Сервис заказов | HTTP Request Smuggling | High |
| 131 | AC16 | Сервис заказов | Session Credential Falsification through Prediction | High |
| 132 | AC17 | Сервис заказов | Session Hijacking - ServerSide | Very High |
| 133 | INP03 | Платёжный шлюз (внешний) | Server Side Include (SSI) Injection | High |
| 134 | INP05 | Платёжный шлюз (внешний) | Command Line Execution through SQL Injection | Very High |
| 135 | AA01 | Платёжный шлюз (внешний) | Authentication Abuse/ByPass | Medium |
| 136 | DS01 | Платёжный шлюз (внешний) | Excavation | Medium |
| 137 | DE02 | Платёжный шлюз (внешний) | Double Encoding | Medium |
| 138 | AC01 | Платёжный шлюз (внешний) | Privilege Abuse | Medium |
| 139 | DO01 | Платёжный шлюз (внешний) | Flooding | Medium |
| 140 | HA01 | Платёжный шлюз (внешний) | Path Traversal | Very High |
| 141 | DO02 | Платёжный шлюз (внешний) | Excessive Allocation | Medium |
| 142 | INP08 | Платёжный шлюз (внешний) | Format String Injection | High |
| 143 | INP09 | Платёжный шлюз (внешний) | LDAP Injection | High |
| 144 | INP10 | Платёжный шлюз (внешний) | Parameter Injection | Medium |
| 145 | INP11 | Платёжный шлюз (внешний) | Relative Path Traversal | High |
| 146 | INP14 | Платёжный шлюз (внешний) | Input Data Manipulation | Medium |
| 147 | CR03 | Платёжный шлюз (внешний) | Dictionary-based Password Attack | High |
| 148 | DS03 | Платёжный шлюз (внешний) | Footprinting | Very Low |
| 149 | AC06 | Платёжный шлюз (внешний) | Using Malicious Files | Very High |
| 150 | HA03 | Платёжный шлюз (внешний) | Web Application Fingerprinting | Low |
| 151 | SC02 | Платёжный шлюз (внешний) | XSS Targeting Non-Script Elements | Very High |
| 152 | AC07 | Платёжный шлюз (внешний) | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 153 | SC03 | Платёжный шлюз (внешний) | Embedding Scripts within Scripts | High |
| 154 | INP16 | Платёжный шлюз (внешний) | PHP Remote File Inclusion | High |
| 155 | AA02 | Платёжный шлюз (внешний) | Principal Spoof | Medium |
| 156 | DS04 | Платёжный шлюз (внешний) | XSS Targeting Error Pages | Medium |
| 157 | SC04 | Платёжный шлюз (внешний) | XSS Using Alternate Syntax | High |
| 158 | CR05 | Платёжный шлюз (внешний) | Encryption Brute Forcing | Low |
| 159 | AC08 | Платёжный шлюз (внешний) | Manipulate Registry Information | Medium |
| 160 | SC05 | Платёжный шлюз (внешний) | Removing Important Client Functionality | High |
| 161 | INP17 | Платёжный шлюз (внешний) | XSS Using MIME Type Mismatch | Medium |
| 162 | AA03 | Платёжный шлюз (внешний) | Exploitation of Trusted Credentials | High |
| 163 | AC09 | Платёжный шлюз (внешний) | Functionality Misuse | Medium |
| 164 | INP18 | Платёжный шлюз (внешний) | Fuzzing and observing application log data/errors for application mapping | Low |
| 165 | AA04 | Платёжный шлюз (внешний) | Exploiting Trust in Client | High |
| 166 | INP19 | Платёжный шлюз (внешний) | XML External Entities Blowup | Medium |
| 167 | AC11 | Платёжный шлюз (внешний) | Session Credential Falsification through Manipulation | Medium |
| 168 | INP21 | Платёжный шлюз (внешний) | DTD Injection | Medium |
| 169 | INP22 | Платёжный шлюз (внешний) | XML Attribute Blowup | High |
| 170 | INP28 | Платёжный шлюз (внешний) | XSS Targeting URI Placeholders | High |
| 171 | INP29 | Платёжный шлюз (внешний) | XSS Using Doubled Characters | Medium |
| 172 | INP34 | Платёжный шлюз (внешний) | SOAP Array Overflow | High |
| 173 | INP36 | Платёжный шлюз (внешний) | HTTP Response Smuggling | Medium |
| 174 | INP37 | Платёжный шлюз (внешний) | HTTP Request Smuggling | High |
| 175 | AC16 | Платёжный шлюз (внешний) | Session Credential Falsification through Prediction | High |
| 176 | AC17 | Платёжный шлюз (внешний) | Session Hijacking - ServerSide | Very High |
| 177 | AC01 | БД заказов (персональные данные) | Privilege Abuse | Medium |
| 178 | DO02 | БД заказов (персональные данные) | Excessive Allocation | Medium |
| 179 | CR05 | БД заказов (персональные данные) | Encryption Brute Forcing | Low |
| 180 | DE04 | БД заказов (персональные данные) | Audit Log Manipulation | High |
| 181 | AC01 | Хранилище сессий (Redis) | Privilege Abuse | Medium |
| 182 | DO02 | Хранилище сессий (Redis) | Excessive Allocation | Medium |
| 183 | CR05 | Хранилище сессий (Redis) | Encryption Brute Forcing | Low |
| 184 | DE04 | Хранилище сессий (Redis) | Audit Log Manipulation | High |
| 185 | DE01 | HTTP-запрос (поиск, корзина, оформление заказа) | Interception | Medium |
| 186 | AC05 | HTTP-запрос (поиск, корзина, оформление заказа) | Content Spoofing | Medium |
| 187 | DE03 | HTTP-запрос (поиск, корзина, оформление заказа) | Sniffing Attacks | Medium |
| 188 | CR06 | HTTP-запрос (поиск, корзина, оформление заказа) | Communication Channel Manipulation | High |
| 189 | CR08 | HTTP-запрос (поиск, корзина, оформление заказа) | Client-Server Protocol Manipulation | Medium |
| 190 | DE01 | Вызов бизнес-логики | Interception | Medium |
| 191 | AC05 | Вызов бизнес-логики | Content Spoofing | Medium |
| 192 | DE03 | Вызов бизнес-логики | Sniffing Attacks | Medium |
| 193 | CR06 | Вызов бизнес-логики | Communication Channel Manipulation | High |
| 194 | CR08 | Вызов бизнес-логики | Client-Server Protocol Manipulation | Medium |
| 195 | DE01 | Создание заказа | Interception | Medium |
| 196 | AC05 | Создание заказа | Content Spoofing | Medium |
| 197 | DE03 | Создание заказа | Sniffing Attacks | Medium |
| 198 | CR06 | Создание заказа | Communication Channel Manipulation | High |
| 199 | CR08 | Создание заказа | Client-Server Protocol Manipulation | Medium |
| 200 | DE01 | Запись/чтение заказа | Interception | Medium |
| 201 | AC05 | Запись/чтение заказа | Content Spoofing | Medium |
| 202 | DE03 | Запись/чтение заказа | Sniffing Attacks | Medium |
| 203 | CR06 | Запись/чтение заказа | Communication Channel Manipulation | High |
| 204 | CR08 | Запись/чтение заказа | Client-Server Protocol Manipulation | Medium |
| 205 | DE01 | Инициирование платежа | Interception | Medium |
| 206 | AC05 | Инициирование платежа | Content Spoofing | Medium |
| 207 | DE03 | Инициирование платежа | Sniffing Attacks | Medium |
| 208 | CR06 | Инициирование платежа | Communication Channel Manipulation | High |
| 209 | CR08 | Инициирование платежа | Client-Server Protocol Manipulation | Medium |
| 210 | DE01 | Результат оплаты (callback) | Interception | Medium |
| 211 | AC05 | Результат оплаты (callback) | Content Spoofing | Medium |
| 212 | DE03 | Результат оплаты (callback) | Sniffing Attacks | Medium |
| 213 | CR06 | Результат оплаты (callback) | Communication Channel Manipulation | High |
| 214 | CR08 | Результат оплаты (callback) | Client-Server Protocol Manipulation | Medium |
| 215 | DE01 | Проверка сессии | Interception | Medium |
| 216 | AC05 | Проверка сессии | Content Spoofing | Medium |
| 217 | DE03 | Проверка сессии | Sniffing Attacks | Medium |
| 218 | CR06 | Проверка сессии | Communication Channel Manipulation | High |
| 219 | CR08 | Проверка сессии | Client-Server Protocol Manipulation | Medium |
| 220 | DE01 | Данные заказа для подтверждения | Interception | Medium |
| 221 | AC05 | Данные заказа для подтверждения | Content Spoofing | Medium |
| 222 | DE03 | Данные заказа для подтверждения | Sniffing Attacks | Medium |
| 223 | CR06 | Данные заказа для подтверждения | Communication Channel Manipulation | High |
| 224 | CR08 | Данные заказа для подтверждения | Client-Server Protocol Manipulation | Medium |


## Элементы модели

- Интернет (недоверенная зона)
- DMZ
- Внутренняя сеть
- Внешний платёжный шлюз
- Клиент (браузер)
- Веб-приложение (Frontend)
- API-шлюз
- Сервис заказов
- Платёжный шлюз (внешний)
- БД заказов (персональные данные)
- Хранилище сессий (Redis)
- HTTP-запрос (поиск, корзина, оформление заказа)
- Вызов бизнес-логики
- Создание заказа
- Запись/чтение заказа
- Инициирование платежа
- Результат оплаты (callback)
- Проверка сессии
- Данные заказа для подтверждения


## Потоки данных

- Клиент (браузер) -&gt; Веб-приложение (Frontend): HTTP-запрос (поиск, корзина, оформление заказа) ()
- Веб-приложение (Frontend) -&gt; API-шлюз: Вызов бизнес-логики ()
- API-шлюз -&gt; Сервис заказов: Создание заказа ()
- Сервис заказов -&gt; БД заказов (персональные данные): Запись/чтение заказа ()
- Сервис заказов -&gt; Платёжный шлюз (внешний): Инициирование платежа ()
- Платёжный шлюз (внешний) -&gt; Сервис заказов: Результат оплаты (callback) ()
- Веб-приложение (Frontend) -&gt; Хранилище сессий (Redis): Проверка сессии ()
- БД заказов (персональные данные) -&gt; Сервис заказов: Данные заказа для подтверждения ()

# Модель угроз: оформление заказа в интернет-магазине

Упрощённая архитектура процесса онлайн-покупки

## Найденные угрозы (findings)

| ID | Threat ID | Элемент | Описание угрозы | Severity |
|---|---|---|---|---|
| 1 | INP03 | Веб-приложение (Frontend) | Server Side Include (SSI) Injection | High |
| 2 | INP05 | Веб-приложение (Frontend) | Command Line Execution through SQL Injection | Very High |
| 3 | AA01 | Веб-приложение (Frontend) | Authentication Abuse/ByPass | Medium |
| 4 | DS01 | Веб-приложение (Frontend) | Excavation | Medium |
| 5 | DE02 | Веб-приложение (Frontend) | Double Encoding | Medium |
| 6 | AC01 | Веб-приложение (Frontend) | Privilege Abuse | Medium |
| 7 | DO01 | Веб-приложение (Frontend) | Flooding | Medium |
| 8 | HA01 | Веб-приложение (Frontend) | Path Traversal | Very High |
| 9 | DO02 | Веб-приложение (Frontend) | Excessive Allocation | Medium |
| 10 | INP08 | Веб-приложение (Frontend) | Format String Injection | High |
| 11 | INP09 | Веб-приложение (Frontend) | LDAP Injection | High |
| 12 | INP10 | Веб-приложение (Frontend) | Parameter Injection | Medium |
| 13 | INP11 | Веб-приложение (Frontend) | Relative Path Traversal | High |
| 14 | INP14 | Веб-приложение (Frontend) | Input Data Manipulation | Medium |
| 15 | CR03 | Веб-приложение (Frontend) | Dictionary-based Password Attack | High |
| 16 | DS03 | Веб-приложение (Frontend) | Footprinting | Very Low |
| 17 | AC06 | Веб-приложение (Frontend) | Using Malicious Files | Very High |
| 18 | HA03 | Веб-приложение (Frontend) | Web Application Fingerprinting | Low |
| 19 | SC02 | Веб-приложение (Frontend) | XSS Targeting Non-Script Elements | Very High |
| 20 | AC07 | Веб-приложение (Frontend) | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 21 | SC03 | Веб-приложение (Frontend) | Embedding Scripts within Scripts | High |
| 22 | INP16 | Веб-приложение (Frontend) | PHP Remote File Inclusion | High |
| 23 | AA02 | Веб-приложение (Frontend) | Principal Spoof | Medium |
| 24 | DS04 | Веб-приложение (Frontend) | XSS Targeting Error Pages | Medium |
| 25 | SC04 | Веб-приложение (Frontend) | XSS Using Alternate Syntax | High |
| 26 | CR05 | Веб-приложение (Frontend) | Encryption Brute Forcing | Low |
| 27 | AC08 | Веб-приложение (Frontend) | Manipulate Registry Information | Medium |
| 28 | SC05 | Веб-приложение (Frontend) | Removing Important Client Functionality | High |
| 29 | INP17 | Веб-приложение (Frontend) | XSS Using MIME Type Mismatch | Medium |
| 30 | AA03 | Веб-приложение (Frontend) | Exploitation of Trusted Credentials | High |
| 31 | AC09 | Веб-приложение (Frontend) | Functionality Misuse | Medium |
| 32 | INP18 | Веб-приложение (Frontend) | Fuzzing and observing application log data/errors for application mapping | Low |
| 33 | AA04 | Веб-приложение (Frontend) | Exploiting Trust in Client | High |
| 34 | INP19 | Веб-приложение (Frontend) | XML External Entities Blowup | Medium |
| 35 | AC11 | Веб-приложение (Frontend) | Session Credential Falsification through Manipulation | Medium |
| 36 | INP21 | Веб-приложение (Frontend) | DTD Injection | Medium |
| 37 | INP22 | Веб-приложение (Frontend) | XML Attribute Blowup | High |
| 38 | INP28 | Веб-приложение (Frontend) | XSS Targeting URI Placeholders | High |
| 39 | INP29 | Веб-приложение (Frontend) | XSS Using Doubled Characters | Medium |
| 40 | INP34 | Веб-приложение (Frontend) | SOAP Array Overflow | High |
| 41 | INP36 | Веб-приложение (Frontend) | HTTP Response Smuggling | Medium |
| 42 | INP37 | Веб-приложение (Frontend) | HTTP Request Smuggling | High |
| 43 | AC16 | Веб-приложение (Frontend) | Session Credential Falsification through Prediction | High |
| 44 | AC17 | Веб-приложение (Frontend) | Session Hijacking - ServerSide | Very High |
| 45 | INP03 | API-шлюз | Server Side Include (SSI) Injection | High |
| 46 | INP05 | API-шлюз | Command Line Execution through SQL Injection | Very High |
| 47 | AA01 | API-шлюз | Authentication Abuse/ByPass | Medium |
| 48 | DS01 | API-шлюз | Excavation | Medium |
| 49 | DE02 | API-шлюз | Double Encoding | Medium |
| 50 | AC01 | API-шлюз | Privilege Abuse | Medium |
| 51 | DO01 | API-шлюз | Flooding | Medium |
| 52 | HA01 | API-шлюз | Path Traversal | Very High |
| 53 | DO02 | API-шлюз | Excessive Allocation | Medium |
| 54 | INP08 | API-шлюз | Format String Injection | High |
| 55 | INP09 | API-шлюз | LDAP Injection | High |
| 56 | INP10 | API-шлюз | Parameter Injection | Medium |
| 57 | INP11 | API-шлюз | Relative Path Traversal | High |
| 58 | INP14 | API-шлюз | Input Data Manipulation | Medium |
| 59 | CR03 | API-шлюз | Dictionary-based Password Attack | High |
| 60 | DS03 | API-шлюз | Footprinting | Very Low |
| 61 | AC06 | API-шлюз | Using Malicious Files | Very High |
| 62 | HA03 | API-шлюз | Web Application Fingerprinting | Low |
| 63 | SC02 | API-шлюз | XSS Targeting Non-Script Elements | Very High |
| 64 | AC07 | API-шлюз | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 65 | SC03 | API-шлюз | Embedding Scripts within Scripts | High |
| 66 | INP16 | API-шлюз | PHP Remote File Inclusion | High |
| 67 | AA02 | API-шлюз | Principal Spoof | Medium |
| 68 | DS04 | API-шлюз | XSS Targeting Error Pages | Medium |
| 69 | SC04 | API-шлюз | XSS Using Alternate Syntax | High |
| 70 | CR05 | API-шлюз | Encryption Brute Forcing | Low |
| 71 | AC08 | API-шлюз | Manipulate Registry Information | Medium |
| 72 | SC05 | API-шлюз | Removing Important Client Functionality | High |
| 73 | INP17 | API-шлюз | XSS Using MIME Type Mismatch | Medium |
| 74 | AA03 | API-шлюз | Exploitation of Trusted Credentials | High |
| 75 | AC09 | API-шлюз | Functionality Misuse | Medium |
| 76 | INP18 | API-шлюз | Fuzzing and observing application log data/errors for application mapping | Low |
| 77 | AA04 | API-шлюз | Exploiting Trust in Client | High |
| 78 | INP19 | API-шлюз | XML External Entities Blowup | Medium |
| 79 | AC11 | API-шлюз | Session Credential Falsification through Manipulation | Medium |
| 80 | INP21 | API-шлюз | DTD Injection | Medium |
| 81 | INP22 | API-шлюз | XML Attribute Blowup | High |
| 82 | INP28 | API-шлюз | XSS Targeting URI Placeholders | High |
| 83 | INP29 | API-шлюз | XSS Using Doubled Characters | Medium |
| 84 | INP34 | API-шлюз | SOAP Array Overflow | High |
| 85 | INP36 | API-шлюз | HTTP Response Smuggling | Medium |
| 86 | INP37 | API-шлюз | HTTP Request Smuggling | High |
| 87 | AC16 | API-шлюз | Session Credential Falsification through Prediction | High |
| 88 | AC17 | API-шлюз | Session Hijacking - ServerSide | Very High |
| 89 | INP03 | Сервис заказов | Server Side Include (SSI) Injection | High |
| 90 | INP05 | Сервис заказов | Command Line Execution through SQL Injection | Very High |
| 91 | AA01 | Сервис заказов | Authentication Abuse/ByPass | Medium |
| 92 | DS01 | Сервис заказов | Excavation | Medium |
| 93 | DE02 | Сервис заказов | Double Encoding | Medium |
| 94 | AC01 | Сервис заказов | Privilege Abuse | Medium |
| 95 | DO01 | Сервис заказов | Flooding | Medium |
| 96 | HA01 | Сервис заказов | Path Traversal | Very High |
| 97 | DO02 | Сервис заказов | Excessive Allocation | Medium |
| 98 | INP08 | Сервис заказов | Format String Injection | High |
| 99 | INP09 | Сервис заказов | LDAP Injection | High |
| 100 | INP10 | Сервис заказов | Parameter Injection | Medium |
| 101 | INP11 | Сервис заказов | Relative Path Traversal | High |
| 102 | INP14 | Сервис заказов | Input Data Manipulation | Medium |
| 103 | CR03 | Сервис заказов | Dictionary-based Password Attack | High |
| 104 | DS03 | Сервис заказов | Footprinting | Very Low |
| 105 | AC06 | Сервис заказов | Using Malicious Files | Very High |
| 106 | HA03 | Сервис заказов | Web Application Fingerprinting | Low |
| 107 | SC02 | Сервис заказов | XSS Targeting Non-Script Elements | Very High |
| 108 | AC07 | Сервис заказов | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 109 | SC03 | Сервис заказов | Embedding Scripts within Scripts | High |
| 110 | INP16 | Сервис заказов | PHP Remote File Inclusion | High |
| 111 | AA02 | Сервис заказов | Principal Spoof | Medium |
| 112 | DS04 | Сервис заказов | XSS Targeting Error Pages | Medium |
| 113 | SC04 | Сервис заказов | XSS Using Alternate Syntax | High |
| 114 | CR05 | Сервис заказов | Encryption Brute Forcing | Low |
| 115 | AC08 | Сервис заказов | Manipulate Registry Information | Medium |
| 116 | SC05 | Сервис заказов | Removing Important Client Functionality | High |
| 117 | INP17 | Сервис заказов | XSS Using MIME Type Mismatch | Medium |
| 118 | AA03 | Сервис заказов | Exploitation of Trusted Credentials | High |
| 119 | AC09 | Сервис заказов | Functionality Misuse | Medium |
| 120 | INP18 | Сервис заказов | Fuzzing and observing application log data/errors for application mapping | Low |
| 121 | AA04 | Сервис заказов | Exploiting Trust in Client | High |
| 122 | INP19 | Сервис заказов | XML External Entities Blowup | Medium |
| 123 | AC11 | Сервис заказов | Session Credential Falsification through Manipulation | Medium |
| 124 | INP21 | Сервис заказов | DTD Injection | Medium |
| 125 | INP22 | Сервис заказов | XML Attribute Blowup | High |
| 126 | INP28 | Сервис заказов | XSS Targeting URI Placeholders | High |
| 127 | INP29 | Сервис заказов | XSS Using Doubled Characters | Medium |
| 128 | INP34 | Сервис заказов | SOAP Array Overflow | High |
| 129 | INP36 | Сервис заказов | HTTP Response Smuggling | Medium |
| 130 | INP37 | Сервис заказов | HTTP Request Smuggling | High |
| 131 | AC16 | Сервис заказов | Session Credential Falsification through Prediction | High |
| 132 | AC17 | Сервис заказов | Session Hijacking - ServerSide | Very High |
| 133 | INP03 | Платёжный шлюз (внешний) | Server Side Include (SSI) Injection | High |
| 134 | INP05 | Платёжный шлюз (внешний) | Command Line Execution through SQL Injection | Very High |
| 135 | AA01 | Платёжный шлюз (внешний) | Authentication Abuse/ByPass | Medium |
| 136 | DS01 | Платёжный шлюз (внешний) | Excavation | Medium |
| 137 | DE02 | Платёжный шлюз (внешний) | Double Encoding | Medium |
| 138 | AC01 | Платёжный шлюз (внешний) | Privilege Abuse | Medium |
| 139 | DO01 | Платёжный шлюз (внешний) | Flooding | Medium |
| 140 | HA01 | Платёжный шлюз (внешний) | Path Traversal | Very High |
| 141 | DO02 | Платёжный шлюз (внешний) | Excessive Allocation | Medium |
| 142 | INP08 | Платёжный шлюз (внешний) | Format String Injection | High |
| 143 | INP09 | Платёжный шлюз (внешний) | LDAP Injection | High |
| 144 | INP10 | Платёжный шлюз (внешний) | Parameter Injection | Medium |
| 145 | INP11 | Платёжный шлюз (внешний) | Relative Path Traversal | High |
| 146 | INP14 | Платёжный шлюз (внешний) | Input Data Manipulation | Medium |
| 147 | CR03 | Платёжный шлюз (внешний) | Dictionary-based Password Attack | High |
| 148 | DS03 | Платёжный шлюз (внешний) | Footprinting | Very Low |
| 149 | AC06 | Платёжный шлюз (внешний) | Using Malicious Files | Very High |
| 150 | HA03 | Платёжный шлюз (внешний) | Web Application Fingerprinting | Low |
| 151 | SC02 | Платёжный шлюз (внешний) | XSS Targeting Non-Script Elements | Very High |
| 152 | AC07 | Платёжный шлюз (внешний) | Exploiting Incorrectly Configured Access Control Security Levels | Medium |
| 153 | SC03 | Платёжный шлюз (внешний) | Embedding Scripts within Scripts | High |
| 154 | INP16 | Платёжный шлюз (внешний) | PHP Remote File Inclusion | High |
| 155 | AA02 | Платёжный шлюз (внешний) | Principal Spoof | Medium |
| 156 | DS04 | Платёжный шлюз (внешний) | XSS Targeting Error Pages | Medium |
| 157 | SC04 | Платёжный шлюз (внешний) | XSS Using Alternate Syntax | High |
| 158 | CR05 | Платёжный шлюз (внешний) | Encryption Brute Forcing | Low |
| 159 | AC08 | Платёжный шлюз (внешний) | Manipulate Registry Information | Medium |
| 160 | SC05 | Платёжный шлюз (внешний) | Removing Important Client Functionality | High |
| 161 | INP17 | Платёжный шлюз (внешний) | XSS Using MIME Type Mismatch | Medium |
| 162 | AA03 | Платёжный шлюз (внешний) | Exploitation of Trusted Credentials | High |
| 163 | AC09 | Платёжный шлюз (внешний) | Functionality Misuse | Medium |
| 164 | INP18 | Платёжный шлюз (внешний) | Fuzzing and observing application log data/errors for application mapping | Low |
| 165 | AA04 | Платёжный шлюз (внешний) | Exploiting Trust in Client | High |
| 166 | INP19 | Платёжный шлюз (внешний) | XML External Entities Blowup | Medium |
| 167 | AC11 | Платёжный шлюз (внешний) | Session Credential Falsification through Manipulation | Medium |
| 168 | INP21 | Платёжный шлюз (внешний) | DTD Injection | Medium |
| 169 | INP22 | Платёжный шлюз (внешний) | XML Attribute Blowup | High |
| 170 | INP28 | Платёжный шлюз (внешний) | XSS Targeting URI Placeholders | High |
| 171 | INP29 | Платёжный шлюз (внешний) | XSS Using Doubled Characters | Medium |
| 172 | INP34 | Платёжный шлюз (внешний) | SOAP Array Overflow | High |
| 173 | INP36 | Платёжный шлюз (внешний) | HTTP Response Smuggling | Medium |
| 174 | INP37 | Платёжный шлюз (внешний) | HTTP Request Smuggling | High |
| 175 | AC16 | Платёжный шлюз (внешний) | Session Credential Falsification through Prediction | High |
| 176 | AC17 | Платёжный шлюз (внешний) | Session Hijacking - ServerSide | Very High |
| 177 | AC01 | БД заказов (персональные данные) | Privilege Abuse | Medium |
| 178 | DO02 | БД заказов (персональные данные) | Excessive Allocation | Medium |
| 179 | CR05 | БД заказов (персональные данные) | Encryption Brute Forcing | Low |
| 180 | DE04 | БД заказов (персональные данные) | Audit Log Manipulation | High |
| 181 | AC01 | Хранилище сессий (Redis) | Privilege Abuse | Medium |
| 182 | DO02 | Хранилище сессий (Redis) | Excessive Allocation | Medium |
| 183 | CR05 | Хранилище сессий (Redis) | Encryption Brute Forcing | Low |
| 184 | DE04 | Хранилище сессий (Redis) | Audit Log Manipulation | High |
| 185 | DE01 | HTTP-запрос (поиск, корзина, оформление заказа) | Interception | Medium |
| 186 | AC05 | HTTP-запрос (поиск, корзина, оформление заказа) | Content Spoofing | Medium |
| 187 | DE03 | HTTP-запрос (поиск, корзина, оформление заказа) | Sniffing Attacks | Medium |
| 188 | CR06 | HTTP-запрос (поиск, корзина, оформление заказа) | Communication Channel Manipulation | High |
| 189 | CR08 | HTTP-запрос (поиск, корзина, оформление заказа) | Client-Server Protocol Manipulation | Medium |
| 190 | DE01 | Вызов бизнес-логики | Interception | Medium |
| 191 | AC05 | Вызов бизнес-логики | Content Spoofing | Medium |
| 192 | DE03 | Вызов бизнес-логики | Sniffing Attacks | Medium |
| 193 | CR06 | Вызов бизнес-логики | Communication Channel Manipulation | High |
| 194 | CR08 | Вызов бизнес-логики | Client-Server Protocol Manipulation | Medium |
| 195 | DE01 | Создание заказа | Interception | Medium |
| 196 | AC05 | Создание заказа | Content Spoofing | Medium |
| 197 | DE03 | Создание заказа | Sniffing Attacks | Medium |
| 198 | CR06 | Создание заказа | Communication Channel Manipulation | High |
| 199 | CR08 | Создание заказа | Client-Server Protocol Manipulation | Medium |
| 200 | DE01 | Запись/чтение заказа | Interception | Medium |
| 201 | AC05 | Запись/чтение заказа | Content Spoofing | Medium |
| 202 | DE03 | Запись/чтение заказа | Sniffing Attacks | Medium |
| 203 | CR06 | Запись/чтение заказа | Communication Channel Manipulation | High |
| 204 | CR08 | Запись/чтение заказа | Client-Server Protocol Manipulation | Medium |
| 205 | DE01 | Инициирование платежа | Interception | Medium |
| 206 | AC05 | Инициирование платежа | Content Spoofing | Medium |
| 207 | DE03 | Инициирование платежа | Sniffing Attacks | Medium |
| 208 | CR06 | Инициирование платежа | Communication Channel Manipulation | High |
| 209 | CR08 | Инициирование платежа | Client-Server Protocol Manipulation | Medium |
| 210 | DE01 | Результат оплаты (callback) | Interception | Medium |
| 211 | AC05 | Результат оплаты (callback) | Content Spoofing | Medium |
| 212 | DE03 | Результат оплаты (callback) | Sniffing Attacks | Medium |
| 213 | CR06 | Результат оплаты (callback) | Communication Channel Manipulation | High |
| 214 | CR08 | Результат оплаты (callback) | Client-Server Protocol Manipulation | Medium |
| 215 | DE01 | Проверка сессии | Interception | Medium |
| 216 | AC05 | Проверка сессии | Content Spoofing | Medium |
| 217 | DE03 | Проверка сессии | Sniffing Attacks | Medium |
| 218 | CR06 | Проверка сессии | Communication Channel Manipulation | High |
| 219 | CR08 | Проверка сессии | Client-Server Protocol Manipulation | Medium |
| 220 | DE01 | Данные заказа для подтверждения | Interception | Medium |
| 221 | AC05 | Данные заказа для подтверждения | Content Spoofing | Medium |
| 222 | DE03 | Данные заказа для подтверждения | Sniffing Attacks | Medium |
| 223 | CR06 | Данные заказа для подтверждения | Communication Channel Manipulation | High |
| 224 | CR08 | Данные заказа для подтверждения | Client-Server Protocol Manipulation | Medium |


## Элементы модели

- Интернет (недоверенная зона)
- DMZ
- Внутренняя сеть
- Внешний платёжный шлюз
- Клиент (браузер)
- Веб-приложение (Frontend)
- API-шлюз
- Сервис заказов
- Платёжный шлюз (внешний)
- БД заказов (персональные данные)
- Хранилище сессий (Redis)
- HTTP-запрос (поиск, корзина, оформление заказа)
- Вызов бизнес-логики
- Создание заказа
- Запись/чтение заказа
- Инициирование платежа
- Результат оплаты (callback)
- Проверка сессии
- Данные заказа для подтверждения


## Потоки данных

- Клиент (браузер) -&gt; Веб-приложение (Frontend): HTTP-запрос (поиск, корзина, оформление заказа) ()
- Веб-приложение (Frontend) -&gt; API-шлюз: Вызов бизнес-логики ()
- API-шлюз -&gt; Сервис заказов: Создание заказа ()
- Сервис заказов -&gt; БД заказов (персональные данные): Запись/чтение заказа ()
- Сервис заказов -&gt; Платёжный шлюз (внешний): Инициирование платежа ()
- Платёжный шлюз (внешний) -&gt; Сервис заказов: Результат оплаты (callback) ()
- Веб-приложение (Frontend) -&gt; Хранилище сессий (Redis): Проверка сессии ()
- БД заказов (персональные данные) -&gt; Сервис заказов: Данные заказа для подтверждения ()