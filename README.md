# THE KILLER

Dark landing page for a fake premium contract network. Built as a frontend flex — one HTML file, no framework, no backend.

Looks expensive. Is completely fictional.

---

## Preview

Open `index.html` in a browser.

Or serve it:

```bash
npx serve .
```

```bash
python -m http.server 8080
```

---

## What you get

- Sticky nav + cinematic hero
- Trust stats bar
- How it works (4 steps)
- Services strip
- 6 specialist cards with specialty filters + sort (rating / price)
- Contract packages: Basic · Clean Job · Executive · Custom
- Hire modal — timeline markup, crypto payment, loading → fake contract ID
- Demo client portal (always rejects you, on purpose)
- FAQ accordion
- Mobile menu, hover polish, scroll reveals

Tone is cold, a little dry. Not meme-y.

---

## Stack

| Piece | Choice |
|--------|--------|
| Markup | Single `index.html` |
| Style | Tailwind (CDN) + custom CSS |
| Logic | Vanilla JS |
| Art | Local portraits in `/assets` |

No build step. No npm install required to view.

---

## Structure

```
the-killer/
├── index.html
├── assets/
│   ├── specter.jpg
│   ├── wraith.jpg
│   ├── viper.jpg
│   ├── kraken.jpg
│   ├── shade.jpg
│   └── phantom.jpg
└── README.md
```

---

## Heads-up

This is satire / design practice only. No real services. Keep the footer disclaimer if you fork it — saves everyone a weird conversation later.

---

## License

MIT
