# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [4.1.2] - 2026-12-30

### Added

- Toolkit works on touch: pull a chip sideways and it springs back, tap one and its neighbours hop.
  Swiping up or down over the chips still scrolls the page.
- Every button and arrow has its own small move, like the project arrows: Resume, Email, copy,
  achievement links, slider arrows, Shuffle, light switch, and the header and footer links. On touch
  the move plays on tap. With reduced motion only the colours change.

### Fixed

- Resume, Email me and copy stay on one row on phones, down to 320px. The buttons are smaller.

## [4.1.1] - 2026-12-30

### Changed

- Achievements and At work slide on in the same direction at the end of the row, instead of rewinding.
- The quote has the same highlighter at night as in the day.
- "Software Engineer" under the name is smaller.
- Wording: bio, Global Fintech Festival and "AI as services".

### Removed

- Mumbai time on the banner and the number on Side quest, with their code. Shuffle stays.

### Fixed

- Firefox: the banner photo disappeared at night and only the lights were left.
- The house changed almost a second later than the rest of the page when switching day and night.

## [4.1.0] - 2026-12-30

Everything from the full design review
([#19](https://github.com/withrvr/withrvr.github.io/issues/19)), in one release.

### Added

- "At work" tile above Side quest in the last column: 8 highlights with small arrows, from 6,000+
  loans at once to bank integrations, speech to text and Linux servers.
- Tap the WhatsApp phone to see the next of five example messages.
- Role, Resume, Email and copy-address buttons in the hero. The header keeps X and LinkedIn, and GitHub is in the footer.
- `/resume` is back. It was lost in 4.0.0. Its link comes from the `NEXT_PUBLIC_RESUME_URL` GitHub
  variable again, and is no longer in the code.
- Night mode, switched on at Kame House, with lit windows and stars. Mumbai time beside it.
- typerush card is a playable typing test.
- `404.html`, `robots.txt`, `sitemap.xml`, structured data and a link preview image with name and role.
- Tests for layout, behaviour, accessibility and content, run on pull requests and before each deploy.
  Deploys now tag new versions.

### Changed

- Layout no longer mirrors itself: a tall whatsapp-skills phone, wide typerush and
  collections-workflow cards, and rows that split in different places. Side quest takes the last
  column of the projects row only.
- Tablet: achievements across, then projects and Side quest as a 2 x 2.
- Phone: results and experience come first, projects swipe sideways, and the page is shorter.
- Side quest draws a river with a paper boat. The number under it now decides the picture.
- Achievements lead with the result, have smaller arrows, can be swiped and no longer move alone.
- Toolkit keeps all 19 chips and adds 12 more, such as Django, PostgreSQL, Docker and Supervisor.
  Chips spring back when released.
- Motion runs once and rests. Before, 30 animations and the poster never stopped.
- Inter is served with the site, so Windows, Mac and phones look the same.
- Poster, chips, achievements and motion code rewritten. README credit and artwork notes corrected.

### Fixed

- Swiping over the toolkit on a phone did not scroll the page.
- Printing or saving as PDF left out Experience and Education.
- Chips could be dragged out of sight for good, and right-click dragged them.
- Banner showed a white gap when the cursor was far away, and lost the house on tablets.
- Grey text was below the 4.5:1 contrast minimum.
- Section titles were not headings, and Education's title was a different size from the others.
- Reduced motion still jumped on hover, and ignored a change made after loading.
- WhatsApp mock had sent and received the wrong way round. The terminal cursor covered a letter.

## [4.0.0] - 2026-12-24

### Added

- Single-page bento-grid portfolio: hero with banner, draggable toolkit,
  achievements with arrows, three project cards that open GitHub, experience
  timeline, education, and a generative "RiVeR goes with flow" poster.
- Header links for X, LinkedIn and mail; footer link to GitHub.
- Tab title "Raghav Rathi ~ Software Engineer", profile photo as the icon, and
  a preview image for shared links.
- `llms.txt` plain-text mirror and GitHub Pages deploy workflow.

Merged between 2026-12-25 and 2026-12-28 without a new version number:

- Images served as files from `assets/`.
- Toolkit shows everything as chips, with no text list under them.
- The poster number shows the visitor's date as day and month (DDMM). Shuffle changes it to a random 4-digit number.
- `llms-full.txt` with the detailed profile, linked from a fuller `llms.txt`.
