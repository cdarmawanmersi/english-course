# English Course · Final Exam Review

Media belajar interaktif untuk persiapan final exam (Meeting 2–17 + Speaking Mock Test): ringkasan materi per meeting dan 260 soal kuis pilihan ganda dengan pembahasan.

**Online:** https://cdarmawanmersi.github.io/english-course/

**Offline:** buka `Final Exam Quiz.html` langsung di browser. Tidak perlu server atau internet (kecuali untuk font).

Setiap push ke `main` otomatis membuat ulang dan memperbarui versi online (lihat `.github/workflows/pages.yml`).

**Ubah isi:** source ada di `quiz-app/` (Svelte 5 + Vite).

- Soal: `quiz-app/src/lib/questions.js`
- Ringkasan materi: `quiz-app/src/LessonBody.svelte`
- Slide PDF ringan untuk preview: `slides/`, dibuat dari PDF asli dengan `python quiz-app/scripts/compress_slides.py` (perlu PyMuPDF)
- Slide berjawaban: didaftarkan di elemen ke-5 tiap materi di `questions.js`. Halaman kunci jawaban ada di `quiz-app/scripts/answer_keys.json`, dibuat menjadi PDF dengan `python quiz-app/scripts/answer_keys.py` (lalu jalankan `compress_slides.py`)

```
cd quiz-app
npm install
npm run dev     # preview sambil mengedit
npm run build   # membuat ulang ../Final Exam Quiz.html
```
