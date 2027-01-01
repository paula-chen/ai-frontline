#!/usr/bin/env python3
import re, json, pathlib
B = pathlib.Path(__file__).resolve().parent
SRC = B.parent / "final-locked.md"

def extract():
    text = SRC.read_text(encoding="utf-8")
    parts = {"1": [], "2": []}
    part = None
    chapter = ""
    visual = ""
    unknown = []
    for raw in text.splitlines():
        l = raw.strip()
        if l.startswith("## "):
            part = "1" if l.startswith("## 3.") else "2" if l.startswith("## 4.") else None
            continue
        if not part or not l:
            continue
        if l.startswith("### "):
            chapter = re.sub(r"\s*〔.*?〕", "", l[4:]).strip()
            visual = ""
            continue
        if l.startswith(">"):
            visual = l[1:].strip()
            continue
        m = re.match(r"\*\*〔(数字人|旁白)〕\*\*\s*(.+)", l)
        if m:
            spoken = m.group(2).strip()
            if re.search(r"[〔〕\[\]]|\*\*", spoken):
                raise ValueError("Unexpected markup: " + spoken)
            parts[part].append(dict(id=len(parts[part]), type="avatar" if m.group(1)=="数字人" else "narration",
                text=spoken, chapter=chapter, visual=visual, sources=[int(x) for x in re.findall(r"\[(\d+)\]", visual.split("来源：")[-1])] if "来源：" in visual else [], pause=0))
            continue
        p = re.fullmatch(r"〔(?:短)?停顿?\s*([\d.]+)\s*秒〕", l)
        if p:
            parts[part][-1]["pause"] = float(p.group(1))
            continue
        if l.startswith("**【Paula") or re.fullmatch(r"\*\*〔第[一二]部分.*〕\*\*", l):
            continue
        unknown.append(l)
    if unknown:
        raise ValueError("Unrecognized lines: " + repr(unknown))
    return parts

if __name__ == "__main__":
    parts = extract()
    titlepart = parts
    stats = {}
    for p, segs in parts.items():
        out = "\n\n".join(s["text"] for s in segs) + "\n"
        (B / f"part{p}.txt").write_text(out, encoding="utf-8")
        joined = "".join(s["text"] for s in segs)
        han = len(re.findall(r"[\u3400-\u9fff]", joined))
        av = sum(len(s["text"]) for s in segs if s["type"]=="avatar")
        stats[p] = dict(characters=len(joined), characters_with_newlines=len(out), han=han,
            segments=len(segs), avatar_share=round(av/len(joined),4))
    assert "我在计算机技术领域工作了四十多年" in (B/"part1.txt").read_text()
    (B/"segments.json").write_text(json.dumps(parts, ensure_ascii=False, indent=2), encoding="utf-8")
    (B/"counts.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2))
