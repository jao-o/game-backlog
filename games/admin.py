from django.contrib import admin
from .models import Game, Review, PlaySession


# 🎮 GAME ADMIN
@admin.register(Game)
class GameAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "user",
        "status",
        "hours_played",
        "rating",
        "date_finished",
        "created_at",
    )

    # 🔥 FILTERS (now includes user)
    list_filter = (
        "user",          # ✅ NEW: filter by user
        "status",
        "rating",
        "created_at",
    )

    # 🔍 SEARCH
    search_fields = (
        "title",
        "user__username",
        "user__email",
    )

    # 📊 SORTING (admin default ordering)
    ordering = (
        "user",          # ✅ sort by user first
        "-created_at",
    )

    # 🔒 READ ONLY FIELDS
    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
    )

    # ⚡ PERFORMANCE (important for bigger data)
    list_select_related = ("user",)


# ⭐ REVIEW ADMIN
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        "game",
        "user",
        "rating",
        "created_at",
    )

    list_filter = (
        "user",          # ✅ NEW
        "rating",
        "created_at",
    )

    search_fields = (
        "game__title",
        "user__username",
    )

    ordering = ("-created_at",)

    list_select_related = ("game", "user")


# ⏱ PLAY SESSION ADMIN
@admin.register(PlaySession)
class PlaySessionAdmin(admin.ModelAdmin):

    list_display = (
        "game",
        "minutes_played",
        "created_at",
    )

    list_filter = (
        "created_at",
        "game",          # ✅ useful for filtering sessions per game
    )

    search_fields = (
        "game__title",
    )

    ordering = ("-created_at",)

    list_select_related = ("game",)
