# Course Finder Agent - Gradio UI

This Hugging Face Space hosts the Gradio frontend for the Course Finder Agent.

## Configuration

Set the following environment variables in the Space settings:

- `COURSE_FINDER_API_URL` - The Vercel deployment URL for the FastAPI backend (e.g., `https://your-app.vercel.app`)

## Local Development

```bash
pip install -r requirements.txt
export COURSE_FINDER_API_URL=http://127.0.0.1:8000
python app.py
```

## Architecture

- **Gradio UI** (this Space) - Runs on Hugging Face Spaces with WebSocket support
- **FastAPI Backend** - Deployed on Vercel as serverless functions
- The UI communicates with the backend via HTTP API calls

## Files

- `app.py` - Space entrypoint
- `requirements.txt` - Python dependencies