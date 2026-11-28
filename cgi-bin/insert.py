#!/usr/bin/python3

import sqlite3
import json
import cgi
import db_utils

print("Content-Type: application/json\n")

param = cgi.FieldStorage()

name = param.getfirst("name", "")
price = int(param.getfirst("price", 0))

connection = sqlite3.connect("cgi-bin/data.db")

cursor = connection.cursor()

cursor.execute(f'INSERT INTO product(name, price) VALUES("{name}", {price})')

connection.commit()
connection.close()

res = db_utils.select("SELECT * FROM product;")
html = db_utils.makeTable(res)

print(json.dumps(html))