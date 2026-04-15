"""Low-level USB access to the Hydroshift LCD 360S.

Uses pyusb with libusb1 backend. Requires udev rule or root until the
device is claimed away from hid-generic.
"""

from __future__ import annotations

import usb.core
import usb.util

from . import VID, PID

EP_OUT = 0x02   # interrupt, 1024 B max, image pipe
EP_IN = 0x81    # interrupt, 512 B max, responses
HID_INTERFACE = 1


class Device:
    def __init__(self) -> None:
        dev = usb.core.find(idVendor=VID, idProduct=PID)
        if dev is None:
            raise RuntimeError(f"Hydroshift LCD {VID:04x}:{PID:04x} not found")
        self.dev = dev

    def open(self) -> None:
        if self.dev.is_kernel_driver_active(HID_INTERFACE):
            self.dev.detach_kernel_driver(HID_INTERFACE)
        self.dev.set_configuration()
        usb.util.claim_interface(self.dev, HID_INTERFACE)

    def close(self) -> None:
        usb.util.release_interface(self.dev, HID_INTERFACE)
        try:
            self.dev.attach_kernel_driver(HID_INTERFACE)
        except Exception:
            pass

    def write(self, data: bytes, timeout_ms: int = 1000) -> int:
        return self.dev.write(EP_OUT, data, timeout_ms)

    def read(self, length: int = 512, timeout_ms: int = 1000) -> bytes:
        return bytes(self.dev.read(EP_IN, length, timeout_ms))
