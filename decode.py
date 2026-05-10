import base64
import urllib.parse
import html
import re

data = """JiN4NTM7JiN4NDU7JiN4NDg7JiN4NDU7JiN4N2I7JiN4MzA7JiN4Nzg7JiN4NTQ7JiN4NTI7JiN4NTk7JiN4NDg7JiN4NDE7JiN4NTI7JiN4NDQ7JiN4NDU7JiN4NTI7JiN4MzE7JiN4MzM7JiN4MzM7JiN4Mzc7JiN4N2Q7"""
def is_base64(s):
    try:
        return base64.b64encode(base64.b64decode(s)).decode().strip("=") == s.strip("=")
    except:
        return False

def decode_all(text):
    step = 0

    while True:
        print(f"\n[STEP {step}] {text[:80]}...")

        old = text

        # 1. URL decode
        try:
            text = urllib.parse.unquote(text)
        except:
            pass

        # 2. HTML entity decode
        try:
            text = html.unescape(text)
        except:
            pass

        # 3. Try Base64 decode if possible
        try:
            decoded = base64.b64decode(text).decode()
            text = decoded
        except:
            pass

        step += 1

        # Stop if no change
        if text == old:
            break

        # Stop if flag found
        flag = re.search(r"[A-Z0-9]{2,}\{.*?\}", text)
        if flag:
            print("\n🎯 FLAG FOUND:")
            print(flag.group())
            return

    print("\n[FINAL OUTPUT]")
    print(text)

decode_all(data)