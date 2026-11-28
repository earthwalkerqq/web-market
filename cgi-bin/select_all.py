#!/usr/bin/python3

import sqlite3
import json
import db_utils

print("Content-Type: application/json\n")

res = db_utils.select("SELECT * FROM product;")
html = db_utils.makeTable(res)

print(json.dumps(html))
