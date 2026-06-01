# Valyuta Pipeline 🇺🇿

NBU (O'zbekiston Markaziy Banki) dan USD kursini avtomatik yig'ib, 
tahlil qiladigan va dashboard ko'rsatadigan data pipeline.

## Arxitektura

## Ishlatilgan toollar

- **Python** — ma'lumot yig'ish
- **PostgreSQL** — saqlash
- **Apache Airflow** — har kuni avtomatik ishlatish
- **dbt** — transformatsiya va test
- **Metabase** — dashboard
- **Docker** — containerization

## Qanday ishlaydi

1. Airflow har kuni NBU API dan USD kursini oladi
2. PostgreSQL ga saqlaydi
3. dbt haftalik o'rtacha, eng yuqori, eng past kursni hisoblaydi
4. Metabase dashboard da ko'rsatadi

## Ishga tushirish

```bash
# Airflow
cd airflow
docker-compose up -d

# dbt
cd valyuta_project
dbt run
dbt test
```
