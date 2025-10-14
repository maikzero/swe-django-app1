import os
import sys
# Import Django WSGI application
from mysite.wsgi import application   # noqa: F401

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(__file__))
