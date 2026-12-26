"""Status email to Judy (cc Sig): the format John calls "the status email" (set Dec 26, 2026).

Edit EDITION/ROWS/DONE/QUESTIONS, then:
  .venv/bin/python -I tools/status_email.py /tmp/preview.html          # print plain text, write HTML preview
  .venv/bin/python -I tools/status_email.py /tmp/preview.html --send   # send (only after John says send)

Layout: greeting, one status line + dev2 link, a green "Ready (n)" table and an amber
"Waiting for text and photos (n)" table (columns #, Article, Author, Received; # = nav order),
"Done since my last note" bullets, numbered questions (about five at most), "Cheers, John".
Sent as HTML + plain text straight through the Gmail API so the link is not rewritten (new thread).
"""
import sys, base64, html
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

TO, CC = "judycbross@aol.com", "sigalina@aol.com"
SUBJECT = "December 27 Edition: Status Update"  # change per edition
LINK = "https://article-dev2.vercel.app"

ROWS = [
    ("0", "Forty-Seven Sundays: Classic Chicago's 2026 (banner)", "John Bartlett", "Received (John)", "Ready"),
    ("1", "New Year's Eve in Tangier", "Francesco Bianchini", "Received (Francesco)", "Ready"),
    ("2", "Margaret Honda", "Sigalit Zetouni", "Not yet (Sig sends after landing this afternoon)", "Placeholder"),
    ("3", "Florida travel", "Susan Aurinko", "Not yet (Emma)", "Placeholder"),
    ("4", "This Date in History", "Scott Holleran", "Received (Judy/Scott)", "Ready"),
    ("5", "The Nourishment Projects NFP", "Judy Carmack Bross", "Not yet (Emma)", "Placeholder"),
    ("6", "Beyond the Postcard", "Ethan Cotton", "Received (Ethan)", "Ready"),
    ("7", "Home Alone", "Jackson LeJeune", "Received (Judy/Jack)", "Ready"),
    ("8", "Two poems", "Jean Colonomos", "Received (Judy)", "Ready"),
    ("9", "Best Books of 2026", "Judy Carmack Bross", "Not yet (Annie)", "Placeholder"),
]
DONE = [
    "Scott's Yerkes line now gives his death (December 29, 1905, London), from Scott's own text.",
    "The typo corrections are made across Scott, Jack, Ethan and Francesco.",
    "I've asked Ethan for captions and larger copies of four photos.",
]
QUESTIONS = [
    "If Susan, the Nourishment Projects or Best Books haven't arrived by this evening, should we publish without them and hold them for January 3?",
    "Jean's eighth item has no closing period. Should I add one?",
]

e = html.escape
td = 'style="border:1px solid #ccc;padding:6px 8px;vertical-align:top;"'
th = 'style="border:1px solid #ccc;padding:6px 8px;background:#f3f3f3;text-align:left;"'
def table(rows):
    body = "".join(f"<tr><td {td}>{e(n)}</td><td {td}>{e(t)}</td><td {td}>{e(a)}</td><td {td}>{e(r)}</td></tr>" for n, t, a, r, b in rows)
    return (f'<table style="border-collapse:collapse;font-size:14px;"><tr><th {th}>#</th><th {th}>Article</th>'
            f'<th {th}>Author</th><th {th}>Received</th></tr>{body}</table>')
READY = [r for r in ROWS if r[4] == "Ready"]
WAIT = [r for r in ROWS if r[4] != "Ready"]
HTML = f"""<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#222;">
<p>Dear Judy and Sig,</p>
<p>Six of the ten articles are built. You can preview the edition here: <a href="{LINK}">{LINK}</a></p>
<p><b style="color:#1a7f37">Ready ({len(READY)})</b></p>
{table(READY)}
<p><b style="color:#9a6700">Waiting for text and photos ({len(WAIT)})</b> (placeholders until they arrive)</p>
{table(WAIT)}
<p><b>Done since my last note:</b></p>
<ul>{''.join(f'<li>{e(d)}</li>' for d in DONE)}</ul>
<p><b>Questions:</b></p>
<ol>{''.join(f'<li>{e(q)}</li>' for q in QUESTIONS)}</ol>
<p>Cheers,<br>John</p>
</div>"""

PLAIN = ("Dear Judy and Sig,\n\nSix of the ten articles are built. You can preview the edition here: " + LINK + "\n\n"
         + f"Ready ({len(READY)}):\n" + "\n".join(f"{n}. {t} ({a}) -- {r}" for n, t, a, r, b in READY)
         + f"\n\nWaiting for text and photos ({len(WAIT)}):\n" + "\n".join(f"{n}. {t} ({a}) -- {r}" for n, t, a, r, b in WAIT)
         + "\n\nDone since my last note:\n" + "\n".join(f"- {d}" for d in DONE)
         + "\n\nQuestions:\n" + "\n".join(f"{i}. {q}" for i, q in enumerate(QUESTIONS, 1))
         + "\n\nCheers,\nJohn\n")

if __name__ == "__main__":
    open(sys.argv[1], "w").write(HTML)
    if "--send" in sys.argv:
        sys.path.insert(0, "/Users/john/.claude/scripts")
        import requests
        from gmail_api import get_access_token
        msg = MIMEMultipart("alternative")
        msg["To"], msg["Cc"], msg["Subject"] = TO, CC, SUBJECT
        msg.attach(MIMEText(PLAIN, "plain", "utf-8"))
        msg.attach(MIMEText(HTML, "html", "utf-8"))
        r = requests.post("https://gmail.googleapis.com/gmail/v1/users/me/messages/send",
                          headers={"Authorization": f"Bearer {get_access_token()}"},
                          json={"raw": base64.urlsafe_b64encode(msg.as_bytes()).decode()})
        r.raise_for_status(); j = r.json()
        from gmail_api import _print_sent_time
        _print_sent_time(get_access_token(), j.get("id"))
    else:
        print(PLAIN)
