#!/usr/bin/python3

import cgi
import json
import db_utils

print("Content-Type: text/html\n")

param = cgi.FieldStorage()
goods = param.getfirst("goods", "") # "["-1", "-3"]" - JSON
# JSON - list

goods = json.loads(goods)

sql = "SELECT * FROM product WHERE id IN ("

for i in goods:
    id = i[1:]
    sql += id
    if i != goods[-1]:
        sql += ","

sql += ")"

res = db_utils.select(sql)

html = '<table border=1 align="center" width=400>'
for record in res:
    html += "<tr>";
    for column in record:
        html += "<td>" + str(column) + "</td>";

    html += "</tr>";
html += "</table>";

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Корзина</title>
    <script>
        function getModal() {
            document.getElementById('modal').showModal();
        }
        
    </script>
</head>
<body>
""")

print(html)

print("""
<button onclick="getModal()">Оплатить</button>

<dialog id="modal">
    <form method="dialog" onsubmit="alert('Оплата прошла успешно')">
        <h2>Оплата картой</h2>
        <input type="text" placeholder="Номер карты"><br>
        <input type="text" placeholder="ГГ/ММ"><br>
        <input type="text" placeholder="CVC"><br>
        <button type="submit">Оплатить</button>
        <button type="button" onclick="document.getElementById('modal').close()">Отменить</button>
    </form>
</dialog>
</body>
</html>
""")
