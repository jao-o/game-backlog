import uuid
from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError


class Game(models.Model):

    # 🎮 STATUS
    class Status(models.TextChoices):
        UNPLAYED = "UNPLAYED", "Unplayed"
        PLAYING = "PLAYING", "Playing"
        DROPPED = "DROPPED", "Dropped"
        FINISHED = "FINISHED", "Finished"

    # 🔑 PRIMARY KEY
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # 👤 USER RELATIONSHIP
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="games"
    )

    # 🎮 CORE FIELDS
    title = models.CharField(max_length=255)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.UNPLAYED
    )

    hours_played = models.PositiveIntegerField(default=0)
    date_finished = models.DateField(blank=True, null=True)
    rating = models.PositiveIntegerField(blank=True, null=True)

    # 📅 TIMESTAMPS (IMPORTANT FIX)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # 🔥 OPTIONAL FEATURES (analytics-ready)
    platform = models.CharField(max_length=50, blank=True)  # PC, PS5, etc.

    # 🎯 STATUS TRANSITION RULES
    ALLOWED_TRANSITIONS = {
        "UNPLAYED": ["PLAYING"],
        "PLAYING": ["DROPPED", "FINISHED"],
        "DROPPED": ["PLAYING"],
        "FINISHED": [],
    }

    # 🧠 VALIDATION LOGIC
    def clean(self):

        # RULE 1: rating only for finished games
        if self.rating is not None and self.status != self.Status.FINISHED:
            raise ValidationError("Only FINISHED games can be rated.")

        # RULE 2: rating range safety (extra protection)
        if self.rating is not None and not (1 <= self.rating <= 5):
            raise ValidationError("Rating must be between 1 and 5.")

        # RULE 3: finished requires date
        if self.status == self.Status.FINISHED and not self.date_finished:
            raise ValidationError("date_finished is required when FINISHED.")

        # RULE 4: prevent invalid status transitions
        if self.pk:
            old = Game.objects.get(pk=self.pk)

            if old.status != self.status:
                allowed = self.ALLOWED_TRANSITIONS.get(old.status, [])

                if self.status not in allowed:
                    raise ValidationError(
                        f"Invalid status transition: {old.status} → {self.status}"
                    )

        # RULE 5: hours cannot be negative (extra safety)
        if self.hours_played < 0:
            raise ValidationError("Hours played must be >= 0")

    def __str__(self):
        return f"{self.title} ({self.status})"


# ⭐ REVIEW SYSTEM (FEATURE UPGRADE)
class Review(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    rating = models.PositiveIntegerField()
    comment = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if not (1 <= self.rating <= 5):
            raise ValidationError("Rating must be between 1 and 5")


# ⏱ PLAY SESSION TRACKING (ANALYTICS UPGRADE)
class PlaySession(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name="sessions"
    )

    minutes_played = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.minutes_played <= 0:
            raise ValidationError("Session must have positive minutes")
