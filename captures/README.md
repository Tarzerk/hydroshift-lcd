# Captures

Place Wireshark / USBPcap captures here. They are gitignored by default — commit only small, scrubbed samples that are safe to share.

## How to capture on Windows

1. Install [Wireshark](https://www.wireshark.org/) — it bundles USBPcap.
2. Reboot after install (USBPcap driver needs it).
3. Open Wireshark → "USBPcap1" (or whichever bus the AIO is on).
4. Filter: `usb.idVendor == 0x0416 && usb.idProduct == 0x7398` (apply after capture; during capture you need the whole bus).
5. Open L-Connect 3.

## Scripted capture plan

Do each step in a fresh file and save as `NN-description.pcapng`:

- `01-idle.pcapng` — open L-Connect 3, no changes, 10 s of idle traffic.
- `02-solid-red.pcapng` — upload a 480×480 solid red PNG.
- `03-solid-blue.pcapng` — same, blue. (Diffing red vs blue isolates pixel data.)
- `04-gradient.pcapng` — a known gradient, to confirm byte order / pixel format.
- `05-text-overlay.pcapply` — add a text overlay on top of a known image.
- `06-fan-change.pcapng` — change fan curve only, no image change (isolates non-image commands).

Copy the files to this directory on Linux for analysis.
