# imports libraries
import os
from imagekitio import ImageKit


# defines method that gets imagekit client
def get_imagekit_client():
    return ImageKit()


# defines function that tranforms watermark
def _get_watermark_transformation(username: str) -> str:
        return (
        "l-text,",
        f"i-{username},",
        "lfo-bottom_left,",
        "lx-10,ly-10,",
        "fs-32,",
        "co-FFFFFF,",
        "bg-00000060,",
        "pa-4_8,",
        "l-end"
    )



# defines function that gets optimized video url from imagekit by appending transformation parameters to the url to reduce video quality to 50% and set format to auto for better performance
def get_optimized_video_url(base_url: str) -> str:
   # if base url contains query parameters, append transformation parameters with &tr=, otherwise append with ?tr=
    if "?" in base_url:
        return f"{base_url}&tr=q-50,f-auto"
    return f"{base_url}?tr=q-50,f-auto"

# defines function that gets streaming url from imagekit by appending transformation parameters to the url to get m3u8 streaming url with multiple quality options
def get_streaming_url(base_url: str) -> str:
    return f"{base_url}/ik-master.m3u8?tr=sr-240_360_480_720_1080"


# defines function that gets thumbnail url from imagekit 
def get_thumbnail_url(
        base_url: str, username: str = None
) -> str:
    # gets watermark transformation parameters based on username and appends to the base url to get thumbnail url with watermark if username is provided, otherwise returns base url as thumbnail url
    transformations =  "".join(_get_watermark_transformation(username))

    return f"{base_url}/ik-thumbnail.jpg?tr={transformations}"

def add_image_watermark(
        base_url: str, username: str = None
) -> str:
    # gets watermark transformation parameters based on username and appends to the base url to get thumbnail url with watermark if username is provided, otherwise returns base url as thumbnail url
    transformations =  "".join(_get_watermark_transformation(username))

    return f"{base_url}?tr={transformations}"



# defines method that uploads video to imagekit and returns file id and url
def upload_video(file_data: bytes, file_name: str, folder: str = "videos") -> dict:
    public_key = os.environ.get("IMAGEKIT_PUBLIC_KEY")

    client = get_imagekit_client()

    response = client.files.upload(
        file=file_data,
        file_name=file_name,
        folder=folder,
        public_key=public_key
    )

    return {
        "file_id": response.file_id,
        "url": response.url
    }

# defines method that uploads thumbnail to imagekit and returns file id and url
def upload_thumbnail(file_data: bytes, file_name: str, folder: str = "thumbnails") -> dict:
    import base64
    public_key = os.environ.get("IMAGEKIT_PUBLIC_KEY")

    if file_data.startswith("data:"):
        base64_data = file_data.split(",", 1)[1]
        image_bytes = base64.b64decode(base64_data)
    else:
        image_bytes = base64.b64decode(file_data)

    client = get_imagekit_client()

    response = client.files.upload(
        file=image_bytes,
        file_name=file_name,
        folder=folder,
        public_key=public_key
    )

    return {
        "file_id": response.file_id,
        "url": response.url
    }


# defines method that deletes video from imagekit by file id
def delete_video(file_id: str) -> bool:
    # gets imagekit client
    client = get_imagekit_client()

    client.files.delete(file_id=file_id)

    return True