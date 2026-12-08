# Network Waterfall Steganography

Render text and pixel art in the Chrome DevTools Network Overview using timed HTTP requests. A local FastAPI server controls response delays, turning request bars into the strokes of a bitmap drawing.

![Pixel preview rendered as request bars in Chrome DevTools.](docs/devtools-demo.png)

## Features

- Render up to six letters or digits using a 5×7 bitmap font, with spaces between words.
- Preview custom pixel art on a seven-row grid, up to 35 columns wide.
- Compare connection timing across two loopback hosts with a separate demo.

The project uses Python, FastAPI, and Uvicorn on the server, with plain HTML, CSS, and JavaScript in the browser. No frontend build step is required.

## Getting started

### Requirements

- Python 3.10 or later
- Google Chrome

### Installation

From the project directory, create a virtual environment:

```sh
python -m venv .venv
```

Activate it on macOS or Linux:

```sh
source .venv/bin/activate
```

Or in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies and start the server:

```sh
python -m pip install -r requirements.txt
python main.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in Chrome.

## Usage

1. Open Chrome DevTools and select the **Network** panel.
2. Enable **Overview** in the Network panel settings and select **No throttling**.
3. Clear the Network log, then click **Paint in Network Tab**. Start with the default text, `HI`.
4. View the drawing in the Overview above the request list. Clear the log before each new drawing.

Give DevTools enough horizontal space to keep the letters legible. Keep the tab in the foreground while a drawing runs.

### Custom pixel art

Expand **Custom pixel art** and enter seven rows of equal width. Use `1` for a lit pixel and `0` for an empty pixel. The page previews the grid before you paint it.

For example, this grid draws a heart:

```text
0110110
1111111
1111111
0111110
0011100
0001000
0000000
```

### Connection timing demo

Expand **Connection timing demo** and click **Run Two-Host Demo**. Requests alternate between `127.0.0.1` and `localhost`, making it possible to compare Chrome's connection grouping across the two hosts.

## How it works

1. JavaScript converts the input into a bitmap and combines neighboring lit pixels into horizontal runs.
2. Fourteen setup requests establish connection order across a pair of loopback hostnames for each bitmap row. These requests run sequentially, with each response fully consumed before the next begins.
3. The browser schedules each run according to its starting column. The `/pixel` endpoint waits asynchronously for the requested duration before responding, creating a bar of the corresponding length.
4. A later scale-marker request reserves space to the right of the drawing in the Overview timeline.

The setup sequence creates the small staircase visible on the left of the screenshot. Drawing requests overlap to form the image. Responses are uncached so each run produces a network request.

## Limitations

- The visual result depends on Chrome's connection grouping, timeline scale, and DevTools panel size. Spacing can vary between browser versions.
- Browser timer delays, background tabs, and CPU load can distort request timing.
- The demo requires loopback access, including `*.localhost` hostnames. If requests fail, check the server terminal, Network log, and local proxy or VPN settings.
- The server runs locally on `127.0.0.1:8000`. GitHub Pages can host static files but cannot run the Python backend.

For details on the browser tools, see the [Chrome DevTools Network reference](https://developer.chrome.com/docs/devtools/network/reference/).

## License

Licensed under the [Apache License 2.0](LICENSE).
