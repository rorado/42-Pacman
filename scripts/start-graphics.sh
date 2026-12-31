
#!/usr/bin/env bash

set -e

DISPLAY_NUM=":1"
VNC_PORT="5900"
WEB_PORT="6080"
NOVNC_DIR="/usr/share/novnc"

echo "=== Pac-Man Graphics Environment ==="

# 1. Start virtual display
if ! xdpyinfo -display "$DISPLAY_NUM" >/dev/null 2>&1; then
    echo "[1/4] Starting Xvfb..."

    Xvfb "$DISPLAY_NUM" -screen 0 1280x800x24 \
        > /tmp/pacman-xvfb.log 2>&1 &
    xvfb_pid=$!

    for i in {1..30}; do
        if xdpyinfo -display "$DISPLAY_NUM" >/dev/null 2>&1; then
            break
        fi
        if ! kill -0 "$xvfb_pid" 2>/dev/null; then
            echo "ERROR: Xvfb exited before the display became ready."
            cat /tmp/pacman-xvfb.log
            exit 1
        fi
        sleep 1
    done
fi

export DISPLAY="$DISPLAY_NUM"

if ! xdpyinfo >/dev/null 2>&1; then
    echo "ERROR: Xvfb display did not become ready after 30 seconds."
    cat /tmp/pacman-xvfb.log
    exit 1
fi

echo "[1/4] Virtual display ready."

# 2. Start VNC server
if ! ss -ltn | grep -q ":${VNC_PORT} "; then
    echo "[2/4] Starting VNC..."

    x11vnc -display "$DISPLAY_NUM" \
        -forever -shared -nopw -rfbport "$VNC_PORT" \
        > /tmp/pacman-vnc.log 2>&1 &
fi

# 3. Start noVNC
if ! ss -ltn | grep -q ":${WEB_PORT} "; then
    echo "[3/4] Starting noVNC..."

    websockify --web="$NOVNC_DIR" \
        "$WEB_PORT" "localhost:$VNC_PORT" \
        > /tmp/pacman-novnc.log 2>&1 &
fi

sleep 2

echo ""
echo "=== Graphics Environment Ready ==="
echo "Display: $DISPLAY"
echo "VNC port: $VNC_PORT"
echo "noVNC port: $WEB_PORT"
echo ""
echo "Open Codespaces Ports tab."
echo "Forward port $WEB_PORT and keep it PRIVATE."
echo "Open the forwarded URL ending in /vnc.html"
echo ""

# 4. Launch MLX test window
echo "[4/4] Launching MLX test window..."