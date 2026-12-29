# ابني RAG بإيدك

الكود الكامل لفيديو «ابني RAG بإيدك» من قناة سطر كود. ملفات `files/` بيانات تجريبية لمحل أجهزة، بدّلها بملفاتك.

## 1. التجهيز (Python 3.11 أو أحدث)

Mac أو Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 2. خزّن الملفات وجرّب البحث

```bash
python ingest.py
python search.py "اشتريت خلاط من أسبوع ومش عاجبني، ينفع أرجّعه؟"
python test.py
```

أول تشغيل بينزّل موديل الأرقام (حوالي نص جيجا). أرقامك ممكن تختلف شوية عن الفيديو، والمهم الترتيب.

شغّل `python ingest.py` تاني كل ما تعدّل ملف.

## 3. جرّب من غير مفتاح

```bash
python ask.py "سؤالك" --prompt
```

بيطبع الرسالة كاملة. انسخها وحطّها في Claude.

## 4. وصّله بـ Claude

```bash
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
```

أو بالمفتاح من platform.claude.com:

- Mac أو Linux: `export ANTHROPIC_API_KEY="sk-ant-..."`
- Windows PowerShell: `$env:ANTHROPIC_API_KEY="sk-ant-..."`

حساب الـ API منفصل عن اشتراك Claude وبيتشحن لوحده. ماتكتبش المفتاح جوه الكود.

```bash
python ask.py "سؤالك"
streamlit run app.py
```

الموديل سطر واحد في `ask.py`: ‏`claude-opus-5-6`، والأرخص `claude-haiku-5-5`.

## 5. ملف Word

```bash
python word.py الفروع.docx
python ingest.py
```

استخدم عناوين Word الحقيقية (Heading) علشان كل موضوع يبقى حتة لوحده.
