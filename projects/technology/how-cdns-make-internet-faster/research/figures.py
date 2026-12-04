#!/usr/bin/env python3
"""Every number on screen in how-cdns-make-internet-faster, computed. Run: python3 research/figures.py"""
import math

def gc_km(a, b, R=6371.0):
    (la1, lo1), (la2, lo2) = [(math.radians(x), math.radians(y)) for x, y in (a, b)]
    d = 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
    return R * d

MUMBAI, NYC = (19.076, 72.878), (40.713, -74.006)
C = 299_792.458           # km/s, light in vacuum
N_FIBRE = 1.468           # typical refractive index of silica fibre core
V = C / N_FIBRE           # km/s in glass
d = gc_km(MUMBAI, NYC)
one_way_ms = d / V * 1000
rtt_ms = 2 * one_way_ms
ROUND_TRIPS = 3           # TCP handshake + TLS 1.3 handshake + the HTTP request/response
cold_ms = rtt_ms * ROUND_TRIPS
EDGE_KM, EDGE_RTT_MS = 50, 5   # a server in the same metro; 5 ms is a typical real RTT, an assumption, labelled "typical"
edge_ms = EDGE_RTT_MS * ROUND_TRIPS
print(f"great-circle Mumbai-New York: {d:,.0f} km")
print(f"light in fibre: {V:,.0f} km/s (n={N_FIBRE})")
print(f"one way (physics floor): {one_way_ms:.1f} ms; round trip: {rtt_ms:.1f} ms")
print(f"{ROUND_TRIPS} round trips before the first byte: {cold_ms:.0f} ms  (floor: real cables are longer than the great circle)")
print(f"edge in the same city (typical RTT {EDGE_RTT_MS} ms): {edge_ms} ms for {ROUND_TRIPS} round trips")
print(f"ratio: {cold_ms/edge_ms:.0f}x")
