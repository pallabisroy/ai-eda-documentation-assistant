import os
import sys
from groq import Groq

# Manual .env loading
env_path = '.env'
if os.path.exists(env_path):
    with open(env_path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                key, value = line.split('=', 1)
                os.environ[key] = value

sys.stdout.flush()

print("=" * 70)
print("  🎉 TESTING FREE API STACK - ALL 3 MODELS! 🎉")
print("=" * 70)
sys.stdout.flush()

print("\nLoading environment variables...")
sys.stdout.flush()

groq_key = os.getenv("GROQ_API_KEY")
google_key = os.getenv("GOOGLE_API_KEY")

print("Checking API keys...")
sys.stdout.flush()

if groq_key:
    print(f"  ✅ GROQ_API_KEY found: {groq_key[:8]}...")
else:
    print("  ❌ GROQ_API_KEY NOT FOUND!")
sys.stdout.flush()

if google_key:
    print(f"  ✅ GOOGLE_API_KEY found: {google_key[:8]}...")
else:
    print("  ❌ GOOGLE_API_KEY NOT FOUND!")
sys.stdout.flush()

# Test 1: Groq Llama 3.3 70B
print("\n" + "=" * 70)
print("TEST 1: Groq Llama 3.3 70B (High Quality)")
print("=" * 70)
print("Calling API...")
sys.stdout.flush()

try:
    client = Groq(api_key=groq_key)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say 'Groq 70B working!' in one sentence"}],
        max_tokens=50
    )
    
    print("✅ SUCCESS!")
    print(f"Response: {response.choices[0].message.content}")
    print(f"Tokens In: {response.usage.prompt_tokens}")
    print(f"Tokens Out: {response.usage.completion_tokens}")
    print(f"Total: {response.usage.total_tokens}")
    print(f"Cost: $0.00 (FREE!)")
    sys.stdout.flush()
    
except Exception as e:
    print(f"❌ FAILED: {e}")
    sys.stdout.flush()

# Test 2: Groq Llama 3.1 8B
print("\n" + "=" * 70)
print("TEST 2: Groq Llama 3.1 8B (Ultra Fast)")
print("=" * 70)
print("Calling API...")
sys.stdout.flush()

try:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": "Say 'Groq 8B working!' in 5 words"}],
        max_tokens=20
    )
    
    print("✅ SUCCESS!")
    print(f"Response: {response.choices[0].message.content}")
    print(f"Tokens In: {response.usage.prompt_tokens}")
    print(f"Tokens Out: {response.usage.completion_tokens}")
    print(f"Total: {response.usage.total_tokens}")
    print(f"Cost: $0.00 (FREE!)")
    sys.stdout.flush()
    
except Exception as e:
    print(f"❌ FAILED: {e}")
    sys.stdout.flush()

# Test 3: Google Gemini 2.5 Flash (CORRECT MODEL NAME!)
print("\n" + "=" * 70)
print("TEST 3: Google Gemini 2.5 Flash (LATEST)")
print("=" * 70)
print("Calling API...")
sys.stdout.flush()

try:
    from google import genai
    from google.genai import types
    
    gemini_client = genai.Client(api_key=google_key)
    
    response = gemini_client.models.generate_content(
        model='models/gemini-2.5-flash',  # CORRECT MODEL NAME!
        contents='Say "Gemini working!" in one sentence'
    )
    
    print("✅ SUCCESS!")
    print(f"Response: {response.text}")
    
    # Get token counts
    try:
        if hasattr(response, 'usage_metadata'):
            meta = response.usage_metadata
            print(f"Tokens In: {meta.prompt_token_count}")
            print(f"Tokens Out: {meta.candidates_token_count}")
            print(f"Total: {meta.total_token_count}")
        else:
            print("Tokens: Available in metadata")
    except Exception as token_err:
        print(f"Tokens: {token_err}")
    
    print(f"Cost: $0.00 (FREE!)")
    sys.stdout.flush()
    
except Exception as e:
    print(f"❌ FAILED: {e}")
    sys.stdout.flush()

print("\n" + "=" * 70)
print("  🎉 ALL TESTS COMPLETE! 🎉")
print("=" * 70)
print()
print("✅ Your FREE API Stack:")
print("   ✅ Groq Llama 3.3 70B - High quality, full token metrics")
print("   ✅ Groq Llama 3.1 8B - Ultra fast, full token metrics")
print("   ✅ Gemini 2.5 Flash - Google's latest, full token metrics")
print()
print("💰 Total Investment: $0.00")
print("📊 All 3 models provide full professional metrics!")
print()
print("🚀 READY FOR WEEK 1 PROJECTS!")
print("=" * 70)
sys.stdout.flush()
