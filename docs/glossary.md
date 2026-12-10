# Glossary

One-line definitions of terms used in this learning journey.

## Linux & Bash

| Term | Meaning |
|---|---|
| Shell / bash | Program that reads your commands and runs them |
| `$` vs `#` prompt | `$` = normal user, `#` = root |
| chmod | Change file permissions (`chmod +x script.sh`, `chmod 755`) |
| Pipe `\|` | Send output of one command into the next (`ps aux \| grep nginx`) |
| `>` / `>>` | Write output to a file (overwrite) / append to a file |
| Heredoc `<<'EOF'` | Feed multiple lines of text into a command until the line `EOF` |
| grep | Search for text in files/output (`-i` ignore case) |
| find | Search for files by name/type through folders (`find . -name "*.md"`) |
| sed | Stream editor; `sed -i 's/old/new/' file` replaces text in place |
| head / tail | First / last lines of a file (`-n 5`, `tail -f` follows) |
| `&&` | Run the next command only if the previous one succeeded (exit code 0) |
| Exit code | Number a command returns; 0 = success, anything else = failure |
| `read -s VAR` | Read input silently (no echo) into a variable, for secrets |
| unset | Remove a variable from the shell |
| `!` history expansion | bash treats `!` in double quotes as history; causes "event not found" |
| which -a | Show every location of a command on the PATH |

## Git

| Term | Meaning |
|---|---|
| Repository | Project folder tracked by git |
| Staging (`git add`) | Choose which changes go into the next commit |
| Commit | Saved snapshot with a message |
| push / pull | Send commits to GitHub / bring GitHub's commits down |
| Branch | Separate line of work; merge back via Pull Request |
| Merge conflict | Same lines changed in two branches; git asks you to choose |

## Docker

| Term | Meaning |
|---|---|
| Image | Read-only template (app + dependencies), built from a Dockerfile |
| Container | A running instance of an image |
| Dockerfile | Recipe to build an image (FROM, WORKDIR, COPY, RUN, USER, CMD) |
| Build context | Folder sent to the builder (the `.` in `docker build .`); COPY paths are relative to it |
| Layer / cache | Each instruction = a layer; unchanged layers are reused (CACHED). Copy dependencies before code |
| Tag vs digest | Tag = movable name (`v2`); digest = exact content hash (`sha256:...`) |
| Port mapping `-p 8000:80` | host port : container port |
| Writable layer | Container's own changes; lost when container is removed |
| Volume | Storage outside the container that survives `docker rm` |
| Named volume vs bind mount | Docker-managed storage vs a host folder mounted in |
| docker exec | Run a command in a running container (`exec -it <name> sh`) |
| docker stop vs rm -f | Graceful SIGTERM (then SIGKILL after 10s) vs immediate kill |
| .dockerignore | Files to exclude from the build context |
| Non-root USER | Run the app as a normal user inside the container (security) |
| Multi-stage build | Build in one stage, copy only the result into a small final image |
| Registry (GHCR) | Server that stores images; `ghcr.io/<user>/<repo>:<tag>` |

## Docker Compose

| Term | Meaning |
|---|---|
| Compose | Run multi-container apps on one machine from `compose.yaml` (local dev) |
| Service | One container definition in compose.yaml (`app`, `db`) |
| Default network + DNS | Compose creates a network; services reach each other by name (`db:5432`) |
| depends_on + healthcheck | Start app only after db reports healthy |
| `docker compose config --quiet` | Validate compose.yaml |
| `up --build` | Rebuild images before starting (needed when code/Dockerfile changed) |

## Security

| Term | Meaning |
|---|---|
| Secrets in git | Never commit passwords/tokens; history keeps them forever, so rotate if leaked |
| PAT | GitHub Personal Access Token; give least privilege (e.g. `write:packages`) |
| `--password-stdin` | Pass secret via input, not command line (avoids shell history) |
| SQL injection | Untrusted input changing a SQL query; prevent with parameterized queries |
| Idempotent | Safe to run many times with the same result (`CREATE TABLE IF NOT EXISTS`, `kubectl apply`) |
| Least privilege | Give only the permissions actually needed |

## Kubernetes

| Term | Meaning |
|---|---|
| Kubernetes | Container orchestration: declare desired state in YAML, K8s schedules, heals, scales, load-balances |
| Desired state | What you declared; K8s keeps actual state matching it |
| Reconciliation | Constantly comparing desired vs actual and fixing the gap = self-healing |
| kind | Kubernetes IN Docker; a local cluster whose nodes are Docker containers |
| kubectl | CLI to talk to the API server (verb-first: `kubectl get pods`) |
| kubeconfig | File (`~/.kube/config`) telling kubectl which cluster/credentials to use |
| Version skew | kubectl should be within ±1 minor version of the cluster |
| Node | A machine (VM/physical; EC2 on EKS) that runs pods. Has kubelet, kube-proxy, containerd |
| Pod | Smallest deployable unit; wraps container(s); own IP; disposable (replaced, not repaired) |
| Control plane | Cluster brain: API server, etcd, scheduler, controller-manager (AWS-managed on EKS) |
| API server | Front door of the cluster; every kubectl command goes through it |
| etcd | Key-value database storing the cluster's desired state |
| Scheduler | Decides which node a new pod runs on |
| Controller-manager | Runs reconcile loops (Deployment, ReplicaSet, endpoints) |
| kubelet | Agent on each node; starts/stops pods as told by control plane |
| kube-proxy | On each node; writes rules that forward Service IP traffic to pod IPs |
| CNI | Plugin standard for pod networking (assigns pod IPs). EKS: AWS VPC CNI |
| Manifest | YAML file: apiVersion, kind, metadata, spec |
| Declarative vs imperative | `kubectl apply -f file` (describe end state) vs `kubectl run/scale` (give orders) |
| Deployment | Keeps N identical pods running; manages a ReplicaSet; rolling updates (≈ ECS Service) |
| ReplicaSet | Created by a Deployment; ensures exact pod count. Pod name = deploy-RShash-random |
| Labels / selector | Tags on pods / how Deployments & Services find their pods. Must match |
| Service | Stable name + IP in front of changing pods, load-balances (≈ ALB + target group) |
| ClusterIP | Default Service type; internal-only virtual IP |
| NodePort | Opens port 30000–32767 on every node → Service. Builds on ClusterIP |
| LoadBalancer | Creates a cloud LB (ELB/NLB on EKS) → NodePort → pods |
| CoreDNS | Cluster DNS; resolves Service names (web.default.svc.cluster.local) to ClusterIPs |
| Namespace | Folder-like grouping; your stuff in `default`, K8s's own in `kube-system` |
| DaemonSet | Exactly one pod per node (kube-proxy, CNI, log/monitoring agents) |
| Secret (docker-registry) | Stores registry credentials; used via `imagePullSecrets` |
| kubectl apply | Make cluster match the file → created / configured / unchanged |
| --dry-run=server | Full validation by API server without creating anything |
| kubectl diff | Show what would change in the cluster (like a CloudFormation change set) |
| port-forward | Temporary private tunnel from your terminal to a Service/pod (debugging) |
| ImagePullBackOff | Node can't pull the image (wrong name, or private registry without imagePullSecret) |
| CrashLoopBackOff | Container starts then keeps crashing; check `kubectl logs --previous` |
| Debug habit | `kubectl get` → `describe` (Events) → `logs` |
