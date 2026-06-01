import psycopg2
import requests
from datetime import datetime

response = requests.get('https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/')
data = response.json()

kurs = data[0]['Rate']
ozgarish = data[0]['Diff']
sana = datetime.strptime(data[0]['Date'], '%d.%m.%Y').strftime('%Y-%m-%d')

with psycopg2.connect(
    host="localhost",
    port=5432,
    database="postgres",
    user="postgres",
    password="Mahmudiy0620."
) as conn:
    cursor = conn.cursor()
    cursor.execute('insert into valyuta_kurs(sana, kurs, ozgarish) values(%s, %s, %s)',(sana,kurs,ozgarish))
    conn.commit()
    print('Saved!')

# cursor = conn.cursor()
# cursor.execute('select * from sales')
# rows = cursor.fetchall()

# for row in rows: print(row)

# conn.close()
