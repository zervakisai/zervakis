import sys
import os

# Βάζουμε το root του project στο path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.app import add

def test_add():
	assert add(1,1) == 2
	assert add(2,1) == 3
