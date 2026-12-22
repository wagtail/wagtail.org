from pattern_library import register_context_modifier

from wagtailio.core.blocks import GetStartedBlock
from wagtailio.navigation.models import NavigationSettings


@register_context_modifier
def add_navigation(context, request):
    if nav := NavigationSettings.objects.first():
        context["settings"] = {"navigation": {"NavigationSettings": nav}}


@register_context_modifier(template="patterns/components/get-started/get-started.html")
def prepare_get_started(context, request):
    if value := context.get("value"):
        context["value"] = GetStartedBlock().to_python(value)
