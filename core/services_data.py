"""Content for the three service pages. Edit text here."""

SERVICES = {
    'modular-kitchens': {
        'title': 'Modular Kitchens',
        'eyebrow': 'New from FURNEDGE',
        'icon': 'kitchen',
        'headline': 'Kitchens built around the way you cook.',
        'intro': (
            'From compact parallel kitchens to grand islands, FURNEDGE designs, manufactures and installs '
            'modular kitchens with factory precision, moisture-resistant materials and hardware that lasts.'
        ),
        'features': [
            ('Layouts for every home', 'L-shape, U-shape, parallel, straight and island kitchens planned to your floor plan.'),
            ('BWP / HDHMR carcass', 'Boiling-water-proof ply and high-density boards that resist Indian-kitchen humidity.'),
            ('Premium finishes', 'Acrylic, PU lacquer, laminate, glass and membrane shutters in 100+ shades.'),
            ('Soft-close hardware', 'Branded hinges, tandem drawers, tall units, corner carousels and wicker baskets.'),
            ('3D design preview', 'See your kitchen in 3D before production begins – change anything, free.'),
            ('Up to 10-year warranty', 'Written warranty on carcass and hardware with prompt after-sales service.'),
        ],
        'steps': [
            ('Meet & measure', 'Free site visit and requirement discussion.'),
            ('3D design & quote', 'Detailed design with transparent, itemised pricing.'),
            ('Factory production', 'Precision cutting and edge-banding in our facility.'),
            ('Install in days', 'Clean, fast installation and handover.'),
        ],
        'category_slugs': ['modular-kitchens', 'kitchen-accessories'],
        'sector': 'kitchen',
        'enquiry_type': 'kitchen',
    },
    'interior-design': {
        'title': 'Interior Design',
        'eyebrow': 'Design & Build',
        'icon': 'interior',
        'headline': 'Interiors that feel personal – delivered turnkey.',
        'intro': (
            'Homes, offices and showrooms designed end-to-end: space planning, false ceilings, lighting, '
            'wardrobes, TV units, loose furniture and décor – managed by one accountable team.'
        ),
        'features': [
            ('Space planning', 'Functional layouts that make every square foot count.'),
            ('Wardrobes & storage', 'Sliding, hinged and walk-in wardrobes with smart internals.'),
            ('False ceiling & lighting', 'Gypsum and POP ceilings with layered, energy-efficient lighting.'),
            ('Living & bedroom', 'TV units, beds, study units, crockery units and panelling.'),
            ('Office interiors', 'Workstations, cabins, conference and reception areas.'),
            ('Turnkey execution', 'Civil, electrical, painting and furnishing under one contract.'),
        ],
        'steps': [
            ('Brief & moodboard', 'Understand your style, needs and budget.'),
            ('Concept & 3D', 'Layouts, materials and photo-real 3D views.'),
            ('Execution', 'Site supervision with a fixed timeline.'),
            ('Styling & handover', 'Final styling, cleaning and walkthrough.'),
        ],
        'category_slugs': ['wardrobes', 'living-room', 'office-furniture'],
        'sector': 'residential',
        'enquiry_type': 'interior',
    },
    'government-supply': {
        'title': 'Government & Institutional Supply',
        'eyebrow': 'B2G / B2B',
        'icon': 'government',
        'headline': 'Reliable furniture supply for government & institutions.',
        'intro': (
            'Through Brij Enterprises, we supply durable, specification-compliant furniture to government '
            'departments, PSUs, schools, hospitals and offices – on time and to tender requirements.'
        ),
        'features': [
            ('Tender & GeM ready', 'Experience with tender documentation, GeM orders and purchase orders.'),
            ('Specification compliant', 'Furniture manufactured to BIS / departmental specifications.'),
            ('Bulk capacity', 'Large-volume supply with consistent quality across batches.'),
            ('Office & workstation', 'Modular workstations, executive tables, chairs and storage.'),
            ('Education & hostel', 'Classroom desks, benches, library racks, hostel beds and lockers.'),
            ('Installation & AMC', 'Pan-site delivery, installation and annual maintenance support.'),
        ],
        'steps': [
            ('Requirement / BOQ', 'Share your tender, BOQ or specification.'),
            ('Sample & approval', 'Samples and technical compliance submitted.'),
            ('Manufacture & QC', 'Batch production with quality checks.'),
            ('Deliver & install', 'Scheduled delivery, installation and sign-off.'),
        ],
        'category_slugs': ['government-institutional', 'office-furniture'],
        'sector': 'government',
        'enquiry_type': 'government',
    },
}
