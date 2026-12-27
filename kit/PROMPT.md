# Task: add one concept project, Aangan, to rashstudio.in

You are working in the RASH Studio website repository. Manzil, Jal, Ukalo and Basta came from folders like this one. Add Aangan the same way, reusing exactly what was built for them. Everything you need is in `aangan-kit/`.

First read how those projects are set up in the code, then show me a short plan. If Basta is not in the repository yet, tell me before you change anything.

## What is in the folder

- `public/`: copy its contents into the site's `public/`, keeping the paths: `work/aangan/`, `concepts/aangan/` and `og-aangan.jpg`. If Aangan is already there from an earlier version of this kit, delete the old `concepts/aangan/` and `work/aangan/` first, then copy the new ones. If any other path already exists, stop and tell me.
- `content/project.json`: one project, in the same shape as the others. Use the copy exactly as written.

**Aangan must not appear on the landing page.** That page keeps the projects it shows now. Aangan lives in the Work section only.

## Do this

1. **Order:** on `/work`, put Aangan straight after Basta. "Next project" then goes Basta, Aangan, Zumlo. If Basta is not live, put Aangan after Ukalo.
2. **Landing page:** no change. `project.json` has `showOnHome: false`, handled the same way as Ukalo.
3. **Work page:** add its entry with `workCard` and `cover`.
4. **Case page `/work/aangan`:** same template. All sections are `layout: "full"`. Use each image's own `width` and `height`. Use `hero.mobile` with its `media` query and the light `hero.titleColor`. On desktop keep the title to the left of the tower. Check that the title, Back button and site header are readable at every width, in light and dark mode.
5. **Phone row:** four phones, centred when they all fit.
6. **"Open the live site":** a plain `<a>` to `/concepts/aangan/`, new tab, `rel="noopener"`.
7. **SEO:** title, description and share image from `seo`, through the same per-page mechanism. Add `/work/aangan` to the sitemap, not `/concepts/aangan/`.
8. **Hosting:** `/concepts/aangan/` must be served as files, like the other demos. Do not edit, lint, format, bundle or run image optimisation on anything inside it. The WebP files in `v/z/`, and the ones starting with `z` in `v/k/`, hold exact distances, so compressing them again breaks the turning tower and the flights.

## Rules

- Do not redesign or refactor anything else. No new dependencies.
- No rounded cards, gradients, glows or new animations around the images.
- Show `disclaimer`. Never call this client work, and do not invent results, quotes or numbers.
- Do not commit or deploy until I say so.

## Check before you finish

Run the production build and preview it. At 390, 768 and 1440 px wide:
1. The landing page shows the same projects as before, and Aangan appears nowhere on it.
2. `/work` and `/work/aangan` load directly and by navigation, with no console errors, missing images or sideways scroll.
3. `/concepts/aangan/` works from start to finish: dragging turns the tower without a jump, the slider goes from day to dusk to night, clicking a floor flies you to it and lands on the open plan, "Back to the tower" flies you out again, "Walk through it" puts you in the living room, the arrows lead to the other rooms, and "Book a visit" ends with a card that says nothing was sent.
4. The other projects look the same as before.

Tell me what you changed, file by file, and anything you could not test.
