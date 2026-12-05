def site(request):
    """Expose the current exam's branding to every template as `site`."""
    return {"site": getattr(request, "exam", None)}
