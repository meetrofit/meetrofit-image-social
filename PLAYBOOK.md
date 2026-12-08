# Playbook konten Instagram Meetrofit

Repo ini dipakai Claude untuk membuat dan memposting konten Instagram Meetrofit.
`main` berisi brand kit dan playbook (permanen). Gambar postingan hanya transit di
cabang sementara `post-YYYY-MM-DD` dan cabang itu DIHAPUS setelah berhasil diposting.

## Fakta Meetrofit (jangan mengarang di luar ini)
- Sistem manajemen gym: Aplikasi Kasir (tablet front desk), Aplikasi Owner (GRATIS, iOS & Android), Aplikasi Member (khusus paket Pro), perangkat akses pintu.
- Paket: Basic Rp125.000/bulan (hingga 200 data member, tanpa absensi karyawan, tanpa aplikasi Member). Pro Rp250.000/bulan (hingga 5.000 data member, absensi karyawan, terhubung aplikasi Member). Semua paket gratis aplikasi Owner. Uji coba GRATIS 30 hari.
- Fitur: manajemen member & paket, check-in QR/barcode, Face ID/fingerprint (dengan perangkat), kasir POS, komisi PT otomatis, absensi karyawan (Pro), laporan keuangan, multi cabang, manajemen stok, support WhatsApp & onboarding.
- Perangkat: Turnstile & Swing Gate (QR Rp11.500.000 / Face ID Rp12.500.000), Face ID tempel pintu Rp6.500.000, Body Composition Analyzer Rp11.500.000 (baterai, simpan 1.000 member, analisa 8 titik). Harga Double Swing Gate BELUM ADA, jangan ditulis.
- Dipercaya 164+ gym & studio. Merek terdaftar DJKI milik PT INTEGRITAS KARYA MANDIRI (bukan perorangan).
- Kontak: WhatsApp 0815-1515-1622. Jangan menulis username Instagram (belum dipastikan).

## Gaya desain
- Background putih, aksen merah #E11D2E / #A50E1C, teks #121216, abu #5C5C68. Tidak pakai background hitam.
- Feed 1080x1350 (4:5), carousel 3-4 slide, mockup aplikasi hanya di slide terakhir kecuali diminta lain. Story 1080x1920.
- Teks singkat, gampang dibaca, judul besar 2 baris (baris kedua merah).
- Pakai `kit/brand.py` (helper: logo, dots, kicker, big, sub, swipe, tablet, phone, ic/IC, render). Contoh lengkap: `kit/examples/cerita_gym.py`.
  Render: `python3 -m kit.examples.<nama>` dari root repo, hasil di `out/`. Selalu lihat hasil render sebelum dikirim.

## Gaya caption
- Bahasa Indonesia natural seperti orang ngobrol, TANPA emoji, tidak terdengar seperti AI.
- 2-3 paragraf pendek: cerita/masalah -> solusi Meetrofit -> ajakan (gratis 30 hari, WA 0815-1515-1622).
- 6-8 hashtag di akhir, misalnya #aplikasigym #manajemengym #bisnisgym #gymindonesia #meetrofit.

## Tema bergilir (hindari mengulang tema 7 hari terakhir, lihat content/log.md)
1. Cerita masalah pemilik gym (member expired masuk, titip absen, kas bocor, data member di buku)
2. Fitur aplikasi (kasir, owner, member, laporan, multi cabang)
3. Perangkat (turnstile, swing gate, Face ID, body analyzer)
4. Harga & paket / promo gratis 30 hari
5. Kepercayaan (164+ gym, legalitas DJKI PT, klien)
6. Tips bisnis gym (retensi member, kelas, PT)
7. Tutorial singkat (hubungkan member, check-in)

## Prosedur posting (setelah user bilang "approve")
1. Buat cabang `post-YYYY-MM-DD` dari main, taruh gambar di `YYYY/M/D/` (bulan & tanggal tanpa nol), commit, push.
2. URL publik: `https://raw.githubusercontent.com/meetrofit/meetrofit-image-social/post-YYYY-MM-DD/<path>`.
3. Feed carousel: Zapier Instagram for Business `publish_media_v2` (tool_name `instagram_for_business_publish_photo_s`), instagramPageId `17841469509305608`, media = daftar URL berurutan, caption.
4. Story (kalau ada story.jpg): Zapier `instagram_for_business_make_api_mutating_request` POST `https://graph.facebook.com/v21.0/17841469509305608/media` query image_url + media_type=STORIES, lalu POST `.../media_publish` query creation_id.
5. Ambil permalink: GET `https://graph.facebook.com/v21.0/<media_id>?fields=permalink`.
6. Kalau berhasil: hapus cabang (`git push origin --delete post-YYYY-MM-DD`), tambah 1 baris di `content/log.md` (tanggal, tema, judul, link) di main. Kalau gagal: JANGAN hapus cabang, laporkan ke user.
7. Laporkan link postingan ke user.

## Aturan persetujuan
- JANGAN memposting apa pun tanpa user menulis "approve" (atau setuju jelas) untuk draft itu.
- Revisi dari user -> perbaiki, kirim ulang, tunggu approve lagi.
