# Hickory Springs Farm Kennel — website rebuild (MWDS 3.0)

Static site for GitHub Pages. No build step needed to host; `build/` holds the generator if you want to change content.

## Links
| Project | Live page (share this) | Repo (edit here) |
|---|---|---|
| Website rebuild | https://sysopx786.github.io/hickory-springs-farm-website/ | https://github.com/sysopx786/hickory-springs-farm-website |
| AI voice agent demo | https://sysopx786.github.io/ai-voice-inbound-bland-hickory-springs-demo/ | https://github.com/sysopx786/ai-voice-inbound-bland-hickory-springs-demo |

- Both repos are **public**, so anyone with the repo link can read the code.
- On a free GitHub plan, Pages only works for public repos. To make a repo private and keep the page live, upgrade to GitHub Pro or host on Cloudflare Pages / Netlify.
- Voice agent demo status (Dec 2, 2026): page loads; Bland web widget not connected yet (needs the widget ID).

## Deploy (GitHub Pages)
1. New repo (e.g. `hickory-springs-farm-website`), upload everything in this folder (keep `.nojekyll`).
2. Settings → Pages → Deploy from branch → `main` / root.
3. Pitch URL: `https://<user>.github.io/<repo>/`. All internal links are relative, so the repo path prefix works.
4. Canonical tags, sitemap and robots point at `https://hickoryspringsfarm.com/` (the production domain). Change `BASE` in `build/build.py` and rebuild if the site launches elsewhere.

## Change content
Edit `build/build.py` (every price, hour and fact lives in one place), then:
`python3 build/build.py .`

## Pages
| File | Replaces (old WordPress URL, redirect stub included) |
|---|---|
| index.html | / |
| boarding.html | /phoenixville-pet-boarding/, /hsf/phoenixville-pet-boarding/ |
| daycare.html | /doggy-daycare/, /hsf/doggy-daycare/ |
| grooming.html | /phoenixville-pet-grooming/, /hsf/phoenixville-pet-grooming/ |
| training.html | /phoenixville-dog-training/ (+ boarding-school, private-lessons subpages as #anchors) |
| pricing.html | new — replaces the rate-letter PDF links |
| reviews.html | new — Google 4.6★ / 137 reviews; Facebook 100% recommend / 41 (Dec 2, 2026) |
| gallery.html | new — 56 Facebook photos, grouped: farm, team, daycare, grooming, guests |
| about.html | /about-us/, staff bios, employment (#staff, #careers) |
| policies.html | /about-us/phoenixville-pet-care-policies/ |
| faq.html | new (FAQPage schema) |
| contact.html | /phoenixville-dog-care-contact/, schedule-a-kennel-tour (#tour) |
| privacy.html, sitemap.html, 404.html | new |

## Sources (Dec 2, 2026)
- hickoryspringsfarm.com, all pages
- HSF Rate Increase Letter 6.25 (PDF) — owner-facing rates; Mujtaba confirmed current
- Boarding Enrollment PDFs: Dogs 2026-08-11, Cats 2025-10-28 (deposit, cancellation, meals-from-home fees)
- Google Business Profile "Hickory Springs Farm Boarding Kennel": 4.6★, 137 reviews (110/15/3/3/6)

## Open owner questions
Kept privately with the project notes, not in this public repo.

## Release report (latest build, Dec 2, 2026)
| Check | Status |
|---|---|
| Source code updated | Passed |
| Build + automated checks (links, anchors, 1×H1, alt text, unique titles/descriptions, JSON-LD parses, no horizontal overflow at 1280 and 375 px, no JS errors) | Passed |
| Live public website verified | Partially — deployed to GitHub Pages; home page loads (Dec 2, 2026); other pages not checked live |
| Desktop browser reviewed | Passed (headless Chromium screenshots) |
| Mobile browser reviewed | Passed (375 px emulation, menu + dropdown tested) |
| Physical Android device | Not tested |
| SEO / indexing readiness | Partially — sitemap, robots, canonical, schema present; Search Console not set up |
| README / handover | Passed |

## Outstanding
- **Photos:** 18 recent photos from the farm's Facebook page are self-hosted in `img/fb/` (1600 px + 800 px). Staff headshots (Della, Gordon, Amy) are self-hosted in `img/staff-*.webp` (480×360 WebP, made from the 2021 originals on hickoryspringsfarm.com). The cat-grooming photo and the older 2015 photos are still hotlinked from the old WordPress site; self-host or replace before launch. Get the owner's OK on all photo use.
- **Team photos (live on about.html#team and gallery.html#team since Dec 2, 2026):** 8 staff photos from the farm's Facebook page, saved Dec 2, 2026 in `img/fb/team-*.jpg` (original Facebook file, plus `-800` where wider than 845 px): Dogwood Parade group, holiday party group, new hires (Mikayla, Connie, Becca, welcome graphic), DWan Mitchell (welcome graphic), groomers Amy and Annel, trainer Jessie, training team (Marissa, Linda; Dahlia is likely the dog). The DWan and new-hires images have text built in, so crop them before using as headshots. Some people pictured may no longer work there; remove a photo by deleting its line in `TEAM` in `build/build.py` and rebuilding.
- Google reviews are copied excerpts with attribution and links. For live updating, use an official Google Places API widget (needs API key + billing) — owner approval required.
- No Instagram/Facebook post embeds (MWDS 23–24) — owner to pick posts.
- Spanish/other languages: not required for this audience unless the owner asks (MWDS 34).
- No analytics or monitoring set up (needs owner approval).
- Google Search Console: needs owner access to verify.
