import sqlite3

def makeTable(res): # [(id, name, price, comment), ()]
    html = '<table border=1 align="center" width=400>'
    id = -1
    for record in res:
        html += "<tr>";
        for column in record:
            html += "<td>" + str(column) + "</td>";

        html += '<td>' + \
        '<input type="checkbox" onchange=check_box_click(this) id="'\
        + str(id) + '"></td>'
        id -= 1
        html += "</tr>";
    html += "</table>";
    return html

def select(sql):
    connection = sqlite3.connect("cgi-bin/data.db")

    cursor = connection.cursor()

    cursor.execute(sql)

    res = cursor.fetchall() # [(id, name, price, comment), ()]

    connection.close()
    return res