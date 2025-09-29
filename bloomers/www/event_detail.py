# Thin shim to map page controller name to existing implementation
from .event_details import get_context as _get_context


def get_context(context):
    return _get_context(context)
