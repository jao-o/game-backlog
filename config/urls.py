from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # AUTH
    path("api/auth/", include("accounts.urls")),

    # GAMES
    path("api/", include("games.urls")),
]
