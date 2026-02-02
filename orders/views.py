from rest_framework import permissions, viewsets

from orders.models import Order
from orders.serializers import OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        tenant = getattr(self.request, "tenant", None)
        return Order.objects.filter(tenant=tenant).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(tenant=self.request.tenant)
