# Django 6.0 compatibility patch for django-modeltranslation
# This fixes the MultilingualQuerySet._update() method signature issue

from modeltranslation.manager import MultilingualQuerySet
from django.db.models import QuerySet


def patched_update(self, values, returning_fields=None):
    """
    Patched _update method for Django 6.0 compatibility.
    
    Django's base Model._do_update() calls _update(values, returning_fields),
    but django-modeltranslation's MultilingualQuerySet._update() doesn't accept
    the returning_fields parameter that Django 6.0 passes.
    
    This patch bridges the gap by accepting returning_fields and handling it properly.
    """
    import sys
    
    # Debug logging (can be removed later)
    print(f"[PATCH] Called with returning_fields={returning_fields}", file=sys.stderr)
    
    # Perform the update using Django's base QuerySet
    count = QuerySet._update(self, values)
    
    print(f"[PATCH] Update count={count}", file=sys.stderr)
    
    # CRITICAL: Check for None, not falsiness!
    # returning_fields can be an empty list [], which is falsy but still requires list return
    if returning_fields is None:
        print(f"[PATCH] returning_fields is None, returning count={count}", file=sys.stderr)
        return count
    
    # If returning_fields is provided (even if empty), Django expects a list of rows
    print(f"[PATCH] returning_fields provided (len={len(returning_fields)}), preparing list response", file=sys.stderr)
    
    if count == 0:
        print(f"[PATCH] No rows updated, returning []", file=sys.stderr)
        return []
    
    # Fetch the updated object(s) to get the returning field values
    # Since update() was just called, we need to get fresh data
    updated_obj = self.first()
    if updated_obj:
        # Return list of rows, each row is a list of field values
        result = [[getattr(updated_obj, field.attname) for field in returning_fields]]
        print(f"[PATCH] Returning field values: {result}", file=sys.stderr)
        return result
    
    # Fallback: return empty list if we can't fetch the object
    print(f"[PATCH] Couldn't fetch object, returning []", file=sys.stderr)
    return []


# Apply the monkey patch
if not hasattr(MultilingualQuerySet._update, '_is_patched'):
    MultilingualQuerySet._update = patched_update
    MultilingualQuerySet._update._is_patched = True
