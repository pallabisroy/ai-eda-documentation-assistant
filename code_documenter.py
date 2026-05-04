import os
import sys
from groq import Groq
from google import genai

# Load environment
env_path = '.env'
if os.path.exists(env_path):
    with open(env_path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                key, value = line.split('=', 1)
                os.environ[key] = value

# Initialize clients
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
gemini_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def document_code(code, model_name):
    """Generate documentation for Verilog code using specified model."""
    
    prompt = f"""You are a technical documentation expert for verification engineers.

Given this Verilog/SystemVerilog code, generate comprehensive documentation including:

1. **Module Overview**: What this module does in 2-3 sentences
2. **Port Descriptions**: Explain each input/output port
3. **Functionality**: How the module works internally
4. **Use Cases**: When verification engineers would use this
5. **Integration Notes**: How to integrate this into a testbench

Code:
```verilog
{code}
```

Generate clear, professional documentation suitable for a design verification guide."""

    if model_name.startswith("llama"):
        # Groq models
        response = groq_client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1000,
            temperature=0.3  # Lower temp for technical docs
        )
        return {
            "text": response.choices[0].message.content,
            "tokens_in": response.usage.prompt_tokens,
            "tokens_out": response.usage.completion_tokens,
            "tokens_total": response.usage.total_tokens
        }
    
    elif model_name.startswith("gemini"):
        # Gemini model
        response = gemini_client.models.generate_content(
            model=f'models/{model_name}',
            contents=prompt
        )
        
        tokens = {"in": 0, "out": 0, "total": 0}
        if hasattr(response, 'usage_metadata'):
            meta = response.usage_metadata
            tokens = {
                "in": meta.prompt_token_count,
                "out": meta.candidates_token_count,
                "total": meta.total_token_count
            }
        
        return {
            "text": response.text,
            "tokens_in": tokens["in"],
            "tokens_out": tokens["out"],
            "tokens_total": tokens["total"]
        }

def main():
    # Read Verilog file
    if len(sys.argv) < 2:
        print("Usage: python code_documenter.py <verilog_file>")
        sys.exit(1)
    
    verilog_file = sys.argv[1]
    
    with open(verilog_file, 'r') as f:
        code = f.read()
    
    print("=" * 80)
    print(f"DOCUMENTING: {verilog_file}")
    print("=" * 80)
    
    # Test all 3 models
    models = {
        "Groq Llama 3.3 70B": "llama-3.3-70b-versatile",
        "Groq Llama 3.1 8B": "llama-3.1-8b-instant",
        "Gemini 2.5 Flash": "gemini-2.5-flash"
    }
    
    results = {}
    
    for name, model in models.items():
        print(f"\n{'='*80}")
        print(f"MODEL: {name}")
        print(f"{'='*80}")
        
        try:
            result = document_code(code, model)
            results[name] = result
            
            print(f"\n{result['text']}")
            print(f"\n{'─'*80}")
            print(f"📊 METRICS:")
            print(f"   Tokens In:  {result['tokens_in']}")
            print(f"   Tokens Out: {result['tokens_out']}")
            print(f"   Total:      {result['tokens_total']}")
            print(f"   Cost:       $0.00 (FREE)")
            
        except Exception as e:
            print(f"❌ Error: {e}")
            results[name] = None
    
    # Summary comparison
    print(f"\n\n{'='*80}")
    print("📊 MODEL COMPARISON SUMMARY")
    print(f"{'='*80}")
    
    for name, result in results.items():
        if result:
            print(f"\n{name}:")
            print(f"  Output Length: {result['tokens_out']} tokens")
            print(f"  Total Cost: $0.00")
    
    print(f"\n{'='*80}")
    print("✅ DOCUMENTATION COMPLETE!")
    print(f"{'='*80}")

if __name__ == "__main__":
    main()
