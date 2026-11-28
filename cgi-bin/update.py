#!/usr/bin/python3

import sqlite3
import json
import cgi
import db_utils

print("Content-Type: application/json\n")

param = cgi.FieldStorage()

id = int(param.getfirst("id", "0"))
price = int(param.getfirst("price", "0"))
name = param.getfirst("name", "")

sql = ""
if name == "" and price != 0:
    sql = f"UPDATE product SET price = {price} WHERE id = {id}"
elif price == 0 and name != "":
    sql = f'UPDATE product SET name = "{name}" WHERE id = {id}'
elif name != "" and price != 0:
    sql = f'UPDATE product SET price = {price}, name = "{name}" WHERE id = {id}'
else:
    pass

connection = sqlite3.connect("cgi-bin/data.db")

cursor = connection.cursor()

cursor.execute(sql)

connection.commit()
connection.close()

res = db_utils.select("SELECT * FROM product;")
html = db_utils.makeTable(res)

print(json.dumps(html))