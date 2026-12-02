# Ingeniería de Variables (Feature Engineering Temporal)

Todas las variables históricas deben calcularse usando funciones de ventana (.rolling()) combinadas estrictamente con .shift(1): 

1.	Ritmo puro a una vuelta (Clasificación actual):
o	gap_to_pole_pct: Diferencia porcentual entre el mejor tiempo del piloto en clasificación y la Pole Position de ese mismo GP: $\frac{T_{\text{piloto}} - T_{\text{pole}}}{T_{\text{pole}}}$. Esto normaliza pistas cortas y largas.
o	teammate_quali_diff: Diferencia en posición de parrilla y porcentaje de tiempo respecto a su compañero de equipo en ese mismo sábado.

2.	Sprint (si aplica ese fin de semana):
o	sprint_pos: Posición en la carrera Sprint (si no hubo Sprint, rellenar con grid o un indicador neutro) y sprint_gained: grid_sprint - sprint_pos.

3.	Forma Reciente (Momentum):
o	Media móvil de positionOrder y points en las últimas 3 y 5 carreras anteriores del piloto y de la escudería.
o	Puntos y posición en el campeonato de pilotos y constructores antes de iniciar la carrera.

4.	Fiabilidad e Historial del Circuito:
o	dnf_rate_constructor: Porcentaje de abandonos por fallos mecánicos del equipo en las últimas 10 carreras.
o	track_history_avg: Posición media histórica del piloto y del equipo en ese circuitId específico. 
o	overtaking_index: Histórico de cambios de posición promedio (abs(grid - positionOrder)) en ese circuito.
