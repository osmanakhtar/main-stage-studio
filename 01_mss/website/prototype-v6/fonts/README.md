# Self-hosted fonts for the live site

Archivo (variable: width 62–125, weight 300–900) and Geist Mono (variable: weight 400–500), latin and
latin-ext subsets, downloaded from Google Fonts on 18 Dec 2026. Both are under the SIL Open Font Licence 1.1,
which allows self-hosting. `fonts.css` holds the matching `@font-face` rules; `export-site.py` inlines it
and copies the woff2 files to `/assets/fonts/`. See SOP-MSS-006, "Exporting to the live site".
