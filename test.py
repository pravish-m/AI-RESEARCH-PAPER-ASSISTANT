import os
from dotenv import load_dotenv
from dotenv import dotenv_values

print(dotenv_values(".env"))

# Get the location of test.py
base_path = os.path.dirname(os.path.abspath(__file__))

# Load .env from same folder
env_path = os.path.join(base_path, ".env")

print("Looking for .env at:")
print(env_path)


if os.path.exists(env_path):
    print("✅ .env file found")
else:
    print("❌ .env file not found")


load_dotenv(env_path)


api_key = os.getenv("AQ.Ab8RN6LwCCXJjnEBosnKfxLutme23D9zNPNmplinG9Uhu_F6fA")


if api_key:
    print("✅ API Key Found")
    print("Key:", api_key[:10] + "********")
else:
    print("❌ API Key Not Found")
    print("Check the variable name inside .env")