Rehace el Paso 3: Ingeniería de variables sobre el dataset ya limpio y sin data leakage post-carrera, generando un conjunto reducido, limpio y no redundante de features (apunta a unas 18–25 variables finales, en lugar de inflar 53 columnas), y elimina o excluye del dataset final de features las columnas intermedias/anteriores que ya fueron resumidas o transformadas.

Reglas estrictas:

Cero data leakage:

Toda variable histórica (rendimiento, rachas, puntos, abandonos, historial en circuito, campeonato previo) debe ordenarse cronológicamente por date, raceId y calcularse estrictamente sobre eventos anteriores (groupby(...).shift(1) antes de cualquier rolling o expanding).

Para el campeonato previo a la carrera, usa merge_asof(..., allow_exact_matches=False) tomando solo el estado anterior a la ronda actual.

No uses información del resultado final de la carrera actual (position, points, status, etc.) como feature.

Limpieza de columnas anteriores / intermedias:

Al construir las nuevas features, no dejes mezcladas columnas crudas o auxiliares que ya no aportan o que duplican información (por ejemplo: IDs/nombres de texto no necesarios para el modelo como race_name, circuitRef, driverRef, dob, sprint_date, tiempos sueltos q1/q2/q3 si ya resumes el mejor tiempo de clasificación, o versiones duplicadas de la misma métrica).

Deja explícita una lista de columnas eliminadas/descartadas (dropped_cols) y muestra el shape y columns finales del DataFrame de features.

Conjunto compacto de variables de alto valor (sin redundancias excesivas):

Clasificación / parrilla (normalizadas entre épocas): gap_to_pole_pct (usando min de best_quali_time por carrera con errors='coerce'), grid_pct (o quali_pos_pct), y teammate_quali_diff / teammate_grid_diff (para separar ritmo relativo del coche/compañero).

Sprint (solo cuando flag_sprint == 1): conserva flag_sprint, sprint_pos y sprint_gained únicamente donde flag_sprint == 1 (sin contaminar fines de semana sin Sprint).

Forma reciente (shift(1) + ventana corta, p. ej. 5 carreras): driver_pos_roll5, driver_points_norm_roll5, constructor_points_norm_roll5, driver_dnf_rate5 y constructor_dnf_rate5 (agregando por constructorId + raceId para no duplicar carreras con dos autos).

Contexto e historial: driver_starts_before, constructor_starts_before, driver_track_hist_pos (o driver_track_starts) y driver_champ_pos_before / constructor_champ_pos_before (o puntos normalizados previos).

Verificación final:

Imprime un resumen de nulos por columna, verifica que no haya duplicados por (raceId, driverId) y confirma qué columnas quedaron en el dataset final de modelado.