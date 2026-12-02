Luego de entrenar el modelo XGBoost para el podium Top 3.

Ahopra, escribe una celda de código en Python enfocada ÚNICAMENTE en entrenar y evaluar el target `is_top10` (probabilidades `p_top10`) reutilizando la misma partición temporal (`dev_idx`, `test_idx`, `years_dev`, `get_expanding_year_splits`) y las mismas matrices de features (`X_base` y la variante con las 4 columnas extra `grid`, `quali_pos`, `sprint_grid`, `edad_carrera`) ya definidas.

Requisitos:
1. NO reescribas ni repitas el entrenamiento completo de `is_podium` si ya tienes `p_podio` (oof y test) en memoria; si no están en memoria, reutiliza directamente el modelo/predicciones ya creadas sin duplicar bloques innecesarios.
2. Mantén fuera de `X` cualquier columna target o post-carrera (`is_podium`, `is_top10`, `positionOrder`, `position`, `points`, etc.).
3. Entrena el clasificador para `is_top10` con validación cronológica (`Temporal_ExpandingCV`) y evalúa en `Temporal_HoldoutTest` para obtener `p_top10`.
4. Aplica coherencia probabilística (`p_top10 = np.maximum(p_top10, p_podio)` y acotado en `(0, 1)`) y calcula:
   - `log_loss_podio`
   - `log_loss_top10`
   - `p1_mean_logloss = 0.5 * (log_loss_podio + log_loss_top10)`
5. Devuelve una tabla limpia sin filas duplicadas con estas métricas para `Temporal_ExpandingCV` y `Temporal_HoldoutTest`


----

Ejecuté el plan: completé la celda 5.2 (dead5f81) y dejé el notebook corrido de punta a punta sin errores, con outputs guardados.
- Reutiliza dev_idx, test_idx, years_dev, get_expanding_year_splits y las dos matrices (X_base, X_plus = 22+4 columnas); excluye is_podium, is_top10, positionOrder, position, points.
- Si p_podio está en memoria lo reusa; si no, lo calcula una sola vez con build_xgb_model (sin repetir el bloque completo). Aplica p_top10 = max(p_top10, p_podio) y clip (1e-6, 1-1e-6).
- Corregí además la celda del Paso 4: leía is_podium de df_work (que no lo tiene) en vez de df_model, lo que impedía reejecutar el notebook desde cero.

| modelo |	split | log_loss_podio  | log_loss_top10
| --- | --- | --- | --- |
|XGBoost_22	| ExpandingCV |	0.2132 |	0.4989|
|XGBoost_22 |	HoldoutTest	| 0.2225 | 0.4360|
|XGBoost_22+4extra	| ExpandingCV	| 0.2116 |	0.4959|
|XGBoost_22+4extra|	HoldoutTest	|0.2197|	0.4385|

Las probabilidades quedaron en p_top10_cache y la tabla en df_top10_metrics.