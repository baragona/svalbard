# Tool images

| Image | Built from |
|---|---|
| `svalbard/librelane-gf180-guarded:2026.11` (id `490e0fc7`; KLayout, ngspice, Magic 8.3.678) | `projects/programmable_transceiver_platform/verification/digital_hardening/Dockerfile`: `hpretl/iic-osic-tools` pinned by digest + `prepare_toolchain.py` |
| `svalbard/gf180-canary-compat:2026.12` | `gf180-canary-compat/Dockerfile`, on top of the guarded image |
| `svalbard/librelane-gf180-canary:2026.08` (original; no longer available) | `librelane-gf180-canary/` |

The images are not stored anywhere; rebuild them with `docker build`. Run commands in the guarded image as
`docker run ... <image> --skip bash -lc "<cmd>"` (without `--skip` it prints help).
