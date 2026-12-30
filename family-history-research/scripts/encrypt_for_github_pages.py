#!/usr/bin/env python3
"""Encrypt a single-file offline HTML archive with AES-256-GCM + PBKDF2-SHA256 for private GitHub Pages hosting."""
import argparse
import base64
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

ITERATIONS = 250_000


def encrypt_html(
    input_path: str,
    output_path: str,
    password: str,
    title_he: str,
    title_en: str,
    favicon_path: str | None = None,
) -> None:
    plaintext = open(input_path, "rb").read()
    salt = os.urandom(16)
    iv = os.urandom(12)

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS,
    )
    key = kdf.derive(password.encode("utf-8"))
    ciphertext = AESGCM(key).encrypt(iv, plaintext, None)

    salt_b64 = base64.b64encode(salt).decode("ascii")
    iv_b64 = base64.b64encode(iv).decode("ascii")
    ct_b64 = base64.b64encode(ciphertext).decode("ascii")

    favicon_tags = ""
    if favicon_path and os.path.exists(favicon_path):
        fav_b64 = base64.b64encode(open(favicon_path, "rb").read()).decode("ascii")
        favicon_tags = (
            f'  <link rel="icon" type="image/png" sizes="64x64" href="data:image/png;base64,{fav_b64}">\n'
            '  <link rel="icon" type="image/x-icon" href="favicon.ico">\n'
            '  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">'
        )

    gate_html = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="robots" content="noindex, nofollow">
{favicon_tags}
  <title>{title_he} — כניסה למשפחה</title>
  <style>
    :root {{
      color-scheme: light dark;
      --bg-l:#F7F8FA; --surf-l:#FFFFFF; --ink-l:#162030; --mut-l:#4A5A70; --bdr-l:#D5DCE6; --acc-l:#1D4ED8; --err-l:#B91C1C;
      --bg-d:#0F1622; --surf-d:#172131; --ink-d:#EBF1F8; --mut-d:#A5B4C8; --bdr-d:#2C3A52; --acc-d:#60A5FA; --err-d:#FCA5A5;
      --bg:var(--bg-l); --surf:var(--surf-l); --ink:var(--ink-l); --mut:var(--mut-l); --bdr:var(--bdr-l); --acc:var(--acc-l); --err:var(--err-l);
    }}
    @supports (color: light-dark(white, black)) {{
      :root {{
        --bg:light-dark(var(--bg-l),var(--bg-d)); --surf:light-dark(var(--surf-l),var(--surf-d));
        --ink:light-dark(var(--ink-l),var(--ink-d)); --mut:light-dark(var(--mut-l),var(--mut-d));
        --bdr:light-dark(var(--bdr-l),var(--bdr-d)); --acc:light-dark(var(--acc-l),var(--acc-d));
        --err:light-dark(var(--err-l),var(--err-d));
      }}
    }}
    @supports not (color: light-dark(white, black)) {{
      @media (prefers-color-scheme: dark) {{
        :root {{
          --bg:var(--bg-d); --surf:var(--surf-d); --ink:var(--ink-d); --mut:var(--mut-d);
          --bdr:var(--bdr-d); --acc:var(--acc-d); --err:var(--err-d);
        }}
      }}
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0; min-height:100vh; display:grid; place-items:center; padding:1rem;
      background:var(--bg); color:var(--ink);
      font-family:"Heebo",-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;
    }}
    .box {{
      width:100%; max-width:420px; background:var(--surf); border:1px solid var(--bdr);
      border-radius:12px; padding:1.75rem; border-top:5px solid var(--acc);
    }}
    h1 {{ font-family:"Frank Ruhl Libre",Georgia,serif; font-size:1.5rem; margin:0 0 0.35rem; }}
    p {{ margin:0 0 1rem; color:var(--mut); font-size:0.93rem; line-height:1.5; }}
    label {{ display:block; font-size:0.9rem; font-weight:600; margin-bottom:0.35rem; }}
    input[type="password"] {{
      width:100%; padding:0.65rem 0.75rem; font:inherit; font-size:1rem;
      border:1px solid var(--bdr); border-radius:7px; background:var(--bg); color:var(--ink);
    }}
    .row {{ display:flex; align-items:center; gap:0.45rem; margin:0.75rem 0 1rem; font-size:0.86rem; color:var(--mut); }}
    button[type="submit"] {{
      width:100%; padding:0.7rem; border:0; border-radius:7px; background:var(--acc); color:#fff;
      font:inherit; font-size:1rem; font-weight:700; cursor:pointer;
    }}
    .top {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:0.5rem; }}
    .link-btn {{
      background:none; border:1px solid var(--bdr); color:var(--ink); border-radius:6px;
      padding:0.2rem 0.55rem; font:inherit; font-size:0.8rem; cursor:pointer;
    }}
    #err {{ color:var(--err); font-size:0.88rem; margin:0.75rem 0 0; min-height:1.2em; font-weight:600; }}
    .note {{ margin-top:1rem; font-size:0.78rem; color:var(--mut); text-align:center; }}
  </style>
</head>
<body>
  <main class="box">
    <div class="top">
      <span style="font-size:0.8rem;color:var(--mut);" id="tag">ארכיון משפחתי מוגן</span>
      <button type="button" class="link-btn" id="langBtn">English</button>
    </div>
    <h1 id="hdr">{title_he}</h1>
    <p id="desc">האתר מוצפן (AES-256-GCM). הזינו את הסיסמה המשפחתית כדי לפתוח את כל התמונות, העץ והמסמכים.</p>
    <form id="unlockForm">
      <label for="pw" id="pwLabel">סיסמה משפחתית</label>
      <input id="pw" type="password" autocomplete="current-password" required autofocus>
      <label class="row"><input type="checkbox" id="remember" checked> <span id="remLabel">זכור אותי במכשיר הזה</span></label>
      <button type="submit" id="submitBtn">כניסה לארכיון</button>
    </form>
    <p id="err" role="alert"></p>
    <p class="note" id="note">ללא הרשמה וללא חשבון. הפענוח מתבצע מקומית בדפדפן שלכם.</p>
  </main>

  <script>
  (function () {{
    var PAYLOAD = {{
      iter: {ITERATIONS},
      salt: "{salt_b64}",
      iv: "{iv_b64}",
      ct: "{ct_b64}"
    }};
    var STORE_KEY = "family_archive_pw_v1";
    var LANG_KEY = "family_archive_lang_v1";
    var lang = "he";
    try {{
      var qs = new URLSearchParams(window.location.search);
      var qLang = (qs.get("lang") || "").toLowerCase();
      if (qLang === "en" || qLang === "he") lang = qLang;
      else if (/lang=en/i.test(window.location.hash || "")) lang = "en";
      else if (/lang=he/i.test(window.location.hash || "")) lang = "he";
    }} catch (_) {{}}

    function b64ToBytes(b64) {{
      var bin = atob(b64);
      var out = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
      return out;
    }}

    function applyLang() {{
      document.documentElement.lang = lang;
      document.documentElement.dir = lang === "he" ? "rtl" : "ltr";
      document.title = lang === "he" ? "{title_he} — כניסה למשפחה" : "{title_en} — Family Access";
      document.getElementById("langBtn").textContent = lang === "he" ? "English" : "עברית";
      document.getElementById("tag").textContent = lang === "he" ? "ארכיון משפחתי מוגן" : "Protected family archive";
      document.getElementById("hdr").textContent = lang === "he" ? "{title_he}" : "{title_en}";
      document.getElementById("desc").textContent = lang === "he"
        ? "האתר מוצפן (AES-256-GCM). הזינו את הסיסמה המשפחתית כדי לפתוח את כל התמונות, העץ והמסמכים."
        : "This archive is encrypted (AES-256-GCM). Enter the family password to view all photos, tree, and documents.";
      document.getElementById("pwLabel").textContent = lang === "he" ? "סיסמה משפחתית" : "Family password";
      document.getElementById("remLabel").textContent = lang === "he" ? "זכור אותי במכשיר הזה" : "Remember on this device";
      document.getElementById("submitBtn").textContent = lang === "he" ? "כניסה לארכיון" : "Open archive";
      document.getElementById("note").textContent = lang === "he"
        ? "ללא הרשמה וללא חשבון. הפענוח מתבצע מקומית בדפדפן שלכם."
        : "No sign-up or account required. Decryption runs locally in your browser.";
      try {{ sessionStorage.setItem(LANG_KEY, lang); }} catch (_) {{}}
    }}

    applyLang();

    async function decryptAndOpen(pw, save) {{
      var errEl = document.getElementById("err");
      errEl.textContent = "";
      try {{
        var enc = new TextEncoder();
        var baseKey = await crypto.subtle.importKey("raw", enc.encode(pw), "PBKDF2", false, ["deriveKey"]);
        var key = await crypto.subtle.deriveKey(
          {{ name: "PBKDF2", salt: b64ToBytes(PAYLOAD.salt), iterations: PAYLOAD.iter, hash: "SHA-256" }},
          baseKey,
          {{ name: "AES-GCM", length: 256 }},
          false,
          ["decrypt"]
        );
        var buf = await crypto.subtle.decrypt(
          {{ name: "AES-GCM", iv: b64ToBytes(PAYLOAD.iv) }},
          key,
          b64ToBytes(PAYLOAD.ct)
        );
        if (save) {{ try {{ localStorage.setItem(STORE_KEY, pw); }} catch (_) {{}} }}
        try {{ sessionStorage.setItem(LANG_KEY, lang); }} catch (_) {{}}
        var html = new TextDecoder("utf-8").decode(buf);
        document.open();
        document.write(html);
        document.close();
      }} catch (e) {{
        try {{ localStorage.removeItem(STORE_KEY); }} catch (_) {{}}
        errEl.textContent = lang === "he" ? "סיסמה שגויה — נסו שוב." : "Incorrect password — please try again.";
      }}
    }}

    document.getElementById("langBtn").addEventListener("click", function () {{
      lang = lang === "he" ? "en" : "he";
      applyLang();
    }});
    document.getElementById("unlockForm").addEventListener("submit", function (e) {{
      e.preventDefault();
      var pw = document.getElementById("pw").value;
      var rem = document.getElementById("remember").checked;
      decryptAndOpen(pw, rem);
    }});

    try {{
      var saved = localStorage.getItem(STORE_KEY);
      if (saved) decryptAndOpen(saved, false);
    }} catch (_) {{}}
  }})();
  </script>
</body>
</html>'''

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(gate_html)
    print(f"ENCRYPTED_OK: {output_path} ({os.path.getsize(output_path) / 1024:.1f} KB)")


def main() -> None:
    ap = argparse.ArgumentParser(description="Encrypt a single-file HTML archive for GitHub Pages.")
    ap.add_argument("--input", default="site/archive_offline.html")
    ap.add_argument("--output", default="site/publish/index.html")
    ap.add_argument("--password", required=True, help="Family password (never commit this in plaintext)")
    ap.add_argument("--title-he", default="ארכיון משפחתי")
    ap.add_argument("--title-en", default="Family Archive")
    ap.add_argument("--favicon", default=None,
                    help="Optional 64x64 PNG favicon embedded in gate HTML")
    args = ap.parse_args()
    encrypt_html(args.input, args.output, args.password, args.title_he, args.title_en, args.favicon)


if __name__ == "__main__":
    main()
