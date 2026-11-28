# Synthetic example — single-HTML delivery

```text
IC-Deck-ExampleCo-20261030/
├── presentation.html
└── assets/                 # optional image files only
    └── source-figure.png
```

The final HTML contains inline CSS and JavaScript, exact installed `frontend-slides/viewport-base.css`, stable slide IDs, spec version/hash/status, slide count, slide-content fingerprint and viewport CSS hash. No per-slide HTML, sidecar CSS/JS or sidecar manifest is present.

If the spec state is `approved`, the HTML includes the approved Pagination Design Document version/hash and compatibility `ic-deck-approved-spec-*` aliases. If the user explicitly waived the design document, status is `explicitly_skipped`, the exact waiver remains in the canonical working spec, and approved aliases are absent.
