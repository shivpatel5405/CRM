from datetime import timedelta
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.utils import timezone
from accounts.models import User
from customers.models import Customer, Contact, Note
from leads.models import Lead
from opportunities.models import Opportunity
from tasks.models import Task


class Command(BaseCommand):
    help = "Seed additional demo Sales Representatives with customers, leads, deals, and tasks."

    def handle(self, *args, **options):
        now = timezone.now()
        today = now.date()

        demo_reps = [
            {
                'username': 'sales2',
                'first_name': 'Priya',
                'last_name': 'Sharma',
                'email': 'priya.sharma@crmdemo.com',
                'phone': '+1-555-0202',
                'bio': 'Enterprise SaaS Account Executive focusing on FinTech.',
                'customers': [
                    {
                        'name': 'FinEdge Analytics',
                        'email': 'accounts@finedge.io',
                        'phone': '+1-555-3101',
                        'company': 'FinEdge Analytics Inc.',
                        'status': Customer.Status.ACTIVE,
                        'contact': ('Rohan', 'Mehta', 'rohan@finedge.io', 'VP of Engineering'),
                        'note': 'Completed onboarding kickoff; interested in annual seat expansion.',
                    },
                    {
                        'name': 'Apex Logistics Group',
                        'email': 'procurement@apexlogistics.com',
                        'phone': '+1-555-3102',
                        'company': 'Apex Logistics Group',
                        'status': Customer.Status.ACTIVE,
                        'contact': ('Elena', 'Gomez', 'elena@apexlogistics.com', 'Operations Director'),
                        'note': 'Requested quarterly business review next month.',
                    },
                ],
                'leads': [
                    {
                        'title': 'Multi-Region CRM Rollout',
                        'first_name': 'David',
                        'last_name': 'Kim',
                        'company': 'NovaPay Systems',
                        'email': 'dkim@novapay.io',
                        'phone': '+1-555-4101',
                        'source': Lead.Source.LINKEDIN,
                        'status': Lead.Status.QUALIFIED,
                        'priority': Lead.Priority.HIGH,
                        'estimated_value': Decimal('28500.00'),
                        'follow_up_date': today + timedelta(days=2),
                    },
                    {
                        'title': 'Compliance Workflow Automation',
                        'first_name': 'Sarah',
                        'last_name': 'Jenkins',
                        'company': 'ClearVault Finance',
                        'email': 'sjenkins@clearvault.com',
                        'phone': '+1-555-4102',
                        'source': Lead.Source.REFERRAL,
                        'status': Lead.Status.PROPOSAL,
                        'priority': Lead.Priority.MEDIUM,
                        'estimated_value': Decimal('16000.00'),
                        'follow_up_date': today + timedelta(days=4),
                    },
                ],
                'opportunities': [
                    {
                        'name': 'FinEdge 200-Seat Annual Expansion',
                        'customer_email': 'accounts@finedge.io',
                        'amount': Decimal('42000.00'),
                        'stage': Opportunity.Stage.NEGOTIATION,
                        'probability': 80,
                        'expected_closing_date': today + timedelta(days=10),
                    },
                    {
                        'name': 'Apex Fleet Portal Integration',
                        'customer_email': 'procurement@apexlogistics.com',
                        'amount': Decimal('19500.00'),
                        'stage': Opportunity.Stage.CLOSED_WON,
                        'probability': 100,
                        'expected_closing_date': today - timedelta(days=3),
                    },
                ],
                'tasks': [
                    {
                        'title': 'Send revised MSA to FinEdge Legal',
                        'description': 'Include updated SLA addendum and volume discount.',
                        'task_type': Task.TaskType.FOLLOW_UP,
                        'priority': Task.Priority.HIGH,
                        'status': Task.Status.IN_PROGRESS,
                        'due_date': now + timedelta(days=1),
                        'customer_email': 'accounts@finedge.io',
                    },
                    {
                        'title': 'Discovery call with NovaPay CTO',
                        'description': 'Walk through API rate limits and SSO integration.',
                        'task_type': Task.TaskType.CALL,
                        'priority': Task.Priority.HIGH,
                        'status': Task.Status.PENDING,
                        'due_date': now - timedelta(hours=5),
                        'lead_email': 'dkim@novapay.io',
                    },
                ],
            },
            {
                'username': 'sales3',
                'first_name': 'Alex',
                'last_name': 'Rivera',
                'email': 'alex.rivera@crmdemo.com',
                'phone': '+1-555-0203',
                'bio': 'Mid-Market Sales Representative covering Healthcare & BioTech.',
                'customers': [
                    {
                        'name': 'MedCore Diagnostics',
                        'email': 'it@medcoredx.org',
                        'phone': '+1-555-3201',
                        'company': 'MedCore Diagnostics',
                        'status': Customer.Status.ACTIVE,
                        'contact': ('Hannah', 'Brooks', 'hbrooks@medcoredx.org', 'IT Manager'),
                        'note': 'HIPAA compliance checklist approved by security team.',
                    },
                    {
                        'name': 'BioPulse Labs',
                        'email': 'ops@biopulselabs.com',
                        'phone': '+1-555-3202',
                        'company': 'BioPulse Labs',
                        'status': Customer.Status.ACTIVE,
                        'contact': ('Liam', 'OConnor', 'liam@biopulselabs.com', 'Head of Lab Ops'),
                        'note': 'Pilot team of 25 users actively logging daily tasks.',
                    },
                ],
                'leads': [
                    {
                        'title': 'Clinical Trial Partner Portal',
                        'first_name': 'Nina',
                        'last_name': 'Patel',
                        'company': 'Veridian Health',
                        'email': 'npatel@veridianhealth.com',
                        'phone': '+1-555-4201',
                        'source': Lead.Source.EVENT,
                        'status': Lead.Status.CONTACTED,
                        'priority': Lead.Priority.HIGH,
                        'estimated_value': Decimal('34000.00'),
                        'follow_up_date': today + timedelta(days=3),
                    },
                    {
                        'title': 'Lab Inventory Sync Add-on',
                        'first_name': 'Marcus',
                        'last_name': 'Chen',
                        'company': 'Helix Genomics',
                        'email': 'mchen@helixgenomics.io',
                        'phone': '+1-555-4202',
                        'source': Lead.Source.WEBSITE,
                        'status': Lead.Status.NEW,
                        'priority': Lead.Priority.MEDIUM,
                        'estimated_value': Decimal('12500.00'),
                        'follow_up_date': today + timedelta(days=5),
                    },
                ],
                'opportunities': [
                    {
                        'name': 'MedCore Enterprise License Renewal',
                        'customer_email': 'it@medcoredx.org',
                        'amount': Decimal('55000.00'),
                        'stage': Opportunity.Stage.PROPOSAL,
                        'probability': 65,
                        'expected_closing_date': today + timedelta(days=18),
                    },
                    {
                        'name': 'BioPulse Lab-Wide Rollout',
                        'customer_email': 'ops@biopulselabs.com',
                        'amount': Decimal('24000.00'),
                        'stage': Opportunity.Stage.QUALIFICATION,
                        'probability': 45,
                        'expected_closing_date': today + timedelta(days=25),
                    },
                ],
                'tasks': [
                    {
                        'title': 'Executive demo for MedCore Board',
                        'description': 'Present ROI metrics from 90-day pilot.',
                        'task_type': Task.TaskType.MEETING,
                        'priority': Task.Priority.HIGH,
                        'status': Task.Status.PENDING,
                        'due_date': now + timedelta(days=2),
                        'customer_email': 'it@medcoredx.org',
                    },
                    {
                        'title': 'Prepare custom quote for Helix Genomics',
                        'description': 'Draft tiered pricing for 40 lab seats.',
                        'task_type': Task.TaskType.TASK,
                        'priority': Task.Priority.MEDIUM,
                        'status': Task.Status.PENDING,
                        'due_date': now + timedelta(days=3),
                        'lead_email': 'mchen@helixgenomics.io',
                    },
                ],
            },
            {
                'username': 'sales4',
                'first_name': 'Maya',
                'last_name': 'Lin',
                'email': 'maya.lin@crmdemo.com',
                'phone': '+1-555-0204',
                'bio': 'SMB & Growth Sales Representative for Retail & E-Commerce.',
                'customers': [
                    {
                        'name': 'UrbanCart Retail',
                        'email': 'growth@urbancart.shop',
                        'phone': '+1-555-3301',
                        'company': 'UrbanCart Retail Co.',
                        'status': Customer.Status.ACTIVE,
                        'contact': ('Chloe', 'Bennett', 'chloe@urbancart.shop', 'Head of Growth'),
                        'note': 'Expanding to 3 new regional warehouses in Q4.',
                    },
                    {
                        'name': 'BrightLeaf Organics',
                        'email': 'hello@brightleaforganics.com',
                        'phone': '+1-555-3302',
                        'company': 'BrightLeaf Organics',
                        'status': Customer.Status.ACTIVE,
                        'contact': ('Ethan', 'Wright', 'ethan@brightleaforganics.com', 'Founder'),
                        'note': 'Happy with support response times; good candidate for case study.',
                    },
                ],
                'leads': [
                    {
                        'title': 'Omnichannel Support Desk Sync',
                        'first_name': 'Olivia',
                        'last_name': 'Grant',
                        'company': 'StyleHaven',
                        'email': 'olivia@stylehaven.co',
                        'phone': '+1-555-4301',
                        'source': Lead.Source.COLD_CALL,
                        'status': Lead.Status.NEGOTIATION,
                        'priority': Lead.Priority.HIGH,
                        'estimated_value': Decimal('21000.00'),
                        'follow_up_date': today + timedelta(days=1),
                    },
                    {
                        'title': 'B2B Wholesale Pipeline Setup',
                        'first_name': 'Noah',
                        'last_name': 'Turner',
                        'company': 'CraftRoast Coffee',
                        'email': 'noah@craftroast.com',
                        'phone': '+1-555-4302',
                        'source': Lead.Source.WEBSITE,
                        'status': Lead.Status.QUALIFIED,
                        'priority': Lead.Priority.LOW,
                        'estimated_value': Decimal('9500.00'),
                        'follow_up_date': today + timedelta(days=6),
                    },
                ],
                'opportunities': [
                    {
                        'name': 'UrbanCart Holiday Season Upgrade',
                        'customer_email': 'growth@urbancart.shop',
                        'amount': Decimal('31000.00'),
                        'stage': Opportunity.Stage.CLOSED_WON,
                        'probability': 100,
                        'expected_closing_date': today - timedelta(days=1),
                    },
                    {
                        'name': 'BrightLeaf Wholesale Module',
                        'customer_email': 'hello@brightleaforganics.com',
                        'amount': Decimal('14500.00'),
                        'stage': Opportunity.Stage.NEEDS_ANALYSIS,
                        'probability': 50,
                        'expected_closing_date': today + timedelta(days=14),
                    },
                ],
                'tasks': [
                    {
                        'title': 'Check-in call with UrbanCart onboarding lead',
                        'description': 'Verify warehouse team accounts are provisioned.',
                        'task_type': Task.TaskType.CALL,
                        'priority': Task.Priority.MEDIUM,
                        'status': Task.Status.COMPLETED,
                        'due_date': now - timedelta(days=1),
                        'customer_email': 'growth@urbancart.shop',
                    },
                    {
                        'title': 'Follow up on StyleHaven contract signature',
                        'description': 'Confirm DocuSign receipt before end of week.',
                        'task_type': Task.TaskType.FOLLOW_UP,
                        'priority': Task.Priority.HIGH,
                        'status': Task.Status.PENDING,
                        'due_date': now + timedelta(hours=18),
                        'lead_email': 'olivia@stylehaven.co',
                    },
                ],
            },
        ]

        created_users = 0
        created_customers = 0
        created_leads = 0
        created_deals = 0
        created_tasks = 0

        for rep_data in demo_reps:
            user, u_created = User.objects.get_or_create(
                username=rep_data['username'],
                defaults={
                    'first_name': rep_data['first_name'],
                    'last_name': rep_data['last_name'],
                    'email': rep_data['email'],
                    'phone': rep_data['phone'],
                    'bio': rep_data['bio'],
                    'role': User.Role.SALES_REP,
                }
            )
            if u_created:
                user.set_password('sales123')
                user.save()
                created_users += 1

            customer_map = {}
            for c_data in rep_data['customers']:
                customer, c_created = Customer.objects.get_or_create(
                    email=c_data['email'],
                    defaults={
                        'name': c_data['name'],
                        'phone': c_data['phone'],
                        'company': c_data['company'],
                        'status': c_data['status'],
                        'assigned_to': user,
                    }
                )
                customer_map[c_data['email']] = customer
                if c_created:
                    created_customers += 1
                    fn, ln, c_email, desig = c_data['contact']
                    Contact.objects.get_or_create(
                        customer=customer,
                        email=c_email,
                        defaults={
                            'first_name': fn,
                            'last_name': ln,
                            'designation': desig,
                            'is_primary': True,
                        }
                    )
                    Note.objects.create(
                        author=user,
                        customer=customer,
                        content=c_data['note'],
                    )

            lead_map = {}
            for l_data in rep_data['leads']:
                lead, l_created = Lead.objects.get_or_create(
                    email=l_data['email'],
                    defaults={
                        'title': l_data['title'],
                        'first_name': l_data['first_name'],
                        'last_name': l_data['last_name'],
                        'company': l_data['company'],
                        'phone': l_data['phone'],
                        'source': l_data['source'],
                        'status': l_data['status'],
                        'priority': l_data['priority'],
                        'estimated_value': l_data['estimated_value'],
                        'follow_up_date': l_data['follow_up_date'],
                        'assigned_to': user,
                    }
                )
                lead_map[l_data['email']] = lead
                if l_created:
                    created_leads += 1

            for o_data in rep_data['opportunities']:
                customer = customer_map[o_data['customer_email']]
                _, o_created = Opportunity.objects.get_or_create(
                    name=o_data['name'],
                    customer=customer,
                    defaults={
                        'amount': o_data['amount'],
                        'stage': o_data['stage'],
                        'probability': o_data['probability'],
                        'expected_closing_date': o_data['expected_closing_date'],
                        'assigned_to': user,
                    }
                )
                if o_created:
                    created_deals += 1

            for t_data in rep_data['tasks']:
                customer = customer_map.get(t_data.get('customer_email'))
                lead = lead_map.get(t_data.get('lead_email'))
                _, t_created = Task.objects.get_or_create(
                    title=t_data['title'],
                    assigned_to=user,
                    defaults={
                        'description': t_data['description'],
                        'task_type': t_data['task_type'],
                        'priority': t_data['priority'],
                        'status': t_data['status'],
                        'due_date': t_data['due_date'],
                        'customer': customer,
                        'lead': lead,
                    }
                )
                if t_created:
                    created_tasks += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Demo seed complete: +{created_users} sales reps, "
                f"+{created_customers} customers, +{created_leads} leads, "
                f"+{created_deals} deals, +{created_tasks} tasks."
            )
        )
