# Supervision checkpoints

**Source:** the author's own log, entered on 2026-12-06. **No checkpoint was held with the teacher.** Checkpoints 01 to 04 were peer reviews by a groupmate (initials A.O.), checkpoint 05 has not been held. The author is responsible for the accuracy of this page.

## 01 Requirements
Date: 2026-12-01. Held as: peer review. Shown: draft functional and non-functional requirements (trilingual, no frameworks or trackers, semantic markup, privacy and CSP). Teacher feedback: none, the teacher did not hold this checkpoint. Peer feedback (A.O.): privacy and CSP requirements are clear; acceptance criteria for language switching are missing (saved choice, no JavaScript). Changes: added acceptance criteria for language switching, `noscript` fallback, and the limit on publishing personal data (phone, e-mail, ID).

## 02 Design
Date: 2026-12-03. Held as: peer review. Shown: structure of the one-page site (8 sections with anchors), the translation scheme with `data-i18n` and `data-i18n-attr`, colour and type grid. Teacher feedback: none. Peer feedback (A.O.): on mobile the navigation takes too much space without a collapsible menu; add a skip link. Changes: mobile menu button with `aria-expanded`, "Skip to content" link, common card and definition-list structure for sections.

## 03 Prototype
Date: 2026-12-05. Held as: peer review. Shown: first working HTML page with `css/style.css`, language switching in `js/app.js`, draft English texts. Teacher feedback: none. Peer feedback (A.O.): the shared placeholder key `fill` overwrote different blocks when the language changed; a `dd` for the major was missing in Education. Changes: unique keys instead of `fill`, fixed `dl` semantics, complete translations in `js/content.js`.

## 04 Quality
Date: 2026-12-06. Held as: self-check and peer review. Shown: complete build with all content, CSP, HTML check and language-switch scenarios. Teacher feedback: none, no face-to-face checkpoint. Peer feedback (A.O.): tested at mobile size and the reload after choosing Kazakh and Russian; the choice is kept; external links use `rel="noopener noreferrer"`. Changes: clarified the privacy statement; aligned the project descriptions in the three languages.

## 05 Launch
Not held (waiting for final submission or defence). Nothing was shown and no teacher feedback exists. After 04, only the fixes from the independent review of 2026-12-06 (`05_ai_review.md`) were made.
