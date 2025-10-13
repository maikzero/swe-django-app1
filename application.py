import os
import sys

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import Django WSGI application
from mysite.wsgi import application
