#!/usr/bin/python3

import sqlite3
import json
import db_utils

print("Content-Type: application/json\n")

sql = 'SELECT AVG(price) FROM product'

res = db_utils.select(sql)

print(json.dumps(res))