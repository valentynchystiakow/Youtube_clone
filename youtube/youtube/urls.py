# imports libraries
from django.contrib import admin
from django.urls import path, include


# defines the url patterns for the youtube app
urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include("accounts.urls")),
    path('', include("videos.urls")),
]
