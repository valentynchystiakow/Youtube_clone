# imports libraries
from django import forms


# creates class to upload video 
class VideoUploadForm(forms.Form):

    # form fields for video upload
    title = forms.CharField(
        max_length=200,
        widget=forms.TextInput(
            attrs={
                "class": "form-input",
                "placeholder": "Enter video title"
            }
        )
    )
    description = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "form-input",
                "placeholder": "Enter video description",
                "rows": 4
            }
        )
    )
    video_file = forms.FileField(
        widget=forms.FileInput(attrs={
            "class": "form-input",
            "accept": "video/*"
        })
    )

    # defines method that validates the uploaded video file
    def clean_video_file(self):
        video = self.cleaned_data.get("video_file")
        if video:
            if video.size > 100 * 1024 * 1024:
                raise forms.ValidationError("Video must be under 100mb")

            allowed_types = ["video/mp4", "video/webm", "video/quicktime", "video/x-msvideo"]
            if video.content_type not in allowed_types:
                raise forms.ValidationError("This video type is not allowed.")

        return video