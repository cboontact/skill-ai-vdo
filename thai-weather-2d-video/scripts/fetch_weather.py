"""fetch_weather.py   prints this morning's measured and modelled weather. Needs only the standard library.
Measured: TMD stations in Chiang Mai, Air4Thai PM2.5 (24-hour averages). Modelled: Open-Meteo for the city, Chom Thong and Doi Inthanon summit."""
import json, urllib.request as U, xml.etree.ElementTree as ET, sys
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
PTS = {'Chiang Mai city': (18.79, 98.98), 'Chom Thong district': (18.417, 98.676), 'Doi Inthanon summit': (18.588, 98.487)}; M = 'best_match,ecmwf_ifs025,gfs_seamless,icon_seamless,jma_seamless'
def get(u): return U.urlopen(U.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read()
def tmd():
    r = ET.fromstring(get('https://data.tmd.go.th/api/WeatherToday/V2/?uid=api&ukey=api12345')); o = []
    for s in r.iter('Station'):
        t = {x.tag: (x.text or '').strip() for x in s.iter()}
        if 'เชียงใหม่' in t.get('Province', ''): o.append(f"  {t['StationNameThai']}: {t['DateTime'][:16]} now {t['Temperature']} C, min {t['MinTemperature']}, yesterday max {t['MaxTemperature']}, humidity {t['RelativeHumidity']}%, rain {t['Rainfall']} mm, wind {t['WindSpeed']}")
    return 'MEASURED, Thai Meteorological Department\n' + '\n'.join(o)
def air():
    o = []
    for s in json.loads(get('http://air4thai.pcd.go.th/services/getNewAQI_JSON.php'))['stations']:
        if 'เชียงใหม่' in s['areaTH']: l = s['AQILast']; o.append(f"  {s['nameTH'].strip()} | {s['areaTH']} | {l['date']} {l['time']} PM2.5 {l['PM25']['value']}")
    return 'MEASURED, Air4Thai PM2.5 (24 h average, Thai limit 37.5)\n' + '\n'.join(o)
def om(n):
    a, b = PTS[n]; d = json.loads(get(f'https://api.open-meteo.com/v1/forecast?latitude={a}&longitude={b}&timezone=Asia%2FBangkok&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max&forecast_days=2&models={M}'))['daily']
    f = lambda k, i: [d[f'{k}_{m}'][i] for m in M.split(',')]
    return f'MODEL (estimate, five models), {n}\n' + '\n'.join(f"  {d['time'][i]}: min {f('temperature_2m_min', i)}, max {f('temperature_2m_max', i)}, rain {f('precipitation_sum', i)}, wind {f('wind_speed_10m_max', i)}" for i in (0, 1))
def safe(j):
    try: return j[0](*j[1:])
    except Exception as e: return f'FAILED {j[0].__name__} {j[1:]}: {e}'
with ThreadPoolExecutor(5) as ex: print('\n'.join(ex.map(safe, [(tmd,), (air,)] + [(om, n) for n in PTS])))
