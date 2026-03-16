# imports libraries
from django.urls import path
from . import views 

# defines app name
app_name = "videos"

# defines video app url patterns 
urlpatterns = [
 path("upload/", views.video_upload_page, name = "upload"),
 path("upload/submit/", views.video_upload, name = "upload_submit"), 
 path("", views.video_list, name = "list"),
 path("<int:video_id>/", views.video_detail, name = "detail"),
 path("channel/<str:username>/", views.channel_videos, name = "channel"),
 path("<int:video_id>/delete/", views.delete_video, name = "delete"),
 path("<int:video_id>/vote/", views.video_vote, name = "vote"),

]