from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.utils.deconstruct import deconstructible


# Kept outside MEDIA_ROOT so Django's development media route cannot expose builds.
@deconstructible
class PrivateGameStorage(FileSystemStorage):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("location", settings.PRIVATE_GAME_ROOT)
        kwargs.setdefault("base_url", None)
        super().__init__(*args, **kwargs)


private_game_storage = PrivateGameStorage()
