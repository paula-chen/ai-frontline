#!/usr/bin/env bash
set -euo pipefail
cd /workspace/aifrontline/year-review-2026/fix-selfref
while kill -0 1083811 2>/dev/null; do sleep 3; done
if ! grep -q 'DONE .*long-zh-2026-review-v2.mp4' render-all.log; then
 echo "Main render did not finish successfully"
 exit 1
fi
python3 -u apply_patch.py
python3 -u credits.py
python3 -u verify.py
python3 - <<'PY'
import sys,json,tempfile
from pathlib import Path
sys.path.insert(0,"/workspace/aifrontline/year-review-2026/build")
import assemble
F=Path("/workspace/aifrontline/year-review-2026/fix-selfref")
results={}
for l in ["en","zh"]:
 with tempfile.TemporaryDirectory() as w:
  assemble.run(["/workspace/yt-codes/.venv/bin/python",assemble.B/"assemble.py","--transcribe",F/f"verify-{l}-cut.wav",Path(w)/"out.json",l,"small"])
  words=json.loads((Path(w)/"out.json").read_text())
 results[l]=words
 print(l,"".join(x["text"] for x in words),flush=True)
 (F/"whisper-verification.json").write_text(json.dumps(results,ensure_ascii=False,indent=2))
PY
echo ALL_VERIFIED
