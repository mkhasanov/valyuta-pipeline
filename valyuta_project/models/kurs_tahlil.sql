SELECT
    sana,
    kurs,
    ozgarish,
    AVG(kurs) OVER (ORDER BY sana ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS haftalik_ortacha,
    MAX(kurs) OVER () AS eng_yuqori,
    MIN(kurs) OVER () AS eng_past
FROM {{ source('public', 'valyuta_kurs') }}