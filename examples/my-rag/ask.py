import sys
import anthropic
from search import search

MODEL = "claude-opus-5-6"  # الأرخص: claude-haiku-5-5

RULES = """انت بترد على عملاء محل أجهزة كهربائية، بالمصري وباختصار.
جاوب من المعلومات اللي جوه <info> بس.
لو الإجابة مش موجودة، قول: مش عندي المعلومة دي، هحوّلك لزميلي.
اكتب اسم الملف اللي جبت منه الإجابة في الآخر."""

def build_prompt(question, hits):
    info = "\n".join(f"[{h['source']}] {h['text']}" for h in hits)
    return f"<info>\n{info}\n</info>\n\nسؤال العميل: {question}"

def answer(question):
    hits = search(question)
    prompt = build_prompt(question, hits)
    client = anthropic.Anthropic()
    reply = client.messages.create(
        model=MODEL,
        max_tokens=4000,
        system=RULES,
        messages=[{"role": "user", "content": prompt}],
    )
    if reply.stop_reason == "refusal":
        return "مش هقدر أرد على السؤال ده، هحوّلك لزميلي.", hits
    text = "".join(b.text for b in reply.content if b.type == "text")
    return text, hits

def rewrite(question, history):
    if not history:
        return question
    talk = "\n".join(history[-6:])
    last = f"{talk}\n\nآخر سؤال: {question}"
    reply = anthropic.Anthropic().messages.create(
        model=MODEL,
        max_tokens=2000,
        system="اكتب آخر سؤال للعميل كامل، مفهوم لوحده. السؤال بس.",
        messages=[{"role": "user", "content": last}],
    )
    text = "".join(b.text for b in reply.content if b.type == "text")
    return text.strip() or question

if __name__ == "__main__":
    question = sys.argv[1]
    if "--prompt" in sys.argv:
        print(RULES, build_prompt(question, search(question)), sep="\n\n")
    else:
        print(answer(question)[0])
