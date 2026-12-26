import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["crumb", "in_en", "version_en", "version_de", "ld_name", "ld_about", "ld_alt"]
KEYS = list(segs) + EXTRA

def strip_code(s): return re.sub(r'<style.*?</style>|<script.*?</script>', '', s, flags=re.S)
def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = strip_code(s)
    s = re.sub(r'<a href="[^"]*"', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))

class WF(HTMLParser):
    VOID = {'br', 'img', 'hr'}
    def __init__(self): super().__init__(); self.stack = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t: self.err.append(f"mismatch </{t}> {self.stack[-3:]}")
        else: self.stack.pop()

tpl_tags = tags(tpl)
en_nums = nums(en)
en_txt = strip_code(en)
tpl_txt = strip_code(tpl)
NAMES = ["112", "116 117", "0800 111 0 111", "TelefonSeelsorge", "Cochrane", "PRECISE", "NEJM", "NIHR", "NHMRC", "Ontario", "Annals of Internal Medicine", "AkdÄ", "NHS", "MHRA", "EMA", "EPAR", "CD007076", "Drug Safety", "N Engl J Med", "Ann Intern Med", "Cochrane Database Syst Rev", "nhs.uk", "MedlinePlus"]
GROUPS = {"HIV": ("HIV", "VIH"), "ADHD": ("ADHD", "TDAH", "DEHB", "ADHS")}
FIXED = ["s157", "s159", "s161", "s163", "s167", "s169", "s171", "s173"]
REFMAP = {"s119": "warn_h", "s126": "faq_h", "s144": "rel_h", "s153": "cta_lead", "s155": "cta_btn", "s156": "sources_h"}
Q = ("s54", "s69", "s110", "s127", "s129", "s131", "s133", "s135", "s137", "s139", "s141")
DOT = ("s10", "s14", "s26", "s32", "s34", "s53", "s64", "s68", "s79", "s85", "s90", "s98", "s99", "s100", "s101", "s103", "s104", "s106", "s107", "s108", "s109",
       "s112", "s114", "s116", "s118", "s125", "s128", "s130", "s132", "s134", "s136", "s138", "s140", "s177")
COLON = ("s111", "s113", "s115", "s117", "s153")
PAREN = ("s6", "s28", "s83")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + PAREN)
HEAD = ("s11", "s15", "s27", "s33", "s65", "s80", "s91", "s102", "s105", "s119", "s126", "s144", "s156")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources</h2>", " ;", " .", "Interactions", "contraception", "addiction", "confusion", "vision", "constipation", "capsules", "Prégabaline", "prégabaline", "pregabaline"),
         "da": ("trimester",), "nb": ("trimester",), "sv": ("trimester",),
         "es": ("alcohol",), "it": ("per cento", "sciatica", "Sciatica", "nausea", "per cent", "vision"), "fi": (), "tr": ()}
EN_FRAG = ["Medicines</span>", "Overview", "Uses</h2>", "How it is taken", "The evidence", "Side effects", "side effects", "Interactions", "Who should avoid", "Everyday life", "What does this mean", "When to see a doctor", "Related terms", "Frequently asked", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia", "Last updated", "EU emergency number",
           "in English", "(English)", "(German)", "German:", "in German", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.",
           "nerve pain", "Nerve pain", "pregnancy", "Pregnancy", "dependence", "Dependence", "withdrawal", "drowsiness", "dizziness", "Dizziness", "sciatica", "Sciatica", "seizures", "epilepsy", "Epilepsy", "neuropathy", "Neuropathy", "antiepileptic", "Antiepileptic", "opioids", "Opioids", "benzodiazepines", "Benzodiazepines",
           "weight gain", "Weight gain", "oedema", "suicidal", "breathing", "doctor", "accessed", "reviewed", "published", "Studied in", "Study type", "Duration", "Funding", "High reliability", "How reliable", "moderate evidence", "not effective", "Assessment", "Result compared", "Humans", "randomised", "double-blind", "manufacturer",
           "placebo-controlled", "birth defects", "trimester", "stillbirth", "breast milk", "contraception", "kidney", "heart failure", "addiction", "alcohol", "dummy pill", "physiotherapy", "warning signs", "sleeping pills", "sedatives", "family members", "machinery", "rash", "fainting", "confusion", "swelling", "throat", "tongue",
           "harming", "addictive", "gradually", "driving", "vision", "quickly", "difference between", "German Drug Commission", "More on", "beginner", "exam level", " pain", "constipation", "nausea", "dry mouth", "headache", "capsules", "the EU", "the UK", "Nordic", "shingles", "stroke", "spinal cord", "evidence", "benefit", "licensed", "prescription-only", "controlled drug", "substance misuse",
           "per cent", "percent", "weeks", "months", "surgery hours", "on-call", "in Germany", "Germany", "general information", "medical advice", "hard capsules", "package leaflet", "product information", "Information on pregabalin", "scheduling requirements", "crisis line", "around the clock"]
def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

ok_all = True
meta = {}
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = load(lang)
    T = dict(m.T)
    R = ref[lang]
    probs = []
    missing = [k for k in KEYS if k not in T]
    extra = [k for k in T if k not in KEYS]
    if missing: probs.append(f"missing keys {missing}")
    if extra: probs.append(f"extra keys {extra}")
    base = tpl.replace("[[title]]", m.TITLE).replace("[[lang]]", lang)
    out = base
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if out.count("<script") != 1 or "javascript:" in out.lower(): probs.append("script")
    try: json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', out, re.S).group(1))
    except Exception as e: probs.append(f"json-ld invalid {e}")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    en_n = Counter(en_nums)
    if lang == "nb": en_n["113"] += 1
    if ln != en_n: probs.append(f"nums differ: extra {ln - en_n} missing {en_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    out_txt = strip_code(out)
    for cls in ["ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-term-rel", "ma-term-cta", "ma-term-src", "ma-term-note", "ma-term-syn", "ma-term-kurz", "ma-term-meta", "ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", 'data-level="hoch"',
                "<details>", "<summary>", "<h2", "<strong>", "<b>", "<aside", "<section", "<ul", "<p", "<li>", "<a ", "<table", "<tr>", "<td>", "<th>"]:
        if out_txt.count(cls) != tpl_txt.count(cls): probs.append(f"count {cls}: {out_txt.count(cls)} vs {tpl_txt.count(cls)}")
    for nm in NAMES:
        if out_txt.count(nm) != en_txt.count(nm) and not (lang == "nb" and nm == "112"): probs.append(f"count {nm}: {out_txt.count(nm)} vs {en_txt.count(nm)}")
    for g, alts in GROUPS.items():
        c = sum(out_txt.count(a) for a in alts)
        if c != en_txt.count(g): probs.append(f"count {g} ({'/'.join(alts)}): {c} vs {en_txt.count(g)}")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    for k in FIXED: chk = chk.replace(segs[k], "")
    chk = chk.replace(T.get("s2", ""), "")  # s2 carries the English term on purpose
    if T.get("s2", "").count("pregabalin") != 1: probs.append("s2 must name the English term pregabalin once (lower case)")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 40 or "<" in m.TITLE: probs.append("TITLE must be the drug name (<= 40 chars)")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if '"' in v: probs.append(f'straight quote " in {k}')
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    for k, rk in REFMAP.items():
        if T.get(k) != R[rk]: probs.append(f"{k} must be ref {rk!r}: {R[rk]!r}")
    for k in ("crumb", "in_en", "version_en", "version_de"):
        if T.get(k) != R[k]: probs.append(f"{k} must be ref: {R[k]!r}")
    for k in Q:
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    for k in DOT:
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    for k in COLON:
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in PAREN:
        if not T.get(k, "").endswith("("): probs.append(f"{k} must end with '('")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if "2026" not in T.get("s177", ""): probs.append("s177 needs 2026")
    if "112" not in T.get("s125", "") or "116 117" not in T.get("s125", "") or "0800 111 0 111" not in T.get("s125", ""): probs.append("s125 needs 112, 0800 111 0 111 and 116 117")
    for k in ("s158", "s160", "s162", "s164", "s166", "s168", "s170", "s172", "s174", "s176"):
        if "2026" not in T.get(k, "") or not T.get(k, "").startswith("(") or not T.get(k, "").endswith(")"): probs.append(f"{k} must be in parentheses with 2026")
    for k, need in (("s158", "01/2026"), ("s160", "01/2026"), ("s162", "04/2022"), ("s164", "04/2019"), ("s166", "12/2026"), ("s168", "CD007076"), ("s176", "2024-12")):
        if need not in T.get(k, ""): probs.append(f"{k} needs {need}")
    for k in ("s165", "s175"):
        if "(" not in T.get(k, "") or not T.get(k, "").endswith(")"): probs.append(f"{k} needs the hint (in German) in parentheses at the end")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    if T.get("s3", "").lower() != m.TITLE.lower(): probs.append("s3 (bold term) must equal TITLE")
    if T.get("ld_about") != T.get("s3") or T.get("ld_name") != m.TITLE: probs.append("ld_about must equal s3, ld_name must equal TITLE")
    if not T.get("ld_alt") or T.get("ld_alt").lower() == T.get("s3", "").lower(): probs.append("ld_alt must be the local word for gabapentinoid")
    for a, b, what in (("s7", "s145", "neuropathy"), ("s13", "s146", "gabapentin"), ("s9", "s147", "GAD"), ("s21", "s148", "epilepsy"), ("s19", "s149", "PHN"), ("s93", "s150", "opioids"), ("s95", "s151", "benzodiazepines"), ("s5", "s152", "antiepileptics"), ("s13", "s143", "gabapentin"), ("s9", "s23", "GAD"), ("s19", "s38", "PHN")):
        if T.get(a, "").lower()[:5] != T.get(b, "").lower()[:5]: probs.append(f"{a}/{b} ({what}) same term")
    if T.get("s54") != T.get("s69") or T.get("s55") != T.get("s70") or T.get("s56") != T.get("s71") or T.get("s58") != T.get("s73") or T.get("s60") != T.get("s75") or T.get("s62") != T.get("s77"): probs.append("evidence box labels s54-s62 must equal s69-s77")
    if T.get("s49") != T.get("s52"): probs.append("s49/s52 (not effective) must be identical")
    if T.get("s158") != T.get("s160"): probs.append("s158/s160 must be identical")
    path = f"{HERE}/{lang}.html"
    open(path, "w", encoding="utf-8").write(out)
    sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
    ld = re.search(r'<script type="application/ld\+json">.*?</script>', out, re.S).group(0)
    body = out.replace(ld, "<!-- MA-LD-PLACEHOLDER -->")
    bpath = f"{HERE}/body_{lang}.html"
    open(bpath, "w", encoding="utf-8").write(body)
    open(f"{HERE}/ld_{lang}.txt", "w", encoding="utf-8").write(ld)
    meta[lang] = dict(title=m.TITLE, seo_title=m.SEO_TITLE, seo_desc=m.SEO_DESC, focus=m.FOCUS, slug=m.SLUG, sha=sha, path=path, bytes=len(out.encode("utf-8")),
                      body_sha=hashlib.sha256(body.encode("utf-8")).hexdigest(), body_path=bpath, body_bytes=len(body.encode("utf-8")), ld_len=len(ld))
    status = "OK" if not probs else "PROBLEM " + "; ".join(probs)
    ok_all &= not probs
    print(f"{lang}: {status}  bytes={len(out.encode('utf-8'))} title={len(m.SEO_TITLE)} desc={len(m.SEO_DESC)}")
if not sys.argv[1:]:
    json.dump(meta, open(f"{HERE}/meta.json", "w"), ensure_ascii=False, indent=1)
print("ALL OK" if ok_all else "FIX NEEDED")
