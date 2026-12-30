# Raghav Rathi ~ Software Engineer (v4.1.2)

Personal portfolio of **Raghav Rathi**, RiVeR / [@withrvr](https://github.com/withrvr).
One small bento-grid page: no framework, no build step, nothing loaded from other sites.

**Live:** https://withrvr.github.io

![Bento-grid portfolio: name and role beside a small island house, then toolkit, achievements and work highlights, three projects with a river poster, and experience and education](docs/screenshot.jpg)

## Things to try

- **Kame House:** press the moon to switch the whole page to night. It is remembered.
- **whatsapp-skills:** tap the phone for the next example. There are five.
- **typerush:** click the terminal and type. It is a real test, with speed and accuracy.
- **At work** and **Achievements:** swipe, or use the small arrows.
- **Toolkit:** pull a chip and it springs back. Tap one and its neighbours hop. On a phone, pull sideways.
- **Side quest:** a new river every day. Shuffle draws another.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The whole page: HTML, CSS and JS |
| `resume/index.html` | Sends `/resume` to the resume. The link itself is not in the repo, see below |
| `404.html` | Page for wrong addresses |
| `llms.txt`, `llms-full.txt` | Plain-text versions for AI agents, per [llmstxt.org](https://llmstxt.org) |
| `robots.txt`, `sitemap.xml` | For search engines |
| `assets/` | Banner, profile picture, icons, link preview image and the Inter font |
| `tests/`, `scripts/` | Checks, a preview server and the image generator. Not deployed |

## Layout

HTML order is the phone and screen-reader order. Wider screens place each tile by name with
`grid-template-areas`, so moving a tile means editing the map at the top of the bento CSS.

| Width | Layout |
| --- | --- |
| 1080px and up | 12 columns. Work tile above Side quest in the last column |
| 621 to 1079px | 6 columns. Achievements across, then projects and Side quest as a 2 x 2 |
| 620px and below | One column. Projects swipe sideways |

## Editing

Edit `index.html` and open it in a browser, or run `npm start` for http://localhost:8080
(the Resume button needs this one).

- **Resume link:** on GitHub, open Settings > Secrets and variables > Actions > Variables and set
  `NEXT_PUBLIC_RESUME_URL`. Then run "Deploy to GitHub Pages" from the Actions tab. If it is missing,
  the deploy stops and the live site stays as it was. For local use, copy `.env.example` to `.env.local`.
- Keep `llms.txt` and `llms-full.txt` in step. The tests compare the main facts.
- The current job's length and the year update themselves.
- After a visible change, run `npm run images` to redraw the README screenshot and link preview.
- To add a work highlight, copy one `<li>` in `#work-list`. For a WhatsApp example, add a line to `chats`.
- For a release, change the version in `package.json`, `index.html` (footer), this file and `CHANGELOG.md`.

## Checks

```sh
npm ci
npx playwright install chromium firefox
npm test
```

This validates the HTML and drives the page in Chromium, with the sliders and night mode in Firefox too: layout at 11 widths, accessibility and
contrast in day and night, print, touch, keyboard, reduced motion, no JavaScript, and every
interactive tile.

## Deploy

`checks.yml` runs on every pull request. On a push to `main`, `deploy.yml` runs the same checks,
publishes to GitHub Pages, and tags the version if it is new.

## Credit

The design direction comes from the bento portfolio (068) in
[Claude-Opus-5.5-100-HTML-Files](https://github.com/MiaAI-Lab/Claude-Opus-5.5-100-HTML-Files)
by MiaAI-Lab: palette, tile style, cursor light, toolkit chips and the idea of a daily poster.
The poster, chips, achievements and motion code here were rewritten for v4.1.0.

Brand icons are from [Simple Icons](https://simpleicons.org). The font is
[Inter](https://rsms.me/inter/), under the [SIL Open Font License](assets/inter-LICENSE.txt).

## License

Code is [MIT](LICENSE) © Raghav Rathi. That does not cover the banner and profile artwork, which
show places and characters from Dragon Ball and belong to their respective owners.
