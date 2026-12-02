"""
seed_all — full demo dataset for every model, Surat-only.

Covers what seed_demo doesn't: billing plans, extra brokers/builders/clients,
properties in every status (pending/active/inactive/sold), builder projects,
inquiries, saved properties, subscriptions + invoices, admin activity log.

Idempotent — safe to re-run. Run seed_demo first (cities/localities/base broker).

Usage: python3 manage.py seed_all
"""
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta

from users.models import User, Role
from properties.models import (
    City, Locality, Property, PropertyType, ListingType, PropertyStatus,
    Project, ProjectType, ProjectStatus, Inquiry, SavedProperty,
)
from billing.models import Plan, PlanName, Subscription, SubscriptionStatus, Invoice, InvoiceStatus
from control.models import AdminLog

SURAT = 'Surat'


class Command(BaseCommand):
    help = 'Seed full demo dataset (billing, users, properties, projects, inquiries, saves, admin log) — Surat only'

    def handle(self, *args, **options):
        city = City.objects.filter(name__iexact=SURAT).first()
        if not city:
            self.stderr.write(self.style.ERROR('No Surat city found — run `python3 manage.py seed_demo` first.'))
            raise SystemExit(1)

        loc = {l.name: l for l in Locality.objects.filter(city=city)}

        plans = self._seed_plans()
        brokers = self._seed_brokers()
        builders = self._seed_builders()
        clients = self._seed_clients()
        self._seed_properties(city, loc, brokers)
        self._seed_projects(city, loc, builders)
        self._seed_subscriptions(plans, brokers, builders)
        self._seed_inquiries(clients)
        self._seed_saved_properties(clients)
        self._seed_admin_log()

        self.stdout.write(self.style.SUCCESS('\nDone. Full dataset seeded for Surat.'))
        self._print_totals()

    # ------------------------------------------------------------------
    def _seed_plans(self):
        data = [
            dict(name=PlanName.FREE, display_name='Free', price=0,
                 listing_limit=2, project_limit=1, duration_days=36500,
                 features='Basic listing,Email support'),
            dict(name=PlanName.BASIC, display_name='Basic', price=999,
                 listing_limit=10, project_limit=5, duration_days=30,
                 features='Priority listing,Phone support,Basic analytics'),
            dict(name=PlanName.PRO, display_name='Pro', price=2499,
                 listing_limit=0, project_limit=0, duration_days=30,
                 features='Unlimited listings,Unlimited projects,Featured badge,Dedicated support,Advanced analytics'),
        ]
        plans = {}
        for d in data:
            name = d.pop('name')
            plan, _ = Plan.objects.update_or_create(name=name, defaults=d)
            plans[name] = plan
        self.stdout.write(f'Plans: {Plan.objects.count()}')
        return plans

    # ------------------------------------------------------------------
    def _make_user(self, email, full_name, role, phone, password='test1234', **extra):
        user, created = User.objects.get_or_create(
            email=email,
            defaults={'full_name': full_name, 'role': role, 'phone': phone, **extra},
        )
        if created:
            user.set_password(password)
            user.save()
        return user

    def _seed_brokers(self):
        data = [
            ('broker@propsurat.in', 'Rajesh Patel', '+91 98765 43210'),
            ('priya.broker@propsurat.in', 'Priya Shah', '+91 98765 11122'),
            ('anil.broker@propsurat.in', 'Anil Desai', '+91 98765 22233'),
            ('meera.broker@propsurat.in', 'Meera Joshi', '+91 98765 33344'),
        ]
        brokers = []
        for email, name, phone in data:
            b = self._make_user(email, name, Role.BROKER, phone, password='broker1234')
            b.is_verified = True
            b.save(update_fields=['is_verified'])
            b.profile.city = SURAT
            b.profile.rera_number = f'GJ/RERA/AGT/{b.pk:04d}'
            b.profile.save()
            brokers.append(b)
        self.stdout.write(f'Brokers: {len(brokers)}')
        return brokers

    def _seed_builders(self):
        data = [
            ('builder@propsurat.in', 'Kiran Patel', '+91 97000 11111', 'Patel Realty Group'),
            ('mahesh.builder@propsurat.in', 'Mahesh Shah', '+91 97000 22222', 'Shah Infra Developers'),
            ('nikhil.builder@propsurat.in', 'Nikhil Rana', '+91 97000 33333', 'Rana Constructions'),
        ]
        builders = []
        for email, name, phone, company in data:
            u = self._make_user(email, name, Role.BUILDER, phone)
            u.profile.company_name = company
            u.profile.rera_number = f'GJ/RERA/BLD/{u.pk:04d}'
            u.profile.website = f'https://{company.lower().replace(" ", "")}.in'
            u.profile.save()
            builders.append(u)
        self.stdout.write(f'Builders: {len(builders)}')
        return builders

    def _seed_clients(self):
        data = [
            ('client@propsurat.in', 'Rohit Mehta', '+91 90000 00001'),
            ('sneha.client@propsurat.in', 'Sneha Gandhi', '+91 90000 00002'),
            ('vikas.client@propsurat.in', 'Vikas Rana', '+91 90000 00003'),
            ('pooja.client@propsurat.in', 'Pooja Trivedi', '+91 90000 00004'),
            ('arjun.client@propsurat.in', 'Arjun Soni', '+91 90000 00005'),
        ]
        clients = [self._make_user(email, name, Role.CLIENT, phone) for email, name, phone in data]
        self.stdout.write(f'Clients: {len(clients)}')
        return clients

    # ------------------------------------------------------------------
    def _seed_properties(self, city, loc, brokers):
        b = {i: brokers[i % len(brokers)] for i in range(20)}
        extra = [
            # (title, locality, type, listing, status, price, area, bed, bath, furnishing, amenities, broker_idx, featured)
            ('2 BHK Flat for Sale, Katargam', 'Katargam', PropertyType.APARTMENT, ListingType.SALE,
             PropertyStatus.PENDING, 4200000, 1050, 2, 2, 'unfurnished', 'Parking,Lift,Security', 1, False),
            ('3 BHK Flat, Varachha', 'Varachha', PropertyType.APARTMENT, ListingType.SALE,
             PropertyStatus.PENDING, 6100000, 1380, 3, 2, 'semi', 'Gym,Parking,Security,Lift', 2, False),
            ('PG for Boys, Dumas Road', 'Dumas', PropertyType.PG, ListingType.PG,
             PropertyStatus.ACTIVE, 8000, 180, 1, 1, 'furnished', 'WiFi,Food,Laundry,AC', 3, False),
            ('1 BHK Studio, Palanpur', 'Palanpur', PropertyType.APARTMENT, ListingType.RENT,
             PropertyStatus.ACTIVE, 12000, 550, 1, 1, 'semi', 'Parking,Security', 1, False),
            ('Shop on Rent, VIP Road', 'VIP Road', PropertyType.COMMERCIAL_SHOP, ListingType.RENT,
             PropertyStatus.ACTIVE, 45000, 650, None, 1, 'unfurnished', '24x7 Power,Security,Parking', 2, False),
            ('4 BHK Penthouse, Vesu', 'Vesu', PropertyType.APARTMENT, ListingType.SALE,
             PropertyStatus.ACTIVE, 24500000, 3400, 4, 4, 'furnished', 'Pool,Gym,Clubhouse,Terrace Garden,Security', 3, True),
            ('2 BHK Resale Flat, Adajan', 'Adajan', PropertyType.APARTMENT, ListingType.SALE,
             PropertyStatus.SOLD, 5200000, 1020, 2, 2, 'semi', 'Parking,Lift', 1, False),
            ('3 BHK Flat, Athwa (Rejected Listing)', 'Athwa', PropertyType.APARTMENT, ListingType.SALE,
             PropertyStatus.INACTIVE, 7800000, 1500, 3, 3, 'unfurnished', 'Parking,Security', 2, False),
            ('Independent House, Pal', 'Pal', PropertyType.HOUSE, ListingType.SALE,
             PropertyStatus.PENDING, 9500000, 2100, 3, 3, 'unfurnished', 'Garden,Parking,Borewell', 3, False),
            ('Commercial Office, City Light', 'City Light', PropertyType.COMMERCIAL_OFFICE, ListingType.SALE,
             PropertyStatus.ACTIVE, 12500000, 2200, None, 2, 'unfurnished', 'Lift,Parking,Power Backup,CCTV', 1, False),
        ]
        created_n = 0
        for (title, loc_name, ptype, ltype, status, price, area, bed, bath, furn, amen, bidx, featured) in extra:
            prop, was_created = Property.objects.get_or_create(
                title=title,
                defaults=dict(
                    broker=b[bidx], city=city, locality=loc.get(loc_name),
                    property_type=ptype, listing_type=ltype, status=status,
                    price=Decimal(price), area_sqft=area, bedrooms=bed, bathrooms=bath,
                    furnishing=furn, amenities=amen, is_featured=featured,
                    is_rera_verified=(status == PropertyStatus.ACTIVE),
                    rera_id=f'GJ/RERA/SURAT/2024/{100 + created_n}' if status == PropertyStatus.ACTIVE else '',
                    description=f'{title} — Surat. Contact broker for site visit.',
                ),
            )
            if was_created:
                created_n += 1
        self.stdout.write(f'Extra properties: +{created_n} (total now {Property.objects.count()})')

    # ------------------------------------------------------------------
    def _seed_projects(self, city, loc, builders):
        data = [
            ('Patel Horizon, Vesu', 'Vesu', ProjectType.RESIDENTIAL, ProjectStatus.ONGOING,
             6500000, 9500000, 120, 72, 55, builders[0], 'GJ/RERA/PRJ/2024/501'),
            ('Shah Business Hub, City Light', 'City Light', ProjectType.COMMERCIAL, ProjectStatus.UPCOMING,
             8500000, 18000000, 60, 0, 0, builders[1] if len(builders) > 1 else builders[0], 'GJ/RERA/PRJ/2024/502'),
            ('Rana Greens, Pal', 'Pal', ProjectType.RESIDENTIAL, ProjectStatus.COMPLETED,
             4200000, 7200000, 200, 200, 100, builders[2] if len(builders) > 2 else builders[0], 'GJ/RERA/PRJ/2023/311'),
            ('Patel Mixed Towers, Adajan', 'Adajan', ProjectType.MIXED, ProjectStatus.ONGOING,
             5500000, 12000000, 150, 60, 40, builders[0], 'GJ/RERA/PRJ/2024/515'),
        ]
        created_n = 0
        for (name, loc_name, ptype, status, pmin, pmax, total, sold, pct, builder, rera) in data:
            proj, was_created = Project.objects.get_or_create(
                name=name,
                defaults=dict(
                    builder=builder, city=city, locality=loc.get(loc_name),
                    project_type=ptype, status=status,
                    price_min=Decimal(pmin), price_max=Decimal(pmax),
                    total_units=total, sold_units=sold, available_units=total - sold,
                    completion_pct=pct, rera_id=rera, is_rera_verified=True,
                    expected_possession=timezone.now().date() + timedelta(days=365),
                    description=f'{name} by {builder.profile.company_name or builder.full_name}.',
                ),
            )
            if was_created:
                created_n += 1
        self.stdout.write(f'Projects: +{created_n} (total now {Project.objects.count()})')

    # ------------------------------------------------------------------
    def _seed_subscriptions(self, plans, brokers, builders):
        now = timezone.now()
        upgrades = [
            (brokers[0], plans[PlanName.PRO]),
            (brokers[1], plans[PlanName.BASIC]) if len(brokers) > 1 else None,
            (builders[0], plans[PlanName.BASIC]),
        ]
        n = 0
        for item in upgrades:
            if not item:
                continue
            user, plan = item
            sub, _ = Subscription.objects.update_or_create(
                user=user,
                defaults=dict(
                    plan=plan, status=SubscriptionStatus.ACTIVE,
                    started_at=now - timedelta(days=5),
                    expires_at=now + timedelta(days=plan.duration_days - 5),
                ),
            )
            if not Invoice.objects.filter(subscription=sub).exists():
                import uuid
                Invoice.objects.create(
                    subscription=sub, user=user, plan=plan, amount=plan.price,
                    status=InvoiceStatus.PAID, payment_method='Demo Payment',
                    transaction_id=f'DEMO-{str(uuid.uuid4())[:12].upper()}',
                    paid_at=now - timedelta(days=5),
                )
            n += 1
        self.stdout.write(f'Subscriptions upgraded: {n} (rest stay on implicit Free plan)')

    # ------------------------------------------------------------------
    def _seed_inquiries(self, clients):
        active_props = list(Property.objects.filter(status=PropertyStatus.ACTIVE)[:8])
        if not active_props:
            return
        samples = [
            'Site visit kab possible hai?',
            'Price negotiable hai kya?',
            'Loan/EMI options available hain?',
            'Possession date kya hai?',
            'Kya ye property RERA verified hai?',
        ]
        n = 0
        for i, prop in enumerate(active_props):
            client = clients[i % len(clients)]
            _, created = Inquiry.objects.get_or_create(
                property=prop, client=client,
                defaults=dict(
                    name=client.full_name, phone=client.phone or '+91 90000 00000',
                    email=client.email, message=samples[i % len(samples)],
                    is_read=(i % 3 == 0),
                ),
            )
            if created:
                n += 1
        self.stdout.write(f'Inquiries: +{n} (total now {Inquiry.objects.count()})')

    # ------------------------------------------------------------------
    def _seed_saved_properties(self, clients):
        active_props = list(Property.objects.filter(status=PropertyStatus.ACTIVE))
        n = 0
        for i, client in enumerate(clients):
            for prop in active_props[i:i + 2]:
                _, created = SavedProperty.objects.get_or_create(user=client, property=prop)
                if created:
                    n += 1
        self.stdout.write(f'Saved properties: +{n} (total now {SavedProperty.objects.count()})')

    # ------------------------------------------------------------------
    def _seed_admin_log(self):
        admin = User.objects.filter(role=Role.GLOBAL_ADMIN).first()
        city_admin = User.objects.filter(role=Role.CITY_ADMIN).first()
        actor = city_admin or admin
        if not actor:
            return
        target = User.objects.filter(role=Role.BROKER).first()
        samples = [
            ('approve_listing', 'Approved a pending Surat listing'),
            ('verify_broker', 'Verified broker RERA details'),
        ]
        n = 0
        for action, details in samples:
            _, created = AdminLog.objects.get_or_create(
                admin=actor, action=action, target_user=target, details=details,
            )
            if created:
                n += 1
        self.stdout.write(f'Admin log entries: +{n} (total now {AdminLog.objects.count()})')

    # ------------------------------------------------------------------
    def _print_totals(self):
        self.stdout.write(
            f'Users={User.objects.count()} Properties={Property.objects.count()} '
            f'Projects={Project.objects.count()} Plans={Plan.objects.count()} '
            f'Subscriptions={Subscription.objects.count()} Invoices={Invoice.objects.count()} '
            f'Inquiries={Inquiry.objects.count()} Saved={SavedProperty.objects.count()} '
            f'AdminLog={AdminLog.objects.count()}'
        )
