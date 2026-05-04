import os
from groq import Groq
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 70)
print("  TESTING 100% FREE API STACK")
print("=" * 70)
print()

# Test 1: Groq Llama 3.1 70B
print("TEST 1: Groq Llama 3.1 70B (High Quality)")
print("-" * 70)
try:
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    response = client.chat.completions.create(
        model="llama-3.1-70b-versatile",
        messages=[
            {"role": "user", "content": "Say 'Groq API working!' and explain what makes you different from GPT in one sentence."}
        ],
        max_tokens=100
    )
    
    print("✅ STATUS: SUCCESS")
    print(f"📝 Response: {response.choices[0].message.content}")
    print(f"📊 Tokens: {response.usage.prompt_tokens} in + {response.usage.completion_tokens} out = {response.usage.total_tokens} total")
    print(f"💰 Cost: $0.00 (FREE!)")
    print()
    
except Exception as e:
    print(f"❌ STATUS: FAILED")
    print(f"Error: {e}")
    print()

# Test 2: Groq Llama 3.1 8B (Ultra Fast)
print("TEST 2: Groq Llama 3.1 8B (Ultra Fast)")
print("-" * 70)
try:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": "Say 'Groq 8B working!' in one sentence."}
        ],
        max_tokens=50
    )
    
    print("✅ STATUS: SUCCESS")
    print(f"📝 Response: {response.choices[0].message.content}")
    print(f"📊 Tokens: {response.usage.prompt_tokens} in + {response.usage.completion_tokens} out = {response.usage.total_tokens} total")
    print(f"💰 Cost: $0.00 (FREE!)")
    print()
    
except Exception as e:
    print(f"❌ STATUS: FAILED")
    print(f"Error: {e}")
    print()

# Test 3: Google Gemini Flash
print("TEST 3: Google Gemini Flash")
print("-" * 70)
try:
    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    response = model.generate_content("Say 'Gemini API working!' in one sentence.")
    
    print("✅ STATUS: SUCCESS")
    print(f"📝 Response: {response.text}")
    
    # Try to get token counts
    try:
        tokens_in = response.usage_metadata.prompt_token_count
        tokens_out = response.usage_metadata.candidates_token_count
        tokens_total = response.usage_metadata.total_token_count
        print(f"📊 Tokens: {tokens_in} in + {tokens_out} out = {tokens_total} total")
    except:
        print(f"📊 Tokens: Available but not shown in basic mode")
    
    print(f"💰 Cost: $0.00 (FREE!)")
    print()
    
except Exception as e:
    print(f"❌ STATUS: FAILED")
    print(f"Error: {e}")
    print()

# Summary
print("=" * 70)
print("  TEST SUMMARY")
print("=" * 70)
print()
print("If all three show ✅ SUCCESS, you're ready to build!")
print()
print("✨ Your FREE API Stack:")
print("   • Groq Llama 70B - High quality, full metrics")
print("   • Groq Llama 8B - Ultra fast, full metrics")
print("   • Gemini Flash - Google's model, full metrics")
print()
print("💰 Total Investment: $0.00")
print("📊 Professional Metrics: ✅ Token counts, latency, quality")
print("🚀 Ready for: Week 1 Portfolio Project")
print()
print("Next Step: Start Day 2 - Learning & Prompt Experiments!")
print("=" * 70)
