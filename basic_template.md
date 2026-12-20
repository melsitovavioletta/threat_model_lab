# {tm.name}

{tm.description}

## Найденные угрозы (findings)

| ID | Threat ID | Элемент | Описание угрозы | Severity |
|---|---|---|---|---|
{findings:repeat:| {{item.id}} | {{item.threat_id}} | {{item.element.name}} | {{item.description}} | {{item.severity}} |
}

## Элементы модели

{elements:repeat:- {{item.name}}
}

## Потоки данных

{dataflows:repeat:- {{item.source.name}} -&gt; {{item.sink.name}}: {{item.name}} ({{item.protocol}})
}