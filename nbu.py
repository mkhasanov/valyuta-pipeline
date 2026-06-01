# import requests
# import csv

# # 1 — API ga so'rov yuboramiz
# response = requests.get("https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/")

# # 2 — JSON ga o'giramiz — JS dagi JSON.parse() ga o'xshash
# data = response.json()

# # 3 — CSV fayl ochamiz, "w" = write
# with open("kurs.csv", "w", newline="") as f:
#     # 4 — DictWriter — dictionary ni CSV ga yozadi
#     # fieldnames — ustun nomlari
#     writer = csv.DictWriter(f, fieldnames=["Sana", "Kurs", "Ozgarish"])
#     # 5 — birinchi qatorga ustun nomlarini yozadi
#     writer.writeheader()
#     # 6 — har bir qatorni yozadi
#     for row in data:
#         writer.writerow({
#             "Sana": row["Date"],
#             "Kurs": row["Rate"],
#             "Ozgarish": row["Diff"]
#         })
# print('saved')


# import pandas as pd
# kursData = pd.read_csv('kurs.csv')
# print(kursData['Kurs'].max())
# print(kursData['Kurs'].mean())
# print(kursData['Kurs'].min())
# print(kursData[kursData['Ozgarish'] == kursData['Ozgarish'].max()])