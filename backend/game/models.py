from django.db import models
from django.contrib.auth.models import User


# -------------------- PLAYER PROFILE --------------------

class PlayerProfile(models.Model):
    RANK_CHOICES = [
        ("Novice", "Novice"),
        ("Apprentice", "Apprentice"),
        ("Adept", "Adept"),
        ("Master", "Master"),
    ]

    LANGUAGE_CHOICES = [
        ("python", "Python"),
        ("java", "Java"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    xp = models.IntegerField(default=0)
    rank = models.CharField(max_length=20, choices=RANK_CHOICES, default="Novice")
    selected_language = models.CharField(
        max_length=10,
        choices=LANGUAGE_CHOICES,
        default="python"
    )

    def __str__(self):
        return f"{self.user.username} ({self.rank})"


# -------------------- GAME LEVELS --------------------

class Level(models.Model):
    number = models.PositiveIntegerField()
    title = models.CharField(max_length=100)

    story = models.TextField()
    syntax = models.TextField()
    example = models.TextField()

    hint = models.TextField()
    quiz = models.TextField()
    correct_answer = models.TextField()

    difficulty = models.CharField(
        max_length=10,
        choices=[
            ("beginner", "Beginner"),
            ("moderate", "Moderate"),
            ("advanced", "Advanced"),
        ],
        default="beginner",
    )

    language = models.CharField(
        max_length=10,
        choices=PlayerProfile.LANGUAGE_CHOICES,
        default="python"
    )

    xp_reward = models.PositiveIntegerField(default=10)

    class Meta:
        unique_together = ("number", "language")

    def __str__(self):
        return f"Level {self.number} - {self.title} [{self.language}]"


# -------------------- COMPLETED LEVEL TRACKING --------------------

class CompletedLevel(models.Model):
    player = models.ForeignKey(
        PlayerProfile,
        on_delete=models.CASCADE,
        related_name="completed_levels"
    )
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("player", "level")

    def __str__(self):
        return f"{self.player.user.username} - Level {self.level.number} ({self.level.language})"
