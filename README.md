# hydroshift-lcd

Open-source Linux driver (work in progress) for the **Lian Li Hydroshift LCD 360S** AIO screen.

USB device: `0416:7398` — Winbond MCU, reports as `HydroShift LCD v0.7`.

## Status

Early reverse-engineering. Nothing works yet. Goal is a small daemon that can push a static 480×480 image to the LCD from Linux, so the screen doesn't revert to the stock "Lian Li feel the difference" splash on boot into Arch.

## Why

`liquidctl` does not yet support this USB ID, and the official L-Connect 3 software is Windows-only. Custom images set via L-Connect 3 do **not** persist in firmware — the Windows daemon pushes frames continuously, so booting into Linux reverts the LCD.

## Device layout

From `lsusb -v`:

- **Interface 0** — vendor-specific, no endpoints (likely control-transfer channel)
- **Interface 1** — HID
  - `EP 0x81 IN`  — 512 B, interrupt @ 10 ms (responses/status)
  - `EP 0x02 OUT` — 1024 B, interrupt @ 1 ms (image pipe, ~1 MB/s)

## Plan

1. Capture L-Connect 3 USB traffic on Windows with Wireshark + USBPcap.
2. Decode the init handshake, chunk framing, and image encoding.
3. Python replay PoC (`hidapi` or `pyusb`) that uploads one static image.
4. Minimal daemon that keeps the image alive.
5. Upstream to [liquidctl](https://github.com/liquidctl/liquidctl) once stable.

## License

GPLv3 — matches the liquidctl ecosystem.
