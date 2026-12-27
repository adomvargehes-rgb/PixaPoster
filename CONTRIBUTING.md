# Contributing to PixaPoster

Try the [live editor](https://adomvargehes-rgb.github.io/PixaPoster/). A reproducible bug report is welcome even without a code change.

## Share feedback

[Open an issue](https://github.com/adomvargehes-rgb/PixaPoster/issues/new). Describe what you tried to create, your browser, screen size, steps, expected result and actual result. Use sample images and remove personal information from screenshots. For template requests include a use case, example text and target size.

## Change the editor

Fork the repository, branch from main and run the local server described in the README. Keep changes focused and preserve older saved designs. Append new template entries so stored illustration indices stay stable. Use original artwork or include permission and attribution. Avoid sending design content to servers.

## Run the smoke test

From the repository root with Python 3.10 or newer, run the following in a virtual environment.

```sh
python -m pip install playwright Pillow
python -m playwright install chromium
python smoke_test.py
```

Set CHROME_PATH to use an existing Chromium binary. To also decode exported QR images, install jsqr 1.4.0 in a temporary npm directory and set QR_CHECK to the absolute path of its dist/jsQR.js file. These are test dependencies only.

Before submitting a pull request, check a phone and desktop layout. Try dragging, resizing, switching layers, undoing an edit, reloading and exporting a PNG. Include the browser, tests run and screenshots for visible changes. Leave generated files out of the pull request.
