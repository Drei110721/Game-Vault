from django.db import models
from django.contrib.auth.models import User
from games.models import Game


class WishlistItem(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="wishlist_items"
    )

    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name="wishlist_items"
    )

    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-added_at"]
        unique_together = ("user", "game")

    def __str__(self):
        return f"{self.user.username} - {self.game.title}"