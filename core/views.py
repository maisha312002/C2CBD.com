from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactForm

from .forms import ContactForm

# ---------------------------------------------------------------------------
# Reusable data for the six service pages.
# Keeping content here (instead of hardcoding it into templates) means you
# only ever edit ONE place when the company wants to change wording.
# ---------------------------------------------------------------------------
SERVICES = {
    'social': {
        'title': 'Consultancy on Social Compliance',
        'intro': (
            "C2C provides comprehensive Social Compliance Consultancy services "
            "to help organizations establish, implement, and maintain "
            "responsible workplace practices that meet national labor laws, "
            "international standards, and buyer requirements."
        ),
        'groups': [
            ('Social Compliance Gap Assessment', [
                'Factory compliance assessment against customer Codes of Conduct',
                'Identification of compliance gaps and risk areas',
                'Corrective Action Plan (CAP) development',
                'Follow-up monitoring and implementation support',
            ]),
            ('Labor Law Compliance', [
                'Compliance with Bangladesh Labour Act and Labour Rules',
                'Working hours and wage compliance',
                'Employment contracts and personnel documentation',
                'Leave, benefits, and legal entitlement compliance',
            ]),
            ('Occupational Health & Safety (OHS)', [
                'Workplace safety assessment',
                'Risk identification and hazard control',
                'Emergency preparedness and response planning',
                'PPE management and fire safety support',
            ]),
            ('Buyer & International Standards Preparation', [
                'amfori BSCI', 'Sedex SMETA (2-Pillar & 4-Pillar)',
                'WRAP', 'Customer-specific Codes of Conduct',
            ]),
            ('Training & Capacity Building', [
                'Social compliance awareness training',
                'Labor law and supervisor training',
                'Workplace harassment prevention',
                'Child labor and forced labor prevention',
            ]),
        ],
        'benefits': [
            'Improved compliance with local and international standards',
            'Enhanced buyer confidence and audit performance',
            'Reduced legal and operational risks',
            'Stronger reputation with global brands and stakeholders',
        ],
        'approach': [
            'Initial Assessment', 'Gap Analysis', 'Corrective Action Planning',
            'Implementation Support', 'Employee & Management Training',
            'Internal Audit and Monitoring', 'Continuous Improvement',
        ],
    },
    'environmental': {
        'title': 'Consultancy on Environmental Compliance',
        'intro': (
            "C2C provides comprehensive Environmental Compliance Consultancy "
            "services to help organizations meet environmental laws, "
            "international standards, customer requirements, and "
            "sustainability commitments."
        ),
        'groups': [
            ('Environmental Management System (EMS)', [
                'Development and implementation of EMS',
                'ISO 14001 consulting and implementation',
                'Environmental policy and objective development',
                'Environmental aspects and impacts assessment',
            ]),
            ('Resource Efficiency & Sustainability', [
                'Energy efficiency improvement',
                'Water conservation and management',
                'Waste minimization strategies',
                'Circular economy initiatives',
            ]),
            ('Waste & Water Management', [
                'Solid and hazardous waste management',
                'Waste segregation and recycling systems',
                'Wastewater monitoring and compliance',
            ]),
            ('Buyer & International Standards Preparation', [
                'ISO 14001 Environmental Management System',
                'LEED environmental practices (where applicable)',
                'Customer Environmental Codes of Conduct',
                'ESG environmental requirements',
            ]),
        ],
        'benefits': [
            'Compliance with environmental laws and regulations',
            'Reduced environmental risks and liabilities',
            'Better resource efficiency and cost savings',
            'Increased readiness for customer and certification audits',
        ],
        'approach': [
            'Environmental Compliance Assessment', 'Gap Analysis',
            'Legal Compliance Review', 'Environmental Risk Assessment',
            'Action Plan Development', 'System Implementation',
            'Training & Awareness', 'Internal Audit & Performance Monitoring',
        ],
    },
    'chemical': {
        'title': 'Consultancy on Chemical Compliance',
        'intro': (
            "C2C helps organizations build and maintain a compliant Chemical "
            "Management System, covering inventory, SDS management, storage "
            "and handling, risk assessment, and regulatory compliance."
        ),
        'groups': [
            ('Chemical Management System (CMS) Development', [
                'Chemical management policy development',
                'Chemical risk assessment and control',
                'Standard Operating Procedures (SOPs) for chemical handling',
            ]),
            ('Safety Data Sheet (SDS) Management', [
                'SDS collection and verification',
                'GHS-compliant chemical labeling',
                'Worker accessibility to chemical information',
            ]),
            ('Chemical Storage & Handling', [
                'Compatibility and segregation of chemicals',
                'Secondary containment requirements',
                'Spill prevention and control measures',
            ]),
            ('Chemical Regulatory Compliance', [
                'National chemical regulations compliance',
                'REACH awareness and implementation support',
                'ZDHC and MRSL awareness training',
            ]),
        ],
        'benefits': [
            'Improved chemical safety throughout operations',
            'Compliance with international buyer requirements',
            'Reduced chemical-related workplace risks',
            'Stronger supplier chemical management',
        ],
        'approach': [
            'Initial Chemical Compliance Assessment', 'Chemical Inventory Review',
            'Gap Analysis', 'Risk Assessment', 'System Development',
            'Implementation Support', 'Employee Training', 'Internal Audit',
        ],
    },
    'documentation': {
        'title': 'Policy, Procedure & Documentation Development',
        'intro': (
            "Well-developed documentation forms the foundation of an "
            "effective compliance management system. C2C develops "
            "customized policies, procedures, manuals, forms, and records "
            "aligned with your operations."
        ),
        'groups': [
            ('Policy Development', [
                'Social Compliance Policy', 'Environmental Policy',
                'Chemical Management Policy', 'Occupational Health & Safety Policy',
                'Anti-Bribery & Anti-Corruption Policy', 'Supplier Code of Conduct',
            ]),
            ('Standard Operating Procedures (SOPs)', [
                'Social & Environmental Compliance Management',
                'Human Resource Management',
                'Internal Audit Process',
                'Emergency Preparedness & Response',
            ]),
            ('Manuals & Management System Documentation', [
                'Employee Handbook', 'Compliance Manual',
                'Integrated Management System (IMS) Manual',
                'Emergency Response Manual',
            ]),
            ('Compliance Documentation Support', [
                'amfori BSCI', 'Sedex SMETA', 'WRAP', 'ISO 9001',
                'ISO 14001', 'ISO 45001', 'Higg FEM', 'ZDHC Chemical Management',
            ]),
        ],
        'benefits': [
            'Clear roles and responsibilities across the organization',
            'Compliance with legal, buyer, and certification requirements',
            'Improved audit readiness and document control',
            'Strong foundation for continual improvement',
        ],
        'approach': [
            'Understand organizational needs and applicable standards',
            'Review existing policies and documentation',
            'Conduct a documentation gap analysis',
            'Develop customized policies, procedures, and manuals',
            'Review and validate documents with management',
            'Support implementation through awareness sessions',
        ],
    },
    'customer-coc': {
        'title': 'Customer Code of Conduct & Customized Sustainable Solutions',
        'intro': (
            "C2C helps organizations understand, implement, and maintain "
            "compliance with customer-specific Codes of Conduct, while "
            "building customized, measurable sustainability solutions."
        ),
        'groups': [
            ('Customer Code of Conduct Services', [
                'Code of Conduct interpretation and implementation',
                'Compliance gap and factory readiness assessment',
                'Development of Corrective Action Plans (CAP)',
                'Worker interview preparation',
            ]),
            ('Standards & Customer Requirements', [
                'amfori BSCI', 'Sedex SMETA', 'WRAP', 'SLCP',
                'Responsible Business Alliance (RBA)', 'Higg FEM & FSLM', 'ZDHC',
            ]),
            ('Customized Sustainable Solutions', [
                'Sustainability roadmap development and ESG integration',
                'Energy efficiency and water conservation',
                'Worker well-being and Diversity, Equity & Inclusion (DEI)',
                'Supplier sustainability assessments and responsible sourcing',
            ]),
        ],
        'benefits': [
            'Meet customer-specific compliance requirements',
            'Improve audit performance and buyer confidence',
            'Strengthen ESG and sustainability performance',
            'Build resilient and responsible supply chains',
        ],
        'approach': [
            'Review customer requirements and business objectives',
            'Conduct compliance and sustainability gap assessments',
            'Develop improvement plans and Corrective Action Plans (CAP)',
            'Establish policies, procedures, and management systems',
            'Provide implementation support and employee training',
            'Drive continual improvement and sustainable business growth',
        ],
    },
}


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def services_overview(request):
    return render(request, 'services/overview.html', {'services': SERVICES})


def service_detail(request, slug):
    data = SERVICES.get(slug)
    if data is None:
        return redirect('services_overview')
    return render(request, 'services/detail.html', {'service': data, 'slug': slug})


def training(request):
    return render(request, 'training.html')


def fiber(request):
    return render(request, 'fiber.html')



def contact(request):

    if request.method == 'POST':

        form = ContactForm(request.POST)

        if form.is_valid():

            contact_message = form.save()

            # Send email to C2C
            send_mail(
                subject=f"New Contact Message: {contact_message.subject}",

                message=f"""
You have received a new message from the C2C website.

Name:
{contact_message.full_name}

Email:
{contact_message.email}

Subject:
{contact_message.subject}

Message:
{contact_message.message}
""",

                from_email='compliance2compliance.bd@gmail.com',

                recipient_list=['compliance2compliance.bd@gmail.com'],

                fail_silently=False,
            )

            messages.success(
                request,
                "Thank you! Your message has been sent successfully."
            )

            return redirect('contact')

    else:
        form = ContactForm()

    return render(
        request,
        'contact.html',
        {'form': form}
    )
