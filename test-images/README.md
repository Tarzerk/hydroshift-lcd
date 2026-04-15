# Test images

All 480×480 PNGs designed to make the USB protocol easy to decode when uploaded via L-Connect 3.

| File | Purpose |
|---|---|
| `01-solid-red.png` | Solid red. Every byte of pixel data should be identical. |
| `02-solid-blue.png` | Solid blue. Diff against red → isolates the R vs B channel bytes, reveals RGB vs BGR and RGB565 vs RGB888. |
| `03-solid-green.png` | Solid green. Third axis for color channel decoding. |
| `04-solid-black.png` | All zeros. Smallest payload; reveals framing overhead. |
| `05-solid-white.png` | All 0xFF. Useful for spotting bit-inversion or XOR framing. |
| `06-gradient-red-horizontal.png` | Red ramp left→right. Reveals row vs column ordering, stride, and whether data is scanned X-major or Y-major. |
| `07-corner-markers.png` | 8×8 colored blocks in each corner (TL red, TR green, BL blue, BR white). Pinpoints the origin and orientation of the frame. |
| `08-checkerboard-16.png` | 16 px B/W checkerboard. High-frequency content — if the wire format uses JPEG or any lossy compression, artifacts will be obvious. |

## Capture procedure

For each image:

1. Load it in L-Connect 3 as the LCD background.
2. Start a fresh Wireshark capture on the AIO's USB bus.
3. Click "Apply" / "Upload" in L-Connect 3.
4. Wait ~2 s, stop the capture.
5. Save as `NN-description.pcapng` in `captures/` (gitignored — share privately).

One image per capture file. Don't mix image uploads with fan-curve changes in the same capture.
