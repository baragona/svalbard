# Tool images

| Image | Built from |
|---|---|
| `svalbard/librelane-gf180-guarded:2026.11` (id `490e0fc7`; KLayout, ngspice, Magic 8.3.678) | `projects/programmable_transceiver_platform/verification/digital_hardening/Dockerfile`: `hpretl/iic-osic-tools` pinned by digest + `prepare_toolchain.py` |
| `svalbard/gf180-canary-compat:2026.12` | `gf180-canary-compat/Dockerfile`, on top of the guarded image |
| `svalbard/librelane-gf180-canary:2026.08` (original; no longer available) | `librelane-gf180-canary/` |

Copies are stored (private) at `ghcr.io/deepai-org/svalbard-tools` (pushed 2026-12-19):
`:librelane-gf180-guarded-2026.11` (`sha256:fd8217a3…`) and `:gf180-canary-compat-2026.12` (`sha256:e28252fb…`).
`docker login ghcr.io` as the deepai-org account, pull, and retag to the names above. Or rebuild with `docker build`
(needs the pinned iic-osic-tools digest to still exist on Docker Hub). Run commands in the guarded image as
`docker run ... <image> --skip bash -lc "<cmd>"` (without `--skip` it prints help).
