# Research: what happens when you type a URL (the DNS lookup)

Dossier for `type-a-url` (mid-form, landscape, systems-blueprint). Facts, ranges and disputes only: no scene plan.
Machine-readable form: `research.json`. Raw measurements and scripts: `research/`.

## 1. The question the film answers

Why does a browser need a hidden lookup before any page loads, how many stops does it take, and why does each cost
"tens of milliseconds"? Scope: DNS resolution only. TCP, TLS and HTTP are out of scope (the padlock handshake is its
own film).

## 2. Mechanism (sourced)

| Fact | Source |
| --- | --- |
| A browser needs an IP address. Turning a name into one is a DNS lookup, done by a resolver; the router usually points at the ISP's, or at a public one (1.1.1.1, 8.8.8.8). | Cloudflare Developers, "Life of a DNS query" |
| Four roles: recursive resolver, root, TLD, authoritative. The resolver reads the name right to left: `.com` first, `www` last. | Cloudflare Learning Center, "DNS server types"; Cloudflare Developers |
| 13 root names (a-m), 12 operators, **2046 operational instances on 2026-11-29**. "13" counts names, not machines. | root-servers.org; IANA |
| A TTL is the time (seconds) a record may be cached. A resolver serves a cached record until it runs out, counting down. | RFC 1035; Microsoft Learn "Caching and Time to Live" |
| Light in fibre is about 1.5 times slower than in a vacuum: about 5 µs per km, roughly 200 km per ms. Real routes are longer than the straight line. | CommScope, "Latency in Optical Fiber Systems" |

## 3. Own measurements, 2026-11-29 (dig 9.10.6, one laptop, one home network)

Directional only: one machine, one network, one evening. Scripts: `research/measure-*.py`; numbers:
`research/measurements-2026-11-29.json`.

- **Per stop, median of 12 queries:** resolver 18.5 ms, root (k) 19.5 ms, .com server (a.gtld-servers.net) 26.5 ms,
  example.com's name server 21 ms. Display-rounded: 19 + 20 + 27 + 21 = **87 ms**. This is a sum of four medians, not
  one end-to-end timing, and it assumes the resolver is as close to the servers as this laptop is.
- **All 13 root names, median of 7 each:** d 19, e 20, f 22, k 20, m 18 (five at 22 ms or less); j 27; b 55, l 55;
  g 118, a 120, c 147, h 148.5, i 156 (five over 115 ms). Median across letters 55 ms. Same question, same data:
  the price is distance.
- **TTLs observed:** the root's answer naming the .com servers: 172800 s (two days). The .com server's answer naming
  example.com's servers: 172800 s. The address record from example.com's own server: 300 s. The same record from
  three public resolvers came back with 134 s, 123 s and 300 s left.
- **Answer seen:** `www.example.com A 104.20.23.154` (also 172.66.147.243; the domain is served through a CDN and the
  address can change; the film shows it as "seen 2026-11-29").
- **Not used:** a cold walk from the laptop with `dig +trace` (servers picked at random, 10 runs) had a median of
  219 ms (111-386). A real resolver does not wander like that, so this number is kept out of the film.

## 4. Ranges, disputes and cautions

- "Tens of milliseconds" is one round trip per stop when the server is near. A far server costs 100+ ms (root
  letters above). Never present 85-87 ms as a constant.
- A server 2000 km away costs at least 20 ms there and back (10 ms each way at 200 km/ms): own arithmetic from the
  CommScope figure; real paths are longer.
- Instance counts for the root change daily; say "about two thousand".
- Browsers can keep their own DNS cache on top of the operating system's, and not every application follows the TTL
  exactly (vendor guides). The film says only "your computer remembers recent answers".
- Out of scope and unverified here: DNS over HTTPS, DNSSEC, IPv6 (AAAA) and HTTPS records queried in parallel, anycast
  routing detail, resolver server-selection rules. Do not mention them in the film.
- Naming: the film says "dot com server" and "example dot com's own server"; the formal terms TLD and authoritative
  appear on screen only.

## 5. Research requests from the story-writer

| id | request | answer | source | range or dispute |
| --- | --- | --- | --- | --- |
| (none yet) | | | | |
