from rest_framework import permissions, viewsets

from catalog.models import Product
from catalog.serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        tenant = getattr(self.request, "tenant", None)
        return Product.objects.filter(tenant=tenant).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(tenant=self.request.tenant)
