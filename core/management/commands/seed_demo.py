"""Load sample content so every page has something to show.

    python manage.py seed_demo          # adds sample data (skips if products exist)
    python manage.py seed_demo --reset  # wipes catalog/projects/testimonials/clients first

Replace the samples with real content from the admin at /admin/.
"""
from django.core.management.base import BaseCommand

from catalog.models import Brochure, Category, Product
from core.models import Client, Testimonial
from portfolio.models import Project

CATEGORIES = [
    ('Modular Kitchens', 'L, U, parallel & island kitchens in premium finishes.'),
    ('Kitchen Accessories', 'Tall units, pull-outs, carousels and organisers.'),
    ('Wardrobes', 'Sliding, hinged & walk-in wardrobes with smart storage.'),
    ('Living Room', 'TV units, crockery units, panelling and storage.'),
    ('Office Furniture', 'Workstations, executive desks, storage & seating.'),
    ('Government & Institutional', 'Specification-grade furniture for departments, schools & hospitals.'),
]

PRODUCTS = [
    # category, name, code, short, material, finish, dimensions, warranty, price, featured
    ('Modular Kitchens', 'Aurora L-Shaped Kitchen', 'FE-MK-101', 'Space-smart L-shaped kitchen with handle-less acrylic shutters.', 'BWP Ply carcass', 'High-gloss acrylic', 'Custom to site', '10 years', 'Starting ₹1,85,000', True),
    ('Modular Kitchens', 'Nordic Island Kitchen', 'FE-MK-102', 'Open-plan island kitchen with breakfast counter and tall pantry.', 'HDHMR + BWP Ply', 'Matte PU lacquer', 'Custom to site', '10 years', 'Starting ₹3,40,000', True),
    ('Modular Kitchens', 'Classic U-Shaped Kitchen', 'FE-MK-103', 'Maximum storage U-shape with profile-handle shutters.', 'BWP Ply carcass', 'Anti-fingerprint laminate', 'Custom to site', '10 years', 'Starting ₹2,25,000', False),
    ('Modular Kitchens', 'Urban Parallel Kitchen', 'FE-MK-104', 'Efficient galley layout ideal for apartments.', 'HDHMR', 'Membrane / laminate', 'Custom to site', '5 years', 'Starting ₹1,25,000', True),
    ('Kitchen Accessories', 'Tall Pantry Unit', 'FE-KA-201', 'Full-height pull-out pantry with soft-close runners.', 'Powder-coated steel', 'Anthracite grey', '450–600 mm wide', '5 years', '', False),
    ('Kitchen Accessories', 'Magic Corner Carousel', 'FE-KA-202', 'Unlock blind-corner storage with swing-out trays.', 'Steel + wire', 'Chrome', 'For 900 mm corner', '5 years', '', True),
    ('Wardrobes', 'Sliding Glass Wardrobe', 'FE-WD-301', 'Floor-to-ceiling wardrobe with tinted glass sliding doors.', 'HDHMR', 'Lacquered glass', 'Custom', '10 years', 'Starting ₹1,450 / sq.ft', True),
    ('Wardrobes', 'Walk-in Wardrobe System', 'FE-WD-302', 'Open walk-in system with lighting, drawers and shoe racks.', 'BWP Ply', 'Wood-grain laminate', 'Custom', '10 years', '', False),
    ('Living Room', 'Floating TV Unit', 'FE-LR-401', 'Wall-mounted TV unit with fluted panel and LED profile.', 'MDF + Ply', 'PU + veneer', '2400 × 450 mm', '5 years', '', True),
    ('Living Room', 'Crockery Display Unit', 'FE-LR-402', 'Glass-front crockery unit with internal lighting.', 'Ply', 'Laminate + glass', '1200 × 2100 mm', '5 years', '', False),
    ('Office Furniture', 'Linear Workstation (4-seater)', 'FE-OF-501', 'Modular workstation with privacy screens and cable management.', 'Pre-lam particle board + MS frame', 'Oak / white', '1200 × 600 mm per seat', '3 years', '', True),
    ('Office Furniture', 'Executive Desk with Side Return', 'FE-OF-502', 'L-shaped executive table with pedestal and ERU.', 'Ply + veneer', 'Walnut veneer', '1800 × 900 mm', '3 years', '', False),
    ('Government & Institutional', 'Steel Almirah (Full Height)', 'FE-GI-601', 'Heavy-duty CRCA steel almirah with 4 shelves and locker.', 'CRCA steel 0.8–1 mm', 'Powder coated', '1980 × 915 × 485 mm', '5 years', 'Tender / GeM pricing', True),
    ('Government & Institutional', 'Classroom Desk-Bench (2-seater)', 'FE-GI-602', 'Durable dual desk-bench for schools and colleges.', 'MS tube + pre-lam board', 'Powder coat + laminate', '1200 × 750 mm', '3 years', 'Tender / GeM pricing', False),
    ('Government & Institutional', 'Hostel Bed with Storage', 'FE-GI-603', 'Single hostel bed with under-bed drawer and headboard shelf.', 'MS frame + ply', 'Powder coat + laminate', '1980 × 915 mm', '3 years', 'Tender / GeM pricing', False),
    ('Government & Institutional', 'Library Double-sided Rack', 'FE-GI-604', 'Adjustable 6-tier double-sided library rack.', 'CRCA steel', 'Powder coated', '2100 × 900 × 600 mm', '5 years', 'Tender / GeM pricing', False),
]

PROJECTS = [
    ('Sharma Residence – Island Kitchen', 'kitchen', 'Mr. & Mrs. Sharma', 'Noida', 2025, '180 sq.ft kitchen', 'Island kitchen, tall pantry, breakfast counter', 'A family kitchen opened up into the dining area with a matte-grey island and warm wood accents.', True),
    ('3BHK Complete Interiors', 'residential', 'Private client', 'Gurugram', 2025, '1,850 sq.ft', 'Kitchen, 3 wardrobes, TV unit, false ceiling, lighting', 'Turnkey interiors for a 3BHK apartment delivered in 45 days with a calm, contemporary palette.', True),
    ('District Collectorate Office Furniture', 'government', 'District Administration', 'Uttar Pradesh', 2024, '220 workstations', 'Workstations, officer tables, storage & seating', 'Supply and installation of modular office furniture for a district administrative office.', True),
    ('Government School Desk-Bench Supply', 'government', 'State Education Department', 'Multiple districts', 2024, '3,500 desk-benches', 'Manufacture, delivery and installation', 'Large-volume supply of durable classroom furniture to government schools across multiple districts.', True),
    ('Corporate Office Fit-out', 'commercial', 'IT services company', 'Delhi', 2023, '6,000 sq.ft', 'Cabins, workstations, conference & reception', 'A modern, collaborative office with acoustic panelling and ergonomic workstations.', True),
    ('Boutique Hotel Rooms', 'hospitality', 'Hotel group', 'Jaipur', 2023, '24 rooms', 'Beds, wardrobes, consoles & lobby furniture', 'Custom room furniture combining traditional motifs with modern finishes.', True),
    ('Compact Parallel Kitchen', 'kitchen', 'Private client', 'Ghaziabad', 2025, '70 sq.ft', 'Parallel kitchen with loft storage', 'Every inch maximised in a compact apartment kitchen with handle-less shutters.', False),
    ('Hospital Ward Furniture', 'government', 'Government hospital', 'Lucknow', 2023, '300 beds', 'Bedside lockers, almirahs & nursing station', 'Hygienic, easy-to-clean furniture supply for a government hospital expansion.', False),
]

TESTIMONIALS = [
    ('Anjali Sharma', 'Homeowner, Noida', 'kitchen', 5, True, 'FURNEDGE designed our island kitchen exactly the way we imagined. The 3D design helped us finalise everything before production and the installation was finished in just 4 days. The finish is excellent!'),
    ('Rohit Verma', 'Homeowner, Gurugram', 'interior', 5, True, 'We handed over our entire 3BHK and got it back ready to move in, on time. Transparent pricing and a very responsive team. Highly recommended.'),
    ('Procurement Officer', 'District Administration, U.P.', 'government', 5, True, 'Brij Enterprises delivered 220 workstations to specification and on schedule. Documentation and after-sales support were handled professionally.'),
    ('Neha Kapoor', 'Office Manager, Delhi', 'furniture', 4, True, 'Our office fit-out looks fantastic. The team was flexible with changes and finished well within the timeline.'),
    ('Vikram Singh', 'Hotel Owner, Jaipur', 'interior', 5, False, 'The custom room furniture has been loved by our guests. Great craftsmanship and attention to detail.'),
    ('Pooja Mehta', 'Homeowner, Ghaziabad', 'kitchen', 5, False, 'Small kitchen, big storage! They used every corner smartly. Soft-close drawers and the finish quality are top-notch.'),
]

CLIENTS = [
    ('District Administration', True), ('State Education Dept.', True), ('Public Health Dept.', True),
    ('Municipal Corporation', True), ('PSU Office', True), ('Corporate Clients', False),
]

BROCHURES = [
    ('Modular Kitchen Catalog 2026', 'Layouts, finishes, hardware and accessories.', 32),
    ('Wardrobes & Living Catalog', 'Wardrobes, TV units, crockery and storage.', 24),
    ('Government & Institutional Furniture', 'Office, education, hostel and hospital furniture with specifications.', 40),
]


class Command(BaseCommand):
    help = 'Load sample content for the FURNEDGE website.'

    def add_arguments(self, parser):
        parser.add_argument('--reset', action='store_true', help='Delete existing sample content first')

    def handle(self, *args, reset=False, **opts):
        if reset:
            Product.objects.all().delete()
            Category.objects.all().delete()
            Project.objects.all().delete()
            Testimonial.objects.all().delete()
            Client.objects.all().delete()
            Brochure.objects.all().delete()
        elif Product.objects.exists():
            self.stdout.write(self.style.WARNING('Content already exists – use --reset to reload samples.'))
            return

        cats = {}
        for i, (name, desc) in enumerate(CATEGORIES):
            cats[name] = Category.objects.create(name=name, description=desc, order=i)
        for i, (cat, name, code, short, mat, fin, dim, war, price, feat) in enumerate(PRODUCTS):
            Product.objects.create(
                category=cats[cat], name=name, code=code, short_description=short,
                description=f'{short}\n\nAvailable in multiple sizes, colours and finishes. '
                            'Our designer will help you customise it for your space.',
                material=mat, finish=fin, dimensions=dim, warranty=war, price_note=price,
                is_featured=feat, order=i,
            )
        for i, (title, sector, client, loc, year, area, scope, summary, feat) in enumerate(PROJECTS):
            Project.objects.create(
                title=title, sector=sector, client_name=client, location=loc, year=year, area=area,
                scope=scope, summary=summary, is_featured=feat, order=i,
                description=summary + '\n\nUpload real photos for this project from the admin panel '
                                      '(Projects → this project → Images).',
            )
        for name, desig, kind, rating, feat, msg in TESTIMONIALS:
            Testimonial.objects.create(name=name, designation=desig, project_type=kind, rating=rating,
                                       is_featured=feat, is_approved=True, message=msg)
        for i, (name, gov) in enumerate(CLIENTS):
            Client.objects.create(name=name, is_government=gov, order=i)
        for i, (title, desc, pages) in enumerate(BROCHURES):
            Brochure.objects.create(title=title, description=desc, pages=pages, order=i)

        self.stdout.write(self.style.SUCCESS('Sample content loaded.'))
