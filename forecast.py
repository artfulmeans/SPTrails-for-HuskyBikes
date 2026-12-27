"""Refresh the shared forecast, at most once an hour however many people use the site.
Usage: python3 forecast.py PREVIOUS.json OUT.json. Writes OUT only when an hour has passed since the last try.
Row: [unix seconds, temp F, sun 0/1, rain chance % when rain is forecast, snow 0/1]."""
import json, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

prev = json.load(open(sys.argv[1]))
now = time.time()
if now - max(prev.get('tried', 0), prev['made']) < 3600:
    sys.exit(print('Refreshed less than an hour ago, so nothing to do.'))


def one(item):
    trail, url = item
    for _ in range(2):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'saint-paul-fat-bike-trails'})
            with urllib.request.urlopen(req, timeout=20) as r:
                periods = json.load(r)['properties']['periods']
            rows = []
            for h in periods[:168]:
                s = h['shortForecast']
                rain = re.search(r'Rain|Drizzle|Shower|Thunder|Sleet', s) and 'Snow Shower' not in s
                rows.append([int(datetime.fromisoformat(h['startTime']).timestamp()), h['temperature'],
                             int(h['isDaytime'] and bool(re.search(r'Sunny|Clear', s))),
                             ((h['probabilityOfPrecipitation'] or {}).get('value') or 0) if rain else 0,
                             int('Snow' in s)])
            # Keep the last 30 hours, so the page can tell when a thaw came before a freeze.
            return trail, [r for r in prev['t'].get(trail, []) if now - 108000 < r[0] < rows[0][0]] + rows
        except Exception as e:
            print(trail, e)
            time.sleep(5)
    return trail, None


with ThreadPoolExecutor(2) as ex:
    got = {k: v for k, v in ex.map(one, prev['g'].items()) if v}
good = len(got) >= .8 * len(prev['g'])
out = {'made': int(now) if good else prev['made'], 'tried': int(now), 'g': prev['g'], 't': {**prev['t'], **got}}
json.dump(out, open(sys.argv[2], 'w'), separators=(',', ':'))
print(len(got), 'of', len(prev['g']), 'trails refreshed')
