#!/bin/bash
# Sourced inside a job. Compute nodes have no DNS and the recorder fetches every recorded source commit
# from GitHub before it builds or times (require_commits_on_remote). Opens a SOCKS proxy through our own
# login session (key restricted to port forwarding) and hands it to git only. As in #143, but pinned to the
# ohtaka-fat observer CPUs ($CB101_OBS), never to a CPU a row measures.
PORT=$(( 20000 + ${SLURM_JOB_ID:-$$} % 10000 ))
taskset -c "$CB101_OBS" ssh -N -D 127.0.0.1:$PORT -i $HOME/.ssh/id_cb139_tunnel -o BatchMode=yes \
    -o IdentitiesOnly=yes -o ExitOnForwardFailure=yes -o ServerAliveInterval=60 ohtaka1 &
CB101_TUNNEL_PID=$!
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=http.proxy GIT_CONFIG_VALUE_0=socks5h://127.0.0.1:$PORT
for i in $(seq 1 20); do
    git ls-remote https://github.com/tensor4all/colmat-rs HEAD >/dev/null 2>&1 && break; sleep 1
done
if git ls-remote https://github.com/tensor4all/colmat-rs HEAD >/dev/null 2>&1; then
    echo "tunnel: up on 127.0.0.1:$PORT (pid $CB101_TUNNEL_PID), git reaches GitHub"
else
    echo "tunnel: FAILED to reach GitHub through 127.0.0.1:$PORT" >&2
fi
trap 'kill $CB101_TUNNEL_PID 2>/dev/null' EXIT
