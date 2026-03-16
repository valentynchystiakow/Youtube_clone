# imports libraries
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .models import Video, VideoLike
from .forms import VideoUploadForm
from .imagekit_client import upload_video, upload_thumbnail,delete_video

# imports models and forms
from .models import Video
# imports forms
from .forms import VideoUploadForm
# imports imagekit client methods
from .imagekit_client import upload_video, upload_thumbnail



# defines function that renders video detail page with video details based on video id
def video_detail(request, video_id):
    video = get_object_or_404(Video.objects, id=video_id)

    video.views += 1
    video.save(update_fields=["views"])

    user_vote = None
    if request.user.is_authenticated:
        like = VideoLike.objects.filter(user=request.user, video=video).first()
        if like:
            user_vote = like.value

    return render(request, "videos/detail.html", {"video": video, "user_vote": user_vote})


# defines function that renders video list page with all videos 
def video_list(request):
    videos = Video.objects.all()
    return render(request, "videos/list.html", {"videos": videos})


# defines function that renders channel page with all videos of a specific user based on username
def channel_videos(request, username):
    videos = Video.objects.filter(user__username=username)
    return render(request, "videos/channel.html", {"videos": videos, "channel_name": username})


# creates view function that handles video upload
@login_required
@require_POST
def video_upload(request):
    form = VideoUploadForm(request.POST, request.FILES)  
    # validates form data 
    if form.is_valid():
       # gets video file from form
       video_file = form.cleaned_data['video_file']
       # gets custom thumbnail data from form if provided
       custom_thumbnail = request.POST.get('thumbnail_data', "")
       try:
            result = upload_video(
                file_data=video_file.read(),
                file_name=video_file.name
            )

            thumbnail_url = ""
            # validates custom thumbnail and custom thumbnail should be in base64 format and starts with data:image
            if custom_thumbnail and custom_thumbnail.startswith("data:image"):
                try:
                    base_name = video_file.name.rsplit(".", 1)[0]
                    thumb_result = upload_thumbnail(
                        file_data=custom_thumbnail,
                        file_name=base_name + "_thumb.jpg"
                    )
                    thumbnail_url = thumb_result["url"]
                except Exception as e:
                    print(e)
                    pass

            video = Video.objects.create(
                user=request.user,
                title=form.cleaned_data['title'],
                description=form.cleaned_data['description'],
                file_id=result["file_id"],
                video_url=result["url"],
                thumbnail_url=thumbnail_url,
            )

            return JsonResponse({
                "success": True,
                "video_id": video.id,
                "message": "Video uploaded successfully"
            })
       except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})

    errors = []
    # for each field and field errors in form errors, append error message to errors list
    for field, field_errors in form.errors.items():
        for error in field_errors:
            errors.append(f"{field}: {error}" if field != "__all__" else error)
    return JsonResponse({"success": False, "errors": ";".join(errors)})
       

# defines method that renders video upload page with video upload form
def video_upload_page(request):
    return render(request, "videos/upload.html", {"form": VideoUploadForm()})

# defines method that handles video deletion by video id
@login_required
@require_POST
def delete_video(request, video_id):
    # gets video object using id
    video = get_object_or_404(Video, id=video_id, user=request.user)

    try:
        delete_video(video.file_id)
    except Exception as e:
        print(e)
        pass

    video.delete()

    return JsonResponse({"success": True, "message": "video deleted"})


# defines method that handles video liking/disliking by video id and like type (like or dislike)
@login_required
@require_POST
def video_vote(request, video_id):
    video = get_object_or_404(Video, id=video_id)
    vote_type = request.POST.get("vote")

    if vote_type not in ["like", "dislike"]:
        return JsonResponse({"success": False, "error": "Invalid vote"}, status=400)

    value = VideoLike.LIKE if vote_type == "like" else VideoLike.DISLIKE

    existing_vote = VideoLike.objects.filter(user=request.user, video=video).first()

    if existing_vote:
        if existing_vote.value == value:
            if value == VideoLike.LIKE:
                video.likes -= 1
            else:
                video.dislikes -= 1
            existing_vote.delete()
            user_vote = None
        else:
            if value == VideoLike.LIKE:
                video.likes += 1
                video.dislikes -= 1
            else:
                video.likes -=1
                video.dislikes += 1
            existing_vote.value = value
            existing_vote.save()
            user_vote = value
    else:
        VideoLike.objects.create(user=request.user, video=video, value=value)
        if value == VideoLike.LIKE:
            video.likes += 1
        else:
            video.dislikes += 1
        user_vote = value

    video.save(update_fields=["likes", "dislikes"])

    return JsonResponse({
        "likes": video.likes,
        "dislikes": video.dislikes,
        "user_vote": user_vote
    })