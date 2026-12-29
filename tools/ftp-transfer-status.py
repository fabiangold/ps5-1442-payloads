#!/usr/bin/env python3
"""Compare local file sizes with FTP metadata."""

import argparse
from ftplib import FTP, all_errors, error_perm
from getpass import getpass
import math
from pathlib import Path
import sys
import time


def remote_sizes(args, password, filenames):
    with FTP(timeout=8) as client:
        client.connect(args.host, args.port)
        client.login(args.user, password)
        client.cwd(args.remote_dir)
        client.voidcmd("TYPE I")
        sizes = {}
        for name in filenames:
            try:
                sizes[name] = client.size(name)
            except error_perm as error:
                if not str(error).startswith("550 "):
                    raise
                sizes[name] = None
    return sizes


def describe(available, expected, previous, elapsed):
    if available is None:
        return "size unavailable"
    if available == expected:
        return f"size matched ({expected:,} bytes)"
    if available > expected:
        return f"size mismatch ({available:,} of {expected:,} bytes)"
    progress = f"{available:,} of {expected:,} bytes ({available / expected:.1%})"
    if previous is None:
        return f"partial ({progress})"
    if available == previous:
        return f"unchanged since last check ({progress})"
    if available < previous:
        return f"remote size decreased ({progress})"
    rate = (available - previous) / elapsed
    return f"growing ({progress}; {rate / 1_000_000:.2f} MB/s)"


def monitor(args, local_sizes, password):
    previous_sizes = {}
    previous_time = None
    while True:
        try:
            current_sizes = remote_sizes(args, password, local_sizes)
        except all_errors:
            print("FTP size check failed. Check the connection, login and SIZE support.", file=sys.stderr, flush=True)
            if not args.watch:
                return 2
            previous_sizes = {}
            previous_time = None
        else:
            now = time.monotonic()
            elapsed = None if previous_time is None else now - previous_time
            for name, local_size in local_sizes.items():
                status = describe(current_sizes[name], local_size, previous_sizes.get(name), elapsed)
                print(f"{name!r}: {status}", flush=True)
            if current_sizes == local_sizes:
                return 0
            if not args.watch:
                return 1
            previous_sizes = current_sizes
            previous_time = now
        time.sleep(args.interval)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="FTP server hostname or IP address")
    parser.add_argument("files", nargs="+", type=Path, help="Local files already selected for transfer")
    parser.add_argument("--port", type=int, default=21, help="FTP port (default: 21)")
    parser.add_argument("--remote-dir", default="/", help="Directory holding the remote files")
    parser.add_argument("--user", default="anonymous", help="FTP username (default: anonymous)")
    parser.add_argument("--watch", action="store_true", help="Repeat until all sizes match or interrupted")
    parser.add_argument("--interval", type=float, default=10, help="Seconds between checks in watch mode")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")
    if not math.isfinite(args.interval) or args.interval < 1:
        parser.error("--interval must be at least one second")
    local_sizes = {}
    for path in args.files:
        if path.name in local_sizes:
            parser.error(f"duplicate remote filename: {path.name!r}")
        try:
            if not path.is_file():
                parser.error(f"expected a local file: {str(path)!r}")
            local_sizes[path.name] = path.stat().st_size
        except OSError as error:
            parser.error(str(error))
    try:
        password = "" if args.user == "anonymous" else getpass("FTP password: ")
        return monitor(args, local_sizes, password)
    except KeyboardInterrupt:
        return 130
    except EOFError:
        print("FTP password prompt ended before a password was entered.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
