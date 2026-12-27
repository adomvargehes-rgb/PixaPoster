# PixaPoster

Make an event poster, a YouTube thumbnail or a social post in your browser. Start with one of six illustrated templates. PixaPoster fits your headline and rearranges the layout when you switch sizes.

**[Download the editor as a ZIP](https://github.com/adomvargehes-rgb/PixaPoster/archive/refs/heads/main.zip)**

![PixaPoster editing a Sound Garden event poster](preview.png)

## Your first design

1. Extract the ZIP and open `index.html` in a modern browser. It works offline without a login or installation.
2. Choose Groove, Getaway, Sale, Tutorial, Bloom or Podcast. Pick a size before editing.
3. Replace the sample words. Press Enter in the headline to control line breaks. Adjust the typeface, size and colors.
4. Keep the illustration or choose a JPG, PNG or WebP photo. The editor crops the center to fit the frame.
5. Click **Download PNG** before closing the tab. The exported image is flat. Editable drafts are not saved.

| Format | Pixels |
| --- | --- |
| Poster | 1080 × 1350 |
| YouTube thumbnail | 1280 × 720 |
| Square post | 1080 × 1080 |
| Story | 1080 × 1920 |

Switching templates replaces text and colors while keeping your photo. Reset restores the current template and removes the photo.

## Privacy and development

All rendering happens locally with the Canvas 2D API. The editor makes no network requests and never uploads photos. Fonts may vary by device.

Everything lives in `index.html`. Edit the designs array for sample content and palettes, and the draw function for artwork. No build step or dependencies.

## Contributing

Bug reports and pull requests are welcome. Include the browser, screen size and steps to reproduce. Before submitting a layout change, check all four sizes on mobile and desktop, test a long headline, add and remove a photo, and verify the downloaded PNG dimensions.

## License

[MIT](LICENSE)
