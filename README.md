# YouTube Clone

A Django-based YouTube clone application with video upload, streaming, and social features.

## Features

- Video upload and streaming
- User authentication and profiles
- Video likes/dislikes
- Channel pages
- Responsive design

## Setup

### Prerequisites

- Python 3.13+
- Git

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/youtube-clone.git
   cd youtube-clone
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -e .
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your ImageKit credentials:
   ```
   IMAGEKIT_PUBLIC_KEY=your_actual_public_key
   IMAGEKIT_PRIVATE_KEY=your_actual_private_key
   IMAGEKIT_URL_ENDPOINT=https://ik.imagekit.io/your_imagekit_id
   ```

5. **Run migrations:**
   ```bash
   cd youtube
   python manage.py migrate
   ```

6. **Create superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

## Configuration

### ImageKit Setup

1. Sign up at [ImageKit.io](https://imagekit.io)
2. Get your API credentials from the dashboard
3. Add them to your `.env` file

## Usage

- Visit `http://localhost:8000` to access the application
- Register a new account or login
- Upload videos and explore the platform

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.
