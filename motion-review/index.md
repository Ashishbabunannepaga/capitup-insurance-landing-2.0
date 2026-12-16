# capitup-insurance-landing-2.0: motion review (branch feat/motion-patterns @ f89cd19)

Before = `main` (89767db). After = `feat/motion-patterns` (46b5949 phase 1 + f89cd19 phase 2). No backend or stubbed data: this page has no API calls, and every screen shows the app's own public copy.

| File | What it shows |
|---|---|
| 01-landing-mobile-before.png | 390x844 @2x, main, settled. |
| 01-landing-mobile-after.png | 390x844 @2x, branch, settled. The 3D health card replaces the hero's "CAPITUP INSURANCE" text line; all 3 cards and the WhatsApp dock stay above the fold. |
| 02-landing-desktop-before.png | 1440x900, main, settled. |
| 02-landing-desktop-after.png | 1440x900, branch, settled. |
| 03-landing-mobile-after-reduced-motion.png | 390x844 @2x, branch with prefers-reduced-motion: reduce. Card sits static in its resting pose; no turn, entrance or skeleton. |
| 04-3d-card-turn-frames.png | Load turn at t = 160, 400, 600, 800, 1040, 1240, 1720 ms: back face (trust copy) turns to the front, overshoots ~7deg, settles. The contact shadow narrows edge-on. |
| 04-3d-card-turn.gif | Same turn, 40 ms per frame (1.8 s). |
| 05-3d-card-pointer-tilt-frames.png | Desktop hover tilt with a real mouse: rest, then top-left, top-right, center (faces viewer), bottom-left, bottom-right. |
| 05-3d-card-pointer-tilt.gif | Mouse sweep around the card's edges, showing the 520 ms follow. |
| 06-page-entrance-frames.png | Main column entrance at t = 0, 40, 80, 130, 190, 260 ms: one fade plus a 10 px rise, not staggered per section. |
| 07-skeleton-handoff-frames.png | Phase 1 cards at t = 0, 80, 160, 240, 320, 420, 560 ms: the shimmer wipes the skeleton off left to right. The band now parks fully off-card; the earlier build left it over the CTA pills. |
| 07-skeleton-handoff.gif | Same, 20 ms per frame. |
| 08-magnetic-whatsapp-frames.png | Phase 1 WhatsApp Desk button, desktop: rest, then pointer left, top-right, right, bottom-left. The button leans 3 px and the label leans further. |
