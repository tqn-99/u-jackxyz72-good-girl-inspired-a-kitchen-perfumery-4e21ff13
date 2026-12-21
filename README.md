# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun · u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/tqn-99/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/tqn-99/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

Kompetisi: https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13 — hadiah $2, 10 dibayar, deadline 22 Des 2026 19:00 WIB.

## Entry

Resep parfum DIY sederhana 20,0 g (15% scent) terinspirasi Carolina
Herrera Good Girl, hanya dari 7 notes publiknya: almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao, vanilla. Gram per bahan
0,1 g yang bisa ditimbang timbangan dapur, subtotal kelompok
base 1,3 g + middle 0,7 g + heart 1,0 g = 3,0 g scent + 17,0 g
perfumer's alcohol = 20,0 g. Langkah mixing pemula, maceration/curing
14 hari, patch-test 24 jam. Teks entry 974 karakter (batas 1000).
Program memvalidasi notes, gram, total batch, dan konsentrasi 15%
sebelum menulis output.

## Cara tes lokal

Butuh Python 3 (standard library saja, tanpa dependensi).

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Program menulis teks entry ke `entry.txt` di direktori output
(env `MAKEFUN_OUTPUT_DIR`, default `/output`), membuat direktori
bila belum ada, lalu exit 0. Validasi internal memeriksa panjang
1–1000 karakter, 7 notes publik bergram, total 20,0 g, konsentrasi
15%, curing dan patch-test; exit 1 dengan pesan stderr bila gagal.
