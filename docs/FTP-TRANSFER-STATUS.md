# FTP transfer status

Use the status checker alongside an existing FTP upload. It compares each
local file size with the server’s FTP `SIZE` response for the matching
filename. It uses only control commands and works with Python 3.10 or later.

## Check files once

```sh
python tools/ftp-transfer-status.py 192.168.1.20 --port 2120 --remote-dir /data "test file.bin" "second.bin"
```

Replace the example host, port, remote directory, and local paths with your
own. Keep the local files available at their final sizes during the check.
Use `--user your-name` for a named FTP account. The tool prompts for its
password in the terminal. Use FTP with trusted hosts on a private network
or through a private VPN.

## Watch a transfer

Add `--watch --interval 15` to poll every 15 seconds. The command exits when
all observed sizes match. Press Ctrl+C to stop watching.

- **Growing** means the server reported more bytes than on the previous check.
- **Unchanged since last check** means the reported size was the same in
  two consecutive observations.
- **Size unavailable** means the server could not report a size for that
  filename. The file may be missing or access may be restricted.
- **Size matched** means both sizes are equal. File contents and transfer
  completion acknowledgments can be verified separately.

The command returns 0 when all sizes match, 1 for an incomplete or
unavailable file during a single check, 2 for a connection or protocol
error during a single check, and 130 when interrupted.
