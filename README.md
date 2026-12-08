# FURNEDGE – Modular Kitchens & Interiors (Django website)

A Brij Enterprises venture. Dark-theme business website with a product catalog, project portfolio,
testimonials, enquiry/quote forms, and an admin panel for managing all content.

## Run locally (Windows / PowerShell)

```powershell
cd "g:\VS code projects\furnedge"
.\.venv\Scripts\Activate.ps1          # or create one: python -m venv .venv; pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo            # optional sample content (use --reset to reload)
python manage.py createsuperuser      # your admin login
python manage.py runserver
```

Website: http://127.0.0.1:8000/  ·  Admin: http://127.0.0.1:8000/admin/

## Pages

| Page | URL |
|---|---|
| Home (hero slider, services, categories, featured products, projects, testimonials, clients, enquiry form) | `/` |
| About | `/about/` |
| Services overview | `/services/` |
| Modular Kitchens / Interior Design / Government Supply | `/services/modular-kitchens/`, `/services/interior-design/`, `/services/government-supply/` |
| Product catalog (category filter + search + pagination) | `/catalog/` |
| Product detail (specs, gallery, Quote + WhatsApp buttons) | `/catalog/<product>/` |
| Download PDF catalogs | `/catalog/downloads/` |
| Projects portfolio (filter by sector) | `/projects/` |
| Project detail (facts, gallery with lightbox) | `/projects/<project>/` |
| Testimonials (filter + customer review form) | `/testimonials/` |
| Contact (info, form, map) | `/contact/` |
| Get a quote (pre-fills product via `?product=`) | `/get-a-quote/` |

## Managing content (Admin)

- **Hero slides** – home page banner photos (1920×900 recommended). If there are none, a built-in design is shown.
- **Categories / Products** – the catalog. Add a main image plus extra gallery images per product.
- **Brochures** – upload PDF catalogs for clients to download.
- **Projects** – past work. Add a cover image and gallery images.
- **Testimonials** – reviews submitted on the site arrive *unapproved*. Tick **Is approved** to publish, **Is featured** for the home page.
- **Clients** – names/logos for the “Trusted by” strip.
- **Enquiries** – every contact/quote form submission, with a status column (New → Contacted → Converted).

Anywhere a photo isn't uploaded yet, a branded placeholder is shown.

## Business details

Edit phone, WhatsApp, email, address, hours and social links in `SITE_INFO` in
`furnedge_site/settings.py`. Service page text is in `core/services_data.py`.

## Brand colours

Navy `#1F3864` · Amber `#C8862B` · Steel blue `#2E75B6` · Light gray `#F2F2F2`, on a dark background.
All styles are in `static/css/style.css` (variables at the top).

## Going live (checklist)

- Set environment variables `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, `DJANGO_ALLOWED_HOSTS=yourdomain.com`.
- `python manage.py collectstatic`, and serve `/static/` and `/media/` from your web server
  (Django does not serve uploads when DEBUG is off).
- Configure an email backend in `MAILERS` if you want enquiry notification emails.
