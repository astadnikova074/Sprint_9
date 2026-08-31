import os
from pathlib import Path


URL = os.getenv('BASE_URL', '')

IMAGE_PATH = str(Path(__file__).parent / 'assets' / 'image.png')
