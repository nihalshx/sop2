# Velora — Shopify fashion theme

An Online Store 2.0 theme with a pastel fashion storefront: hero offer slider, category
carousel, promo banner grid, product cards with offer badges, a deal countdown and an
offer-alert popup. Animations use GSAP 3 (bundled in `assets/`, no CDN).

## Preview without a store

Open `demo/index.html`, or host the repository on any static host (Vercel, Netlify,
Cloudflare Pages, GitHub Pages) — the root `index.html` forwards to `demo/`.

## Install on Shopify

- **GitHub:** Online Store → Themes → Add theme → Connect from GitHub, pick this repository and branch.
- **Zip:** zip `assets config layout locales sections snippets templates` and upload it under Add theme → Upload zip file.
- **CLI:** `shopify theme dev --store your-store.myshopify.com`

A fresh install already looks like the demo: every image slot falls back to a bundled
`assets/demo-*.jpg` photo and the product grid shows sample cards until a collection is chosen.

## Offer badges

Set under Theme settings → Offer badges.

| Badge | Shown when |
| --- | --- |
| `-NN%` | the product has a compare-at price (percentage is calculated) |
| New | published within the configured number of days, or tagged `new` |
| Hot | tagged `hot` |
| Sold out | no variant is available |

The header menu badge ("Sale") is set in the Header section: enter the menu item title it should sit on.

## Offer popup

Footer group → Offer popup. It opens after a delay, counts down the time the code is held,
reveals the code with a confetti burst once an email is entered, and leaves a reminder tab
when closed. One exit-intent reminder is shown to visitors who closed it without taking the code.

Create the discount code in Shopify admin → Discounts with the same name as the section's
"Discount code" setting; it is applied to the visitor's checkout automatically once revealed.
Emails are saved as customers tagged `newsletter, offer-popup`.

## Before going live

- Replace the demo photos (AI generated) and the sample reviews with your own.
- The menu badge defaults to the item titled "Catalog".
