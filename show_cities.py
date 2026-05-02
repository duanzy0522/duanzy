import pymysql
#鏈接我電腦中的mysql
conn = pymysql.connect(
    host='localhost',
    user='root',
    password='1234',
    database='exercise',
    port=3306
)

cursor = conn.cursor()
cursor.execute("SELECT * FROM cities")
rows = cursor.fetchall()

print("城市 GDP 列表")
print("------------------")
for row in rows:
    print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")

cursor.close()
conn.close()