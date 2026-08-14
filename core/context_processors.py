from .views import SERVICES


def services_menu(request):
    """Makes the services dict available in every template (for the nav dropdown)."""
    return {'services_menu': SERVICES}
