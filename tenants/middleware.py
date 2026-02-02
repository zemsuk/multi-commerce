from typing import Optional

from django.http import JsonResponse

from tenants.models import Tenant


class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.tenant = self._get_tenant(request)
        if request.path.startswith("/api/") and request.tenant is None:
            return JsonResponse(
                {"detail": "Tenant header missing or invalid."}, status=400
            )
        response = self.get_response(request)
        return response

    def _get_tenant(self, request) -> Optional[Tenant]:
        tenant_slug = request.headers.get("X-Tenant-Slug")
        tenant_id = request.headers.get("X-Tenant-Id")
        if tenant_slug:
            return Tenant.objects.filter(slug=tenant_slug, is_active=True).first()
        if tenant_id:
            return Tenant.objects.filter(id=tenant_id, is_active=True).first()
        return None
