import json, math

def parse(line):
    d=json.loads(line)
    if 'error' in d: raise ValueError(d['error'])
    t,h=float(d['temperature_c']),float(d['humidity_pct'])
    if not (math.isfinite(t) and math.isfinite(h) and -40 <= t <= 80 and 0 <= h <= 100): raise ValueError('Out of range')
    return t,h
