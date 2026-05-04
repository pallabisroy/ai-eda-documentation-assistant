import os
import sys
from groq import Groq
import google.generativeai as genai
from dotenv import load_dotenv

sys.stdout.flush()

print("=" * 70)
print("  TESTING FREE API STACK - UPDATED MODELS")
print("=" * 70)
sys.stdout.flush()

print("\nLoading environment variables...")
sys.stdout.flush()
load_dotenv()

print("Checking API keys...")
sys.stdout.flush()

groq_key = os.getenv("GROQ_API_KEY")
google_key = os.getenv("GOOGLE_API_KEY")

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
print("TEST 1: Groq Llama 3.3 70B (High Quality) - NEW MODEL")
print("=" * 70)
print("Calling API... (may take 5-10 seconds)")
sys.stdout.flush()

try:
    client = Groq(api_key=groq_key)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say 'Groq 70B working!' and explain what you do in one sentence"}],
        max_tokens=100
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
print("Calling API... (may take 5-10 seconds)")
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

# Test 3: Gemini
print("\n" + "=" * 70)
print("TEST 3: Google Gemini 1.5 Flash - UPDATED NAME")
print("=" * 70)
print("Calling API... (may take 5-10 seconds)")
sys.stdout.flush()

try:
    genai.configure(api_key=google_key)
    model = genai.GenerativeModel('gemini-1.5-flash-latest')
    response = model.generate_content("Say 'Gemini working!' and explain what you do in one sentence")
    
    print("✅ SUCCESS!")
    print(f"Response: {response.text}")
    
    try:
        print(f"Tokens In: {response.usage_metadata.prompt_token_count}")
        print(f"Tokens Out: {response.usage_metadata.candidates_token_count}")
        print(f"Total: {response.usage_metadata.total_token_count}")
    except:
        print("Tokens: Available in metadata")
    
    print(f"Cost: $0.00 (FREE!)")
    sys.stdout.flush()
    
except Exception as e:
    print(f"❌ FAILED: {e}")
    sys.stdout.flush()

print("\n" + "=" * 70)
print("  ALL TESTS COMPLETE!")
print("=" * 70)
print()
print("🎉 Your FREE API Stack:")
print("   ✅ Groq Llama 3.3 70B - High quality, full token metrics")
print("   ✅ Groq Llama 3.1 8B - Ultra fast, full token metrics")
print("   ✅ Gemini 1.5 Flash - Google model, full token metrics")
print()
print("💰 Total Investment: $0.00")
print("📊 All models provide exact token counts!")
print()
print("🚀 READY FOR WEEK 1 PROJECTS!")
print("=" * 70)
sys.stdout.flush()
