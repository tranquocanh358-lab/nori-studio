set -eu
export NODE_PATH="${W1_MODULES:-/tmp/w1/node_modules}"
export EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2 XDG_CACHE_HOME=/tmp/wcache
sh goi.sh de-w1 "$(dirname "$NODE_PATH")"
sh hang.sh node w1/dung.cjs "$@"
