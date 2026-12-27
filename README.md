# PixaPoster Studio

[Open PixaPoster Studio](https://adomvargehes-rgb.github.io/PixaPoster/) · [Report an issue](https://github.com/adomvargehes-rgb/PixaPoster/issues/new) · [Contribute](CONTRIBUTING.md)

Design posters, thumbnails and social posts in a browser. Start from twelve searchable templates or create a blank canvas. No account, backend, build step or network connection after download needed.

![The editor showing an event poster](preview.png)

## Start designing

[Download the ZIP](https://github.com/adomvargehes-rgb/PixaPoster/archive/refs/heads/main.zip), extract it and open index.html in a modern browser. For a local server, run `python -m http.server 8000` in the project folder and open http://localhost:8000.

1. Pick a template and select Poster (1080 × 1350), Thumbnail (1280 × 720), Square (1080 × 1080) or Story (1080 × 1920).
2. Click or tap a layer. Drag to move it or pull its bottom-right handle to resize. Select Edit text to change the words, typeface, weight and alignment.
3. Use Photos to add a JPG, PNG or WebP. A resized copy is stored locally. Use Shapes for circles, rectangles or illustrations.
4. Select overlapping objects from Layers. Bring them forward, move them backward, duplicate or delete them. Undo and redo are available from the header.
5. Download exports a full-resolution PNG without selection marks.

## Keeping projects

Projects autosave in the current browser on this device. Clearing site data removes them. Duplicate a project before applying a new template, which replaces the current layout. PNGs are flat exports. Browser storage limits apply, especially with photos.

## Contributing

The editor uses HTML, CSS and Canvas 2D in index.html. Try edits in both portrait and landscape formats. Check touch layouts, resizing, undo, reload and PNG dimensions before opening a pull request. For bug reports include the browser, screen width and steps to reproduce.

[MIT license](LICENSE)

## Three things to try in v1.0.0

- **Create a flyer with a link.** Search for Market, edit the date and location, then open QR. Paste a full URL and select Add QR code. Leave the white border visible. Scan the downloaded PNG before printing. Codes are static and generated locally.
- **Remove a plain background.** Add a product photo with the subject away from the corners. Select the photo, adjust Tolerance in the toolbar and press Remove background. The tool clears similar colors connected to the corners. Undo before trying another tolerance. It cannot isolate people against complex scenery.
- **Continue on another device.** Choose Projects → Download backup, transfer the .pixa.json file and use Projects → Open backup. This creates a separate editable project. Keep backups private because they include the photos and text. Import supports files below 20 MB and up to 500 layers. Browser storage limits can be lower.

## Development

Keep qrcode.js next to index.html when running offline. The bundled [qrcode-generator 1.4.4](https://www.npmjs.com/package/qrcode-generator/v/1.4.4) is copyright 2009 Kazuhiko Arase and distributed under the [MIT license](LICENSE). The library runs entirely in the browser.

See [testing and contribution notes](CONTRIBUTING.md) and [release history](CHANGELOG.md).
