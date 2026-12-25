# Raghav Rathi ~ Software Engineer (v4.0.0)

Personal portfolio of **Raghav Rathi**, RiVeR / [@withrvr](https://github.com/withrvr).
One small bento-grid page: no framework, no build step.

**Live:** https://withrvr.github.io

![Bento-grid portfolio: name and tagline beside a Kame House banner, then toolkit, achievements, projects, experience and education tiles](docs/screenshot.png)

## Files

| File | What it is |
| --- | --- |
| `index.html` | The whole site: HTML, CSS, JS and images, self-contained |
| `llms.txt` | Plain-text mirror for AI agents, per [llmstxt.org](https://llmstxt.org) |
| `favicon.ico` | Fallback tab icon |
| `og.jpg` | Preview image for shared links |

## Editing

Edit `index.html` directly and open it in a browser to preview. Keep `llms.txt`
in step when the content changes.

- The current job's duration is calculated on every visit, so it never needs updating.
- The "Side quest" poster is generated in the browser and changes daily.
- The banner and profile photo are embedded in `index.html` as base64 data.

## Deploy

`.github/workflows/deploy.yml` publishes the four files above to GitHub Pages on
every push to `main`.

## Credit

The layout and interactions take their direction from the bento portfolio in
[Claude-Opus-5.5-100-HTML-Files](https://github.com/MiaAI-Lab/Claude-Opus-5.5-100-HTML-Files)
by MiaAI-Lab. Brand icons are from [Simple Icons](https://simpleicons.org).

## License

Code is [MIT](LICENSE) © Raghav Rathi. The banner and profile artwork are not
covered by that license.
