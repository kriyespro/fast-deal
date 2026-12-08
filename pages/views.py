from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views import View

from control.views import ControlAccessMixin


class PageView(View):
    template_name = None

    def get(self, request, *args, **kwargs):
        return render(request, self.template_name, self.get_context(request, **kwargs))

    def get_context(self, request, **kwargs):
        return {}


@method_decorator(login_required, name='dispatch')
class DashboardRedirectView(View):
    """Bare /dashboard/ → the logged-in user's own role-specific dashboard."""

    def get(self, request):
        from users.views import ROLE_DASHBOARD_MAP
        url_name = ROLE_DASHBOARD_MAP.get(request.user.role, 'home')
        return redirect(url_name)


class HomeView(PageView):
    template_name = 'pages/index.jinja'

    def get_context(self, request, **kwargs):
        from properties.services import get_featured_properties
        return {'featured_properties': get_featured_properties(limit=5)}


class ListingsView(PageView):
    template_name = 'pages/listings.jinja'


class PropertyDetailView(PageView):
    template_name = 'pages/property_detail.jinja'


class AgentsView(PageView):
    template_name = 'pages/agents.jinja'


class AgentDetailView(PageView):
    template_name = 'pages/agent_detail.jinja'


class NeighborhoodsView(PageView):
    template_name = 'pages/neighborhoods.jinja'


class AboutView(PageView):
    template_name = 'pages/about.jinja'

    def get_context(self, request, **kwargs):
        from .services import get_page_content
        from .models import PageContent
        return {'page_content': get_page_content(PageContent.ABOUT)}


class ContactView(PageView):
    template_name = 'pages/contact.jinja'

    def get_context(self, request, **kwargs):
        from .services import get_page_content
        from .models import PageContent
        return {'page_content': get_page_content(PageContent.CONTACT)}


class BlogView(PageView):
    template_name = 'pages/blog.jinja'


class BlogDetailView(PageView):
    template_name = 'pages/blog_detail.jinja'


def _require_role(user, *roles):
    from users.models import Role
    from django.core.exceptions import PermissionDenied
    allowed = set(roles)
    if user.role not in allowed:
        # Global admin may view any dashboard for support
        if user.role != Role.GLOBAL_ADMIN:
            raise PermissionDenied


@method_decorator(login_required, name='dispatch')
class DashboardClientView(View):
    template_name = 'pages/dashboard_client.jinja'

    def get(self, request):
        from users.models import Role
        _require_role(request.user, Role.CLIENT)
        from properties.models import Inquiry
        from properties.services import get_client_saved_properties
        my_inquiries = Inquiry.objects.filter(
            client=request.user
        ).select_related('property', 'property__broker', 'property__city').order_by('-created_at')[:20]
        saved_properties = get_client_saved_properties(request.user)
        return render(request, self.template_name, {
            'my_inquiries': my_inquiries,
            'saved_properties': saved_properties,
        })


@method_decorator(login_required, name='dispatch')
class DashboardBrokerView(View):
    template_name = 'pages/dashboard_broker.jinja'

    def get(self, request):
        from users.models import Role
        _require_role(request.user, Role.BROKER)
        from properties.services import get_broker_properties, get_broker_stats
        from properties.models import Inquiry
        from billing.services import can_add_listing, get_user_active_plan
        properties = get_broker_properties(request.user)
        stats = get_broker_stats(request.user)
        inquiries = Inquiry.objects.filter(
            property__broker=request.user
        ).select_related('property').order_by('-created_at')[:20]
        can_list, listing_limit = can_add_listing(request.user)
        active_plan = get_user_active_plan(request.user)
        return render(request, self.template_name, {
            'properties': properties,
            'stats': stats,
            'inquiries': inquiries,
            'can_add_listing': can_list,
            'listing_limit': listing_limit,
            'active_plan': active_plan,
        })


@method_decorator(login_required, name='dispatch')
class DashboardBuilderView(View):
    template_name = 'pages/dashboard_builder.jinja'

    def get(self, request):
        from users.models import Role
        _require_role(request.user, Role.BUILDER)
        from properties.services import get_builder_projects, get_builder_project_stats
        projects = get_builder_projects(request.user)
        project_stats = get_builder_project_stats(request.user)
        return render(request, self.template_name, {
            'projects': projects,
            'project_stats': project_stats,
        })


@method_decorator(login_required, name='dispatch')
class DashboardAdminView(View):
    template_name = 'pages/dashboard_admin.jinja'

    def get(self, request):
        from users.models import Role
        if request.user.role not in (Role.CITY_ADMIN, Role.GLOBAL_ADMIN):
            from django.core.exceptions import PermissionDenied
            raise PermissionDenied

        if request.user.role == Role.GLOBAL_ADMIN:
            return redirect('control:dashboard')

        context = {'admin_role': 'city'}

        if request.user.role == Role.CITY_ADMIN:
            profile = getattr(request.user, 'profile', None)
            city = profile.assigned_city if profile else None
            if city:
                from properties.services import (
                    get_city_stats, get_city_pending_properties,
                    get_city_all_listings, get_city_brokers,
                )
                context.update({
                    'city': city,
                    'city_stats': get_city_stats(city),
                    'pending_properties': get_city_pending_properties(city),
                    'all_listings': get_city_all_listings(city),
                    'city_brokers': get_city_brokers(city),
                })
            else:
                context['no_city'] = True

        return render(request, self.template_name, context)


def _require_city_admin_scope(request):
    """City admins may only act within their assigned city; global admins bypass.
    Returns the assigned City, or None if the caller is a global admin (no scoping needed).
    Raises PermissionDenied if the caller has no access at all."""
    from users.models import Role
    from django.core.exceptions import PermissionDenied
    if request.user.role == Role.GLOBAL_ADMIN:
        return None
    if request.user.role != Role.CITY_ADMIN:
        raise PermissionDenied
    profile = getattr(request.user, 'profile', None)
    city = profile.assigned_city if profile else None
    if not city:
        raise PermissionDenied
    return city


@method_decorator(login_required, name='dispatch')
class ApproveListingView(View):
    def post(self, request, pk):
        from django.core.exceptions import PermissionDenied
        from django.shortcuts import get_object_or_404
        from properties.models import Property
        from properties.services import approve_property
        city = _require_city_admin_scope(request)
        if city and not Property.objects.filter(pk=pk, city=city).exists():
            raise PermissionDenied
        get_object_or_404(Property, pk=pk)
        prop = approve_property(pk)
        return render(request, 'partials/_city_listing_row.jinja', {'property': prop})


@method_decorator(login_required, name='dispatch')
class RejectListingView(View):
    def post(self, request, pk):
        from django.core.exceptions import PermissionDenied
        from django.shortcuts import get_object_or_404
        from properties.models import Property
        from properties.services import reject_property
        city = _require_city_admin_scope(request)
        if city and not Property.objects.filter(pk=pk, city=city).exists():
            raise PermissionDenied
        get_object_or_404(Property, pk=pk)
        prop = reject_property(pk)
        return render(request, 'partials/_city_listing_row.jinja', {'property': prop})


@method_decorator(login_required, name='dispatch')
class VerifyBrokerView(View):
    def post(self, request, pk):
        from django.core.exceptions import PermissionDenied
        from properties.services import get_city_brokers, verify_broker
        city = _require_city_admin_scope(request)
        if city and not get_city_brokers(city).filter(pk=pk).exists():
            raise PermissionDenied
        broker = verify_broker(pk)
        return render(request, 'partials/_city_broker_row.jinja', {'broker': broker})


@method_decorator(login_required, name='dispatch')
class SuspendBrokerView(View):
    def post(self, request, pk):
        from django.core.exceptions import PermissionDenied
        from properties.services import get_city_brokers, suspend_broker
        city = _require_city_admin_scope(request)
        if city and not get_city_brokers(city).filter(pk=pk).exists():
            raise PermissionDenied
        broker = suspend_broker(pk)
        return render(request, 'partials/_city_broker_row.jinja', {'broker': broker})


@method_decorator(login_required, name='dispatch')
class ReinstateBrokerView(View):
    def post(self, request, pk):
        from django.core.exceptions import PermissionDenied
        from properties.services import get_city_brokers, reinstate_broker
        city = _require_city_admin_scope(request)
        if city and not get_city_brokers(city).filter(pk=pk).exists():
            raise PermissionDenied
        broker = reinstate_broker(pk)
        return render(request, 'partials/_city_broker_row.jinja', {'broker': broker})


class PageContentEditView(ControlAccessMixin, View):
    """Mission Control: edit the rich-HTML body of a static page (about/contact)."""
    template_name = 'control/page_content.jinja'

    def _context(self, saved_slug=None, active_form=None):
        from .models import PageContent
        from .forms import PageContentForm
        about, _ = PageContent.objects.get_or_create(slug=PageContent.ABOUT)
        contact, _ = PageContent.objects.get_or_create(slug=PageContent.CONTACT)
        context = {
            'about_form': PageContentForm(instance=about),
            'contact_form': PageContentForm(instance=contact),
            'saved_slug': saved_slug,
        }
        if active_form is not None:
            context[f'{saved_slug}_form'] = active_form
        return context

    def get(self, request, **kwargs):
        return render(request, self.template_name, self._context())

    def post(self, request, slug):
        from django.http import Http404
        from .models import PageContent
        from .forms import PageContentForm
        from .services import invalidate_page_content_cache

        if slug not in (PageContent.ABOUT, PageContent.CONTACT):
            raise Http404
        obj, _ = PageContent.objects.get_or_create(slug=slug)
        form = PageContentForm(request.POST, instance=obj)
        saved = False
        if form.is_valid():
            form.save()
            invalidate_page_content_cache(slug)
            saved = True
        return render(request, self.template_name, self._context(
            saved_slug=slug if saved else None, active_form=form,
        ))
