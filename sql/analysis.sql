SELECT *
FROM dolar_historico
ORDER BY valor DESC;
SELECT MIN(valor), MAX(valor), ROUND(AVG(valor), 2)
FROM dolar_historico;
SELECT data, valor, variacao_pct
FROM dolar_historico
WHERE variacao_pct>0;
SELECT data, valor, variacao_pct, AVG(valor) OVER (ORDER BY data ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS media_movel_7d
FROM dolar_historico
LIMIT 10;