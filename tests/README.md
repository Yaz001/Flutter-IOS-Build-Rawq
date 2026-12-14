# Showcase checks

Install Python Playwright and Chromium, serve this repository locally, and run:

```sh
python3 -m http.server 8088
BASE_URL=http://localhost:8088/showcase/ python tests/showcase_smoke.py
```

The browser checks exercise calendar selection and property filters, booking
conflict prevention, local persistence, expense-derived totals, CSV download,
notifications, resetting sample data and all five sections at four widths.
They validate only the browser showcase, not the separate Flutter app or iOS build.
