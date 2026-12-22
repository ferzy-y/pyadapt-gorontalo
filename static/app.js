// Timer otomatis halaman materi & kuis, penghitung hint, serta latihan interaktif

document.addEventListener("DOMContentLoaded", () => {
  // 1. Timer halaman materi
  const materiTimerEl = document.getElementById("materi-timer");
  const waktuBacaInput = document.getElementById("waktu_baca_materi");
  if (materiTimerEl && waktuBacaInput) {
    let detikBaca = 0;
    setInterval(() => {
      detikBaca += 1;
      waktuBacaInput.value = detikBaca;
      const menit = String(Math.floor(detikBaca / 60)).padStart(2, "0");
      const sisa = String(detikBaca % 60).padStart(2, "0");
      materiTimerEl.textContent = `${menit}:${sisa}`;
    }, 1000);
  }

  // 2. Timer halaman kuis + pelacak hint
  const kuisTimerEl = document.getElementById("kuis-timer");
  const waktuKuisInput = document.getElementById("waktu_pengerjaan");
  const hintCountEl = document.getElementById("hint-count-display");
  const hintCountInput = document.getElementById("jumlah_hint");

  if (kuisTimerEl && waktuKuisInput) {
    let detikKuis = 0;
    setInterval(() => {
      detikKuis += 1;
      waktuKuisInput.value = detikKuis;
      const menit = String(Math.floor(detikKuis / 60)).padStart(2, "0");
      const sisa = String(detikKuis % 60).padStart(2, "0");
      kuisTimerEl.textContent = `${menit}:${sisa}`;
    }, 1000);
  }

  const openedHints = new Set();
  document.querySelectorAll(".btn-hint").forEach((btn) => {
    btn.addEventListener("click", () => {
      const soalId = btn.dataset.soalId;
      const box = document.getElementById(`hint-${soalId}`);
      if (box) {
        box.classList.add("visible");
        btn.disabled = true;
        btn.textContent = "Petunjuk Ditampilkan";
        openedHints.add(soalId);
        const totalHint = Math.min(5, openedHints.size);
        if (hintCountInput) hintCountInput.value = totalHint;
        if (hintCountEl) hintCountEl.textContent = `${openedHints.size}`;
      }
    });
  });

  // 3. Cek latihan interaktif pada halaman rekomendasi
  document.querySelectorAll(".btn-check-practice").forEach((btn) => {
    btn.addEventListener("click", () => {
      const idx = btn.dataset.index;
      const benar = btn.dataset.benar;
      const penjelasan = btn.dataset.penjelasan;
      const selected = document.querySelector(`input[name="latihan_${idx}"]:checked`);
      const feedback = document.getElementById(`feedback-${idx}`);
      if (!feedback) return;

      feedback.classList.add("show");
      if (!selected) {
        feedback.style.background = "#fffbeb";
        feedback.style.color = "#92400e";
        feedback.textContent = "Pilih salah satu jawaban terlebih dahulu.";
        return;
      }

      if (selected.value === benar) {
        feedback.style.background = "#ecfdf5";
        feedback.style.color = "#047857";
        feedback.textContent = `Benar! ${penjelasan}`;
      } else {
        feedback.style.background = "#fef2f2";
        feedback.style.color = "#b91c1c";
        feedback.textContent = `Kurang tepat. Jawaban yang benar: "${benar}". ${penjelasan}`;
      }
    });
  });
});
