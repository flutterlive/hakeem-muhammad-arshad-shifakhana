# Hakeem Muhammad Arshad Shifakhana

Traditional Unani & Herbal Care — a bilingual (Urdu / English) clinic website for
**Hakeem Muhammad Arshad Shifakhana**.

![Hakeem Muhammad Arshad Shifakhana](assets/banner.png)

## Live website

https://hakeem-muhammad-arshad-shifakhana.vercel.app/

## About this website

- Opens in **Urdu** (right-to-left) with a one-tap English toggle; the visitor's
  language choice is remembered.
- The card's sher (prayer) at the top:
  اے شافی محشر مجھے دستِ شفا دے ✦ میں جس کو دوا دوں تو اس کو شفا دے
- **19 services**, each with two condition-matched photos and a detail view
  (about, common signs, Unani approach, consultation steps, precautions):
  Shadi Course (pre-marital wellness), Jaryan, Men's Weakness, Ehtelam,
  Leucorrhea, Athra, Paralysis (Falij) support, Sugar (Diabetes) support,
  Blood Pressure support, Asthma (Dama) support, Joint Pain, Nervous Weakness,
  Piles (Bawaseer) support, Kidney Stones support, Skin Problems, Cervical Pain,
  Back Pain, General Weakness, Respiratory & Allergy.
- **Timing: Anytime — Available 24 Hours** (اوقات: کبھی بھی — 24 گھنٹے دستیاب).
- Contact by email, Facebook and TikTok (no clinic address or phone number is
  published on the website, by the clinic's choice):
  - Email: hakeemarshad85@gmail.com
  - Facebook: https://www.facebook.com/ArshadSabareDawakhana
  - TikTok: https://www.tiktok.com/@arshadsabaredawakhana
- Traditional guidance on this site is supportive care and does not replace
  professional medical advice, diagnosis or treatment.

## How this project runs

This is a static website — no build step and no dependencies.

- Open `index.html` directly in a browser, or serve the folder:
  `python3 -m http.server 8000` then visit `http://localhost:8000/`
- Images live in `assets/` and are referenced with relative paths.
- `build_project.py` regenerates `index.html` and `assets/` from the design
  export (extracts inlined images and sets the canonical URL).

## Deployment

- GitHub: https://github.com/flutterlive/hakeem-muhammad-arshad-shifakhana
- Vercel project `hakeem-muhammad-arshad-shifakhana` (preset: Other,
  root directory `./`, production branch `main`). Every push to `main`
  redeploys the live site automatically.
