
from django.db import models
from django.utils.text import slugify
import re
from urllib.parse import parse_qs, urlparse


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Game(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)

    description = models.TextField()

    developer = models.CharField(max_length=150)
    publisher = models.CharField(max_length=150, blank=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    genres = models.ManyToManyField(
        Genre,
        related_name="games"
    )

    cover_image = models.ImageField(
        upload_to="games/covers/",
        blank=True,
        null=True
    )

    release_date = models.DateField(
        blank=True,
        null=True
    )

    steam_url = models.URLField(blank=True)
    trailer_url = models.URLField(
        blank=True,
        help_text="Optional YouTube or Vimeo trailer URL. Only the video is embedded; checkout stays on GAMEVAULT.",
    )

    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_free(self):
        return self.price == 0

    @property
    def steam_app_id(self):
        match = re.search(r"/app/(\d+)(?:/|$)", self.steam_url or "")
        return match.group(1) if match else ""

    @property
    def steam_install_url(self):
        """Return Steam's client install link when this game has a Steam App ID."""
        if not self.steam_app_id:
            return ""
        return f"steam://install/{self.steam_app_id}"

    @property
    def steam_header_url(self):
        """Return the Steam header artwork URL when this game has a Steam link."""
        if not self.steam_app_id:
            return ""
        return f"https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/{self.steam_app_id}/header.jpg"

    @property
    def trailer_embed_url(self):
        """Return a safe embed URL for supported video hosts only."""
        parsed = urlparse(self.trailer_url or "")
        host = parsed.netloc.lower().split(":")[0]
        video_id = ""
        provider = ""
        if host in {"youtube.com", "www.youtube.com", "m.youtube.com", "youtube-nocookie.com", "www.youtube-nocookie.com"}:
            video_id = parse_qs(parsed.query).get("v", [""])[0]
            if parsed.path.startswith("/embed/"):
                video_id = parsed.path.split("/embed/", 1)[1].split("/", 1)[0]
            provider = "youtube"
        elif host in {"youtu.be", "www.youtu.be"}:
            video_id = parsed.path.strip("/").split("/", 1)[0]
            provider = "youtube"
        elif host in {"vimeo.com", "www.vimeo.com", "player.vimeo.com"}:
            video_id = parsed.path.rstrip("/").split("/")[-1]
            provider = "vimeo"
        if not video_id or not re.fullmatch(r"[A-Za-z0-9_-]+", video_id):
            return ""
        if provider == "youtube":
            return f"https://www.youtube-nocookie.com/embed/{video_id}"
        if video_id.isdigit():
            return f"https://player.vimeo.com/video/{video_id}"
        return ""

    @property
    def trailer_banner_embed_url(self):
        """Return a muted, looping embed URL suitable for a cinematic banner."""
        embed_url = self.trailer_embed_url
        if not embed_url:
            return ""
        parsed = urlparse(embed_url)
        video_id = parsed.path.rstrip("/").split("/")[-1]
        if "youtube-nocookie.com" in parsed.netloc:
            return f"{embed_url}?autoplay=1&mute=1&controls=0&loop=1&playlist={video_id}&playsinline=1&rel=0"
        return f"{embed_url}?background=1&autoplay=1&muted=1&loop=1&title=0&byline=0&portrait=0"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-created_at"]


class GameScreenshot(models.Model):
    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name="screenshots",
    )
    image = models.ImageField(upload_to="games/screenshots/")
    caption = models.CharField(max_length=160, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "game screenshot"
        verbose_name_plural = "game screenshots"

    def __str__(self):
        return self.caption or f"{self.game.title} screenshot"


class GameDescriptionSection(models.Model):
    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name="description_sections",
    )
    heading = models.CharField(max_length=120)
    body = models.TextField()
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "game description section"
        verbose_name_plural = "game description sections"

    def __str__(self):
        return f"{self.game.title}: {self.heading}"
