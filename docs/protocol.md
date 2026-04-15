# Protocol notes

Live scratchpad for reverse-engineering findings. Update as we learn.

## USB descriptors

```
idVendor            0x0416 Winbond Electronics Corp.
idProduct           0x7398 HydroShift LCD v0.7
bcdDevice           0.01
iSerial             00000055FA92
bNumConfigurations  1
bNumInterfaces      2
```

### Interface 0 — vendor-specific

- `bInterfaceClass` 255 (vendor specific)
- `bNumEndpoints` 0 → uses default control pipe (EP0) only
- Likely role: L-Connect 3 probe / firmware commands via control transfers

### Interface 1 — HID

- `bInterfaceClass` 3 (HID), `bcdHID` 1.10
- Report descriptor length: 62 bytes (content: TODO, needs `sudo xxd /sys/class/hidraw/hidraw9/device/report_descriptor`)
- Endpoints:
  - `0x81 IN` — interrupt, 512 B, bInterval 10
  - `0x02 OUT` — interrupt, 1024 B, bInterval 1  ← image pipe

1024 B per 1 ms frame = ~1 MB/s theoretical ceiling. 480×480 RGB565 is ~460 KB per frame, so a full frame takes ~0.5 s at worst — consistent with the sluggish L-Connect 3 preview.

## Open questions

- [ ] HID report descriptor contents
- [ ] Init handshake (control transfers at startup)
- [ ] Image encoding: raw RGB565? JPEG? H.264 for video?
- [ ] Chunk header format (magic, sequence, length, checksum?)
- [ ] Keep-alive cadence — the screen reverts on Linux boot, so either:
  - the daemon re-pushes frames continuously, or
  - there is a "commit and persist" command that L-Connect 3 never sends until exit
- [ ] How fan/pump curve commands are multiplexed with image commands
