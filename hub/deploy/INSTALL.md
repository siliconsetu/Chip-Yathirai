# Install the Chip Yathirai hub on the VPS (mepco.intranet.siliconsetu.in)

The hub is one Python 3.8+ program using only the standard library. nginx terminates HTTP/HTTPS for `mepco.intranet.siliconsetu.in` and proxies everything to the hub on `127.0.0.1:8090`. No websockets; pages poll small JSON endpoints.

After install everyone uses the same host:

| Who | Address |
|---|---|
| Students | `https://mepco.intranet.siliconsetu.in/` (questions: `/ask`) |
| Facilitator (PIN) | `/host`, `/scores`, `/qhost` |
| Board laptop | `/board` (scores, quiz-off), `/qboard` (expectations and questions) |

## Package contents

```
hub/                                   the program (hub.py, static/, content/)
                                       (building the package from the repo: copy mentor/hub/content/ into hub/content/)
deploy/mepco.intranet.siliconsetu.in.conf   nginx site (HTTP + HTTPS blocks)
deploy/chip-yathirai-hub-locations.conf     nginx snippet included by the site
deploy/chip-yathirai-hub.service            systemd unit
deploy/chip-yathirai-hub.env                settings: PIN, public URL, streams
deploy/smoke_test.sh                        checks every page through nginx
```

## Steps (as root)

```sh
# 0. Python and a service user
python3 --version                                   # needs 3.8 or later
useradd --system --no-create-home --shell /usr/sbin/nologin cyhub

# 1. Program and data folders
mkdir -p /opt/chip-yathirai-hub /var/lib/chip-yathirai-hub/results
cp -r hub/* /opt/chip-yathirai-hub/
chown -R root:root /opt/chip-yathirai-hub
chown -R root:cyhub /opt/chip-yathirai-hub/content && chmod -R o-rwx /opt/chip-yathirai-hub/content   # answer keys
chown -R cyhub:cyhub /var/lib/chip-yathirai-hub && chmod 750 /var/lib/chip-yathirai-hub
python3 /opt/chip-yathirai-hub/hub.py --check --results /tmp/cyhub-check   # expect "OK: N activities"

# 2. Settings: set a strong PIN (8+ random characters) before starting
cp deploy/chip-yathirai-hub.env /etc/chip-yathirai-hub.env
chmod 600 /etc/chip-yathirai-hub.env
nano /etc/chip-yathirai-hub.env

# 3. Service
cp deploy/chip-yathirai-hub.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now chip-yathirai-hub
systemctl status chip-yathirai-hub --no-pager      # should say active (running)
curl -s http://127.0.0.1:8090/api/info             # should show the public URL

# 4. nginx
cp deploy/chip-yathirai-hub-locations.conf /etc/nginx/snippets/
cp deploy/mepco.intranet.siliconsetu.in.conf /etc/nginx/sites-available/
ln -s /etc/nginx/sites-available/mepco.intranet.siliconsetu.in.conf /etc/nginx/sites-enabled/
#   (on a conf.d layout, copy the site file into /etc/nginx/conf.d/ instead)
#   Edit the HTTPS block: replace the two ssl_certificate lines with the ones the existing
#   *.intranet.siliconsetu.in / landing site uses. If the server is HTTP only, delete the 443 block.
#   If the landing site redirects HTTP to HTTPS, uncomment the return 301 line in the port 80 block.
nginx -t && systemctl reload nginx

# 5. Check through nginx
sh deploy/smoke_test.sh https://mepco.intranet.siliconsetu.in   # every line should say OK
```

Notes for nginx:
* A more specific `server_name mepco.intranet.siliconsetu.in` wins over the existing `*.intranet.siliconsetu.in` wildcard, so the landing page keeps working for every other subdomain.
* If the server has no IPv6, delete the two `listen [::]:...` lines.
* On nginx 1.25.1 or later you may see a warning about `listen ... http2`; it is harmless (or switch to `listen 443 ssl;` plus `http2 on;`).
* The wildcard certificate must cover `mepco.intranet.siliconsetu.in`. A `*.siliconsetu.in` certificate does not cover two levels down; in that case issue one for `*.intranet.siliconsetu.in` or for this exact name (for example `certbot --nginx -d mepco.intranet.siliconsetu.in`).
* There is deliberately no per-IP rate limit: the whole college may reach the VPS through one NAT address, and each open page polls about once a second. Tested: 150 clients from one IP through nginx, 9,000 requests, 0 errors, p95 12 ms.

## Operating it

* Logs: `journalctl -u chip-yathirai-hub -f`
* Restart after a content change: `systemctl restart chip-yathirai-hub`. Results persist in `/var/lib/chip-yathirai-hub/results/` (one JSON per activity, `_scoring.json`, `_questions.json`).
* Update content: copy new `content/*.json` to `/opt/chip-yathirai-hub/content/`, run `--check` (step 1), then restart.
* Daily backup: `tar czf ~/cyhub-results-$(date +%F).tgz -C /var/lib/chip-yathirai-hub results`
* Load one stream only: set `HUB_ONLY=CY,JOINT` (or `FE`, `PD`) in the env file and restart. Empty loads all.
* More halls on separate hubs: copy the unit as `chip-yathirai-hub-fe.service` with another `--port`, `--results` folder and env file, and add another server block such as `mepco-fe.intranet.siliconsetu.in`.

## Security

* The facilitator PIN is the only protection for `/host`, `/scores` and `/qhost`. Use 8+ random characters. Each wrong PIN costs the caller one second, and the PIN is never sent to students.
* Answer keys live in `content/` and are never served; only `content/media/` images are.
* The hub listens on `127.0.0.1` only, so it is reachable only through nginx. The unit runs as `cyhub` with a read-only system and write access only to `/var/lib/chip-yathirai-hub`.
* If the site should be reachable only from Mepco, add `allow <college public IP>; deny all;` inside `location /` in the snippet.

## Offline fallback

The same `hub/` folder still runs on a laptop hotspot with no changes: `python3 hub.py --pin XXXX` (see `hub/README.md`).
