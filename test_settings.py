from core.settings import settings

print("=" * 50)
print("JARVIS CONFIGURATION TEST")
print("=" * 50)

print(f"Application : {settings.app_name}")
print(f"Version     : {settings.app_version}")
print(f"Ollama Host : {settings.ollama_host}")
print(f"Chat Model  : {settings.chat_model}")
print(f"Coder Model : {settings.coder_model}")
print(f"Vision Model: {settings.vision_model}")
print(f"Log Level   : {settings.log_level}")

print("=" * 50)
print("Configuration loaded successfully.")
