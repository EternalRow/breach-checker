# HELP log_attempts_total <opis>
# TYPE log_attempts_total counter
log_attempts_total{found="false"} 34.0
log_attempts_total{found="true"} 14.0
# HELP log_attempts_created <opis>
# TYPE log_attempts_created gauge
log_attempts_created{found="false"} 1.7963155922063513e+09
log_attempts_created{found="true"} 1.796315786333878e+09



https://github.com/EternalRow/breach-checker/actions/runs/47159330066

Run docker compose logs log | grep "'hash_prefix': '7c4a8'"
  docker compose logs log | grep "'hash_prefix': '7c4a8'"
  shell: /usr/bin/bash -e {0}
  env:
    POSTGRES_DB: breachdb
    POSTGRES_USER: breach
    POSTGRES_PASSWORD: haslo-tylko-dla-ci
    COMPOSE_FILE: docker-compose.yml:docker-compose.ci.yml
    BACKEND_IMAGE: ghcr.io/eternalrow/breach-checker-backend:022b48f7981f827889ddfc222da65e34785e6e1b
    FRONTEND_IMAGE: ghcr.io/eternalrow/breach-checker-frontend:022b48f7981f827889ddfc222da65e34785e6e1b
    LOG_IMAGE: ghcr.io/eternalrow/breach-checker-log:022b48f7981f827889ddfc222da65e34785e6e1b
time="2026-12-03T17:12:32Z" level=warning msg="The \"GRAFANA_PASSWORD\" variable is not set. Defaulting to a blank string."
log-1  | log: {'time': '2026-12-03T17:12:32+00:00', 'hash_prefix': '7c4a8', 'found': True}




curl -s -w " czas: %{time_total}s\n" -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{
  "found": true
}
 czas: 0.025231s

 docker compose exec redis redis-cli TTL bc45408273d7e1914b741c3407b0b559764f7876
(integer) 294

docker compose exec redis redis-cli DEL bc45408273d7e1914b741c3407b0b559764f7876
(integer) 1

check: hash=bc454... cache=miss
check: hash=bc454... cache=niedostępny
check: hash=bc454... cache=hit