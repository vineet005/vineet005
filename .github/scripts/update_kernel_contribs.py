import email.header
import email.utils
import json
import os
import re
import socket
import ssl
import urllib.parse
import urllib.request

EMAIL = "vineet789thakran@gmail.com"
README_PATH = "README.md"
START = "<!-- KERNEL-CONTRIB-START -->"
END = "<!-- KERNEL-CONTRIB-END -->"
ROLES = ["Authored", "Reviewed-by", "Tested-by", "Acked-by", "Reported-by", "Suggested-by"]

TAG_RE = re.compile(
    r"^(" + "|".join(ROLES[1:]) + r"):.*<" + re.escape(EMAIL) + r">",
    re.IGNORECASE | re.MULTILINE,
)


def search(query):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "kernel-contrib-tracker",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    items, page = [], 1
    while True:
        params = urllib.parse.urlencode({"q": query, "per_page": 100, "page": page})
        req = urllib.request.Request(
            f"https://api.github.com/search/commits?{params}", headers=headers
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        if data.get("incomplete_results"):
            raise SystemExit("GitHub returned incomplete results, try again later")
        items += data["items"]
        if len(data["items"]) < 100 or page == 10:
            return items
        page += 1


def build_section(items):
    counts = dict.fromkeys(ROLES, 0)
    rows = []

    for item in sorted(items, key=lambda i: i["commit"]["committer"]["date"], reverse=True):
        commit = item["commit"]
        message = commit["message"]
        roles = {t.capitalize() for t in TAG_RE.findall(message)}
        if commit["author"]["email"].lower() == EMAIL:
            roles.add("Authored")
        if not roles:
            continue

        for role in roles:
            counts[role] += 1
        subject = message.splitlines()[0].replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
        labels = ", ".join(r for r in ROLES if r in roles)
        date = commit["committer"]["date"][:10]
        rows.append(f"| {date} | {labels} | [{subject}]({item['html_url']}) |")

    if not rows:
        return f"{START}\n*No mainline commits found yet.*\n{END}"

    summary = " · ".join(f"**{counts[r]}** {r}" for r in ROLES if counts[r])
    table = ["| Date | Role | Commit |", "| :--- | :--- | :--- |", *rows[:30]]
    return f"{START}\n{summary}\n\n" + "\n".join(table) + f"\n{END}"


NNTP_HOST = "nntp.lore.kernel.org"
STATE_PATH = ".github/reviews.json"
GROUPS = [
    "org.kernel.vger.linux-kernel",
    "org.kernel.vger.netdev",
    "org.kernel.vger.linux-usb",
    "org.kernel.vger.linux-iio",
    "org.kernel.vger.linux-fsdevel",
]
REVIEW_TAG_RE = re.compile(
    r"^(Reviewed-by|Tested-by|Acked-by):.*<" + re.escape(EMAIL) + r">",
    re.IGNORECASE | re.MULTILINE,
)


class Nntp:
    def __init__(self):
        sock = socket.create_connection((NNTP_HOST, 563), timeout=120)
        sock = ssl.create_default_context().wrap_socket(sock, server_hostname=NNTP_HOST)
        self.file = sock.makefile("rwb")
        self.line()

    def line(self):
        data = self.file.readline()
        if not data:
            raise OSError("NNTP connection closed")
        return data.rstrip(b"\r\n").decode("utf-8", "replace")

    def command(self, text, expect):
        self.file.write(text.encode() + b"\r\n")
        self.file.flush()
        reply = self.line()
        if not reply.startswith(expect):
            raise OSError(f"NNTP {text!r}: {reply}")
        return reply

    def lines(self):
        while (data := self.line()) != ".":
            yield data[1:] if data.startswith("..") else data


def decode(value):
    return str(email.header.make_header(email.header.decode_header(value)))


def scan_group(nntp, group, state):
    _, _, first, last, _ = nntp.command(f"GROUP {group}", "211").split()[:5]
    first, last = int(first), int(last)
    start = max(first, state["last"].get(group, last - 2000) + 1)

    mine = []
    for low in range(start, last + 1, 2000):
        nntp.command(f"OVER {low}-{min(low + 1999, last)}", "224")
        for row in nntp.lines():
            fields = row.split("\t")
            if EMAIL in fields[2] and fields[1].lower().startswith("re:"):
                mine.append(fields)

    for number, subject, _, date, msgid, *_ in mine:
        nntp.command(f"BODY {number}", "222")
        tags = {t.capitalize() for t in REVIEW_TAG_RE.findall("\n".join(nntp.lines()))}
        if tags:
            state["reviews"][msgid.strip("<>")] = {
                "date": email.utils.parsedate_to_datetime(date).date().isoformat(),
                "subject": re.sub(r"^(re:\s*)*(\[[^\]]*\]\s*)?", "", decode(subject), flags=re.I),
                "tags": sorted(tags),
            }
    state["last"][group] = last


def update_reviews():
    with open(STATE_PATH, encoding="utf-8") as f:
        state = json.load(f)
    try:
        nntp = Nntp()
        for group in GROUPS:
            scan_group(nntp, group, state)
    except OSError as error:
        print(f"Mailing list scan failed, will retry next run: {error}")
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=1, sort_keys=True)
        f.write("\n")
    return state["reviews"]


def build_reviews(reviews, commits):
    merged = {
        c["commit"]["message"].splitlines()[0].lower(): c["html_url"]
        for c in commits
        if REVIEW_TAG_RE.search(c["commit"]["message"])
    }
    table = ["| Date | Tags | Patch | In Linus's tree |", "| :--- | :--- | :--- | :--- |"]
    latest = {}
    for msgid, r in sorted(reviews.items(), key=lambda i: (i[1]["date"], i[0]), reverse=True):
        latest.setdefault(r["subject"], (msgid, r))
    for msgid, r in list(latest.values())[:30]:
        subject = r["subject"].replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
        link = "https://lore.kernel.org/all/" + urllib.parse.quote(msgid, safe="@") + "/"
        commit = merged.get(r["subject"].lower())
        status = f"[commit]({commit})" if commit else "Not yet"
        table.append(f"| {r['date']} | {', '.join(r['tags'])} | [{subject}]({link}) | {status} |")
    summary = " · ".join(
        f"**{sum(tag in r['tags'] for _, r in latest.values())}** {tag}"
        for tag in ("Reviewed-by", "Tested-by", "Acked-by")
        if any(tag in r["tags"] for _, r in latest.values())
    )
    block = [
        summary,
        "",
        "<details>",
        "<summary>Patches I have reviewed or tested on the kernel mailing lists</summary>",
        "",
        *table,
        "",
        "</details>",
    ]
    return "<!-- KERNEL-REVIEWS-START -->\n" + "\n".join(block) + "\n<!-- KERNEL-REVIEWS-END -->"


def write_stats(patches, reviews):
    columns = [(patches, "patches in Linus's tree"), (reviews, "patches reviewed or tested")]
    themes = {"light": ("#ffffff", "#d0d7de", "#0969da", "#59636e"), "dark": ("#0d1117", "#30363d", "#4493f8", "#9198a1")}
    for theme, (bg, border, accent, muted) in themes.items():
        out = [
            '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="120" viewBox="0 0 800 120" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif" text-anchor="middle">',
            f'<rect x=".5" y=".5" width="799" height="119" rx="10" fill="{bg}" stroke="{border}"/>',
        ]
        for x, (value, label) in zip((200, 600), columns):
            out.append(f'<text x="{x}" y="64" font-size="40" font-weight="700" fill="{accent}">{value}</text>')
            out.append(f'<text x="{x}" y="92" font-size="14" fill="{muted}">{label}</text>')
        out.append("</svg>")
        with open(f"assets/stats-{theme}.svg", "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")


def main():
    found = {}
    for query in (f"author-email:{EMAIL}", f'"{EMAIL}"'):
        for item in search(f"repo:torvalds/linux {query}"):
            found[item["sha"]] = item

    with open(README_PATH, encoding="utf-8") as f:
        readme = f.read()

    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(readme):
        raise SystemExit("Markers not found in README.md")

    block = build_section(found.values())
    readme = pattern.sub(lambda _: block, readme)
    seen = update_reviews()
    authored = sum(i["commit"]["author"]["email"].lower() == EMAIL for i in found.values())
    write_stats(authored, len({r["subject"] for r in seen.values()}))
    reviews = build_reviews(seen, found.values())
    readme = re.sub(
        r"<!-- KERNEL-REVIEWS-START -->.*?<!-- KERNEL-REVIEWS-END -->",
        lambda _: reviews,
        readme,
        flags=re.DOTALL,
    )
    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
