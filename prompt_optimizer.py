import os, sys
from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()
MODEL = "claude-sonnet-4-20250514"

def claude(prompt, system="", max_tokens=2000):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("Set ANTHROPIC_API_KEY (copy .env.example to .env).")
    c = Anthropic(api_key=key)
    kw = dict(model=MODEL, max_tokens=max_tokens,
              messages=[{"role": "user", "content": prompt}])
    if system:
        kw["system"] = system
    r = c.messages.create(**kw)
    return "".join(b.text for b in r.content if b.type == "text")



def optimize(weak: str) -> str:
    sys_p = ("You are a prompt engineer. Return: ## Improved Prompt (in a code "
             "block), ## What Changed, ## Why It Works.")
    return claude(f"Improve this prompt:\n\n{weak}", system=sys_p)

if __name__ == "__main__":
    w = " ".join(sys.argv[1:]) or "write something about dogs"
    print(optimize(w))
