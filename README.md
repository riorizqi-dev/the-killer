# THE KILLER

Dark landing page for a fake premium contract network. One HTML file, no framework, no backend.

Looks expensive. Completely fictional.

**Live files:** open [`index.html`](./index.html) in a browser.

---

## Screenshots

### Hero
Big headline, two CTAs, private-membership vibe. Dark red ambient glow without going full “AI purple mesh.”

![Hero section](docs/01-hero.jpg)

### Trust bar
Quick social proof strip under the hero — success rate, contracts, countries, rating.

![Trust stats](docs/02-trust.jpg)

### How it works
Four steps: brief → match → escrow → quiet resolution. Cards lift on hover.

![How it works](docs/03-how.jpg)

### Specialists
The main section. Six operatives with filters (specialty) and sort (rating / price). Hire opens the booking modal.

![Specialists grid](docs/04-specialists.jpg)

### Contract packages
Four tiers. Clean Job has the “Most Chosen” badge; Executive gets the gold treatment and big price type.

![Pricing cards](docs/05-pricing.jpg)

### Testimonials
Anonymous client quotes. Cold tone, short lines.

![Testimonials](docs/06-testimonials.jpg)

### FAQ
Accordion answers. Includes the “this is fiction” clarification so nobody gets the wrong idea.

![FAQ accordion](docs/07-faq.jpg)

---

## What’s interactive

| Feature | Behavior |
|--------|----------|
| Specialty filters | Pills filter the specialist grid |
| Sort | Rating / price up / price down |
| Hire / package buttons | Opens dark booking modal |
| Modal pricing | Timeline multiplies base rate |
| Confirm contract | Loading state → fake Contract ID |
| Client Portal | Demo login that always rejects |
| Mobile menu | Burger + slide panel |
| FAQ | Expand / collapse |

---

## Stack

- `index.html` — markup + Tailwind CDN + vanilla JS
- `/assets` — specialist portraits
- `/docs` — README screenshots

No build step. No npm required to view.

```bash
# optional local server
npx serve .
# or
python -m http.server 8080
```

---

## Structure

```
the-killer/
├── index.html
├── assets/          # portraits
├── docs/            # screenshots
├── scripts/         # screenshot helper (optional)
└── README.md
```

---

## Heads-up

Satire / frontend practice only. Not a real service. Keep the footer disclaimer if you fork it.

## License

MIT
