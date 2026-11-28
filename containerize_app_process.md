cd ~/devops-learning-journey
mkdir -p docs
cat > docs/containerize-checklist.md << 'EOF'
# Containerizing an Application — My Checklist

The process I follow when a developer hands over code to be containerized.
Built from hands-on work in this repo (`app/Dockerfile`, `compose.yaml`).

## 1. Discover (before writing anything)

| Question | Where to look | Decides |
|---|---|---|
| Language + version? | `requirements.txt`, `pyproject.toml`, `package.json`, `pom.xml`, `go.mod` | `FROM` base image |
| How are dependencies installed? | same files | `COPY` dependency file + `RUN` install |
| Is there a build/compile step? | README, `npm run build`, Maven/Gradle | single vs multi-stage |
| How does it start? | README, `package.json` scripts, `Procfile` | `CMD` |
| Which port? | code/config, ask the developer | `EXPOSE`, `ports:` |
| What config does it read? | `grep -rn "os.environ" .` / `process.env`, `.env.example` | `environment:`, which values are secrets |
| What does it depend on? (DB, cache, queue) | config, ask | extra Compose services |
| Does it write files? | ask | volumes, or log to stdout instead |
| Health endpoint? | `/health`, ask | healthcheck |
| OS packages needed? | README, install errors | `RUN apt-get install ...` |

## 2. Dockerfile

```dockerfile
FROM <official-image>:<pinned-version>-slim
WORKDIR /app
COPY <dependency-file> .        # dependencies first -> layer caching
RUN <install-command>
COPY <source> .                 # code last (changes most often)
USER <non-root-user>
EXPOSE <port>
CMD ["<start>", "<command>"]    # exec form
```

- Add a `.dockerignore` (`.git`, `venv`, `node_modules`, tests, `.env`)
- Never bake secrets into the image — pass them at runtime
- Log to stdout/stderr, not files inside the container
- Pin versions; avoid `:latest` (tags can move — pin by digest for full reproducibility)

## 3. Docker Compose

- One service per process: the app + each dependency
- Dependencies use official images — check the image's Docker Hub page for env vars, data path, port
- Named volume for every stateful service (databases)
- `healthcheck` on dependencies + `depends_on: condition: service_healthy` on the app
- Containers reach each other by **service name** (`db`), never `localhost`
- Only publish ports that must be reachable from outside
- Secrets in an untracked `.env` file, not in the committed `compose.yaml`

## 4. Build → run → read logs → fix

```bash
docker compose config --quiet   # validate
docker compose up -d --build    # build + start (--build whenever code changes)
docker compose ps               # anything exited/restarting?
docker compose logs -f app      # most answers are here
```

| Symptom | Usual cause |
|---|---|
| `ModuleNotFoundError` | missing package in dependency file |
| Container exits immediately | wrong `CMD` or missing env var |
| `connection refused` to DB | DB not ready (no healthcheck) or using `localhost` instead of service name |
| Works in container, not from browser | app bound to `127.0.0.1` instead of `0.0.0.0`, or wrong port mapping |

## 5. When to use multi-stage builds

**Rule:** when building the app needs tools that running it does not.

| Situation | Multi-stage? |
|---|---|
| Java (Maven/Gradle) — build with JDK, run on JRE | Yes |
| Go / Rust — ship only the compiled binary | Yes |
| Frontend (React/Angular) — `npm run build`, serve static files with nginx | Yes |
| Python packages needing `gcc` (no prebuilt wheel) | Worth it |
| Plain Python/Node, no build step, prebuilt wheels | Usually not |

Quick test: *does the Dockerfile install compilers or run a build tool?* If yes, split into a builder stage and a slim runtime stage.

