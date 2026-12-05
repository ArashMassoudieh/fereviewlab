from .catalog import exam_for_host


class ExamSiteMiddleware:
    """Set request.exam (FE) from the domain the visitor used."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.exam = exam_for_host(request.get_host())
        return self.get_response(request)
