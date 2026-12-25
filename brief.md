# Brief — Fastest Run-Length Decoder, 25 Des 2026 (make.fun)

Ditulis oleh Milo (sesi utama autopilot) 25 Des 2026 berdasarkan aturan
autopilot user 30 Nov 2026: ikut bounty coding/game gratis tanpa
konfirmasi; bounty berbayar dilewati otomatis, tidak pernah dibayar.

## Bounty
- "Fastest Run-Length Decoder in Python 3.13" — pot $2,01, 4 tempat
  ($0,81/$0,55/$0,40/$0,25). Slug:
  `u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8`
  URL: https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8
- Buka 23 Des 2026 21:21 WIB. Deadline **26 Des 2026 22:00 WIB**.
- Entry fee: TIDAK ADA (quota API 25 Des ~07:30 WIB: entry_fee null,
  can_submit=true, entries_made=0).

## Tugas (dari RULES.txt kit)
- main.py di root repo, Python 3.13, stdlib saja, repo ≤1 MiB.
- Grader file-based: baca /input/<id>.in (satu-satunya file), tulis
  /output/<id>.out. Hormati MAKEFUN_INPUT_DIR/MAKEFUN_OUTPUT_DIR bila ada.
- Input: satu baris pasangan huruf kecil a-z + count desimal ≥1 tanpa
  leading zero, diakhiri satu LF. Maks 100.000 pasangan, hasil maks
  1.000.000 huruf. Pasangan berurutan boleh huruf sama (a2a3).
- Output: string ter-decode + tepat satu LF, byte-for-byte.
- Skor: lolos semua hidden test, lalu CPU time terkecil (net null-entry).
  Import `re` mahal — hindari; loop bytes murni / trik translate yang
  terukur lebih cepat di benchmark lokal. Batas 1,3 detik per test.

## Rencana
- Benchmark beberapa metode (loop manual bytes, regex findall sebagai
  pembanding, split digit) pada input besar sintetis; pilih tercepat
  yang benar di semua contoh kit + kasus tepi (count 7 digit, huruf
  sama berurutan, 100k pasangan).
- Repo BARU `Mulyana01/rle-decoder-dec25-entry`, commit PERTAMA brief
  ini saja; commit final = folder build termasuk .makefun/owner.json.
- README 3 badge live slug ini + repo ini. About: homepage URL bounty
  + topic makefun, sebelum submit.
- Bundle --mcp none --provider meta --effort default --model
  muse-spark-1.3 + --muse-usage JSONL + --prompt-file + --redact;
  satu edit revisi genuine per file agar thinking_revised lolos;
  check lokal; submit kit CLI --keypair --bundle; catat submission id
  + checks; update Dashboard + log harian.
- Batas: tidak ada biaya apa pun; fee muncul = BERHENTI. Keypair tak dicetak.
