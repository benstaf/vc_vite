import os

# Directories
UPLOAD_DIR = "decks"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# In-memory store for task status (Use Redis in production)
TASK_STATUS = {}
