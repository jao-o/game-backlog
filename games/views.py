from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Game, Review
from .serializers import (
    GameListSerializer,
    GameDetailSerializer,
    GameWriteSerializer,
    ReviewSerializer
)


class GameViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]

    # 📦 QUERYSET
    def get_queryset(self):
        return (
            Game.objects
            .filter(user=self.request.user)
            .select_related("user")
            .prefetch_related("reviews", "sessions")
            .order_by("-updated_at")
        )

    # 🧠 SERIALIZER SWITCH
    def get_serializer_class(self):
        if self.action == "list":
            return GameListSerializer
        if self.action == "retrieve":
            return GameDetailSerializer
        return GameWriteSerializer

    # 👤 SINGLE CREATE
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    # 🚀 BULK CREATE (FIXED)
    @action(detail=False, methods=["post"])
    def bulk_create(self, request):
        if not isinstance(request.data, list):
            return Response(
                {"error": "Expected a list of objects"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = GameWriteSerializer(data=request.data, many=True)
        serializer.is_valid(raise_exception=True)

        games = [
            Game(user=request.user, **item)
            for item in serializer.validated_data
        ]

        Game.objects.bulk_create(games)

        return Response(
            {
                "created": len(games),
                "message": "Bulk insert successful"
            },
            status=status.HTTP_201_CREATED
        )


class ReviewViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ReviewSerializer

    def get_queryset(self):
        return Review.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
