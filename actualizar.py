"""Descarga la previsión de Open-Meteo y la guarda en forecast.json (copia de reserva de la página)."""
import json, urllib.request, datetime, pathlib
# Dos sitios (Le Morne y la Île aux Bénitiers) y seis modelos: la página los combina con la mediana.
W="https://api.open-meteo.com/v1/forecast?latitude=-20.47,-20.42&longitude=57.25,57.335&cell_selection=sea&hourly=wind_speed_10m,wind_gusts_10m,wind_direction_10m,precipitation&daily=sunrise,sunset&models=ecmwf_ifs,gfs_seamless,icon_seamless,meteofrance_seamless,ukmo_seamless,gem_seamless&wind_speed_unit=kn&timezone=Indian%2FMauritius&forecast_days=7"
M="https://marine-api.open-meteo.com/v1/marine?latitude=-20.47&longitude=57.30&hourly=wave_height,wave_period,sea_level_height_msl&timezone=Indian%2FMauritius&forecast_days=8"
get=lambda u: json.load(urllib.request.urlopen(u,timeout=30))
d={"saved":datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),"w":get(W),"m":get(M)}
pathlib.Path(__file__).with_name("forecast.json").write_text(json.dumps(d,separators=(",",":")))
print("ok",d["saved"])
