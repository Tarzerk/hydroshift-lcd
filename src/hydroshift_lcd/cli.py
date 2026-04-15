import argparse

from .device import Device


def main() -> None:
    p = argparse.ArgumentParser(prog="hydroshift-lcd")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("probe", help="Open the device and print basic info")

    args = p.parse_args()
    if args.cmd == "probe":
        d = Device()
        d.open()
        try:
            print(f"opened {d.dev}")
        finally:
            d.close()
