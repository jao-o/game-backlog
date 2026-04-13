from rest_framework import serializers
from .models import Game, Review, PlaySession


# 🎮 GAME SERIALIZERS
class GameListSerializer(serializers.ModelSerializer):
    avg_rating = serializers.SerializerMethodField()

    def get_avg_rating(self, obj):
        reviews = obj.reviews.all()
        if not reviews:
            return None
        return sum(r.rating for r in reviews) / reviews.count()

    class Meta:
        model = Game
        fields = [
            "id",
            "title",
            "status",
            "hours_played",
            "date_finished",
            "rating",
            "avg_rating",
        ]


class GameDetailSerializer(serializers.ModelSerializer):
    reviews_count = serializers.IntegerField(
        source="reviews.count", read_only=True)
    sessions_count = serializers.IntegerField(
        source="sessions.count", read_only=True)

    class Meta:
        model = Game
        fields = "__all__"
        read_only_fields = ["id", "user", "created_at", "updated_at"]


class GameWriteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Game
        fields = [
            "title",
            "status",
            "hours_played",
            "date_finished",
            "rating",
        ]

    def validate(self, data):
        status = data.get("status")
        rating = data.get("rating")
        date_finished = data.get("date_finished")

        if rating is not None and status != Game.Status.FINISHED:
            raise serializers.ValidationError(
                "Only FINISHED games can be rated.")

        if status == Game.Status.FINISHED and not date_finished:
            raise serializers.ValidationError("date_finished required.")

        return data


# ⭐ REVIEW SERIALIZER
class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"
        read_only_fields = ["id", "user", "created_at"]
