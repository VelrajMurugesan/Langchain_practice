from langchain_community.document_loaders import ArxivLoader
import sys
import io
import os
import certifi

# Configure SSL certificates for Windows
os.environ['SSL_CERT_FILE'] = certifi.where()

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(
        sys.stdout.buffer, encoding='utf-8', errors='replace')

loader = ArxivLoader(query="2512.18087")

documents = loader.load()
print(documents)
print("arXiv loaded successfully")
