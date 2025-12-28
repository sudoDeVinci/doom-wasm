# DooMWasm

DoomWasm is a minimal web application that serves *Doom* compiled to WebAssembly (WASM) into a playable browser window.
The actual server is built in Flask and is in [server.py](server.py).
The page itself is minimal and made with plain HTML and vanilla JS.

Much of the original code and assets are taken from the excellent project by GrahamTheDev [DOOM...*rendered* using a single DIV and CSS!](https://dev.to/grahamthedev/doomrendered-using-a-single-div-and-css-1fal)
Graham however, rendered the frames from Doom using only HTML and CSS by turning groups of pixels into CSS gradients, which is impressive, but not very practical. Here, I took his code and modified it to instead render the frames more directly onto the canvas.

![DoomWasm Screenshot](thumbnail.png)

## Running DoomWasm
To run DoomWasm locally, make sure you have Python and Flask installed. You can install Flask using pip:

```bash
pip install -r requirements.txt
```

Then, run the server: 
```bash
python server.py
```
