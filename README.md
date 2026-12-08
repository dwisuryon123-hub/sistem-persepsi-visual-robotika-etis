[![Engineered By](https://img.shields.io/badge/Engineered%20By-Dwi%20Suryo%20Nugroho-1E3A5F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/dwisuryon123-hub)

# Sistem Persepsi Visual & Kendali Aktuator Industri

![Python](https://img.shields.io/badge/Python-3.10+-2B6CB0?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-0F766E?style=for-the-badge&logo=opencv&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8n-Real--Time%20Inference-1E293B?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Operator%20HMI-B91C1C?style=for-the-badge&logo=streamlit&logoColor=white)

> **System Architecture & Core Engine by Dwi Suryo Nugroho**  
> *Real-Time Machine Vision, Automated Material Routing, & Human-Zone Safety Interlock*

---

## Ringkasan Sistem

**Sistem Persepsi Visual & Kendali Aktuator Industri** adalah perangkat lunak inspeksi optik *real-time* berbasis arsitektur modular (**Backend–UI Separation**) untuk mengotomatisasi pemilahan material pada lini konveyor sekaligus menjamin keselamatan fisik dan privasi operator di sekitar zona kerja mesin.

Sistem ini mengintegrasikan inferensi deteksi objek **YOLOv8n** dan pemrosesan citra **OpenCV** dengan antarmuka kendali operator (**Streamlit HMI**) untuk menghasilkan keputusan jalur aktuator secara deterministik dan terukur.

---

## Kapabilitas Utama

* **Automated Actuator Routing:** Mengklasifikasikan dan mengarahkan material secara otomatis ke tiga jalur operasi:
  * **Jalur A (Daur Ulang / Anorganik):** Penanganan material botol, wadah, dan polimer.
  * **Jalur B (Organik / Serat):** Penanganan material organik dan berbasis kertas.
  * **Jalur C (Inspeksi Umum):** Pengalihan objek non-target untuk mencegah kesalahan aktuasi mekanik.
* **Safety-First Interlock (`EMERGENCY STOP`):** Memprioritaskan keselamatan manusia di atas eksekusi produksi. Ketika keberadaan operator (`person`) terdeteksi memasuki zona kerja kamera, sistem langsung memicu penghentian darurat pada seluruh aktuator.
* **Human-in-the-Loop Verification Gate:** Deteksi dengan tingkat keyakinan (*confidence score*) di bawah ambang batas `0.60` otomatis ditahan untuk verifikasi manual operator.
* **Built-in Privacy-by-Design:** Fitur anonimisasi area wajah secara otomatis saat operator tertangkap kamera untuk menjaga kepatuhan privasi di area kerja.
* **Operational Telemetry & Audit Log:** Pemantauan latensi inferensi (`ms`), estimasi *throughput* (`FPS`), serta ekspor log keputusan terstruktur ke format `.csv`.

---

## Arsitektur Modular

```text
sistem-persepsi-visual-robotika-etis/
├── app.py              # Operator HMI (Dual-mode input: File Citra & Kamera Live, kontrol parameter, telemetri)
├── cv_backend.py       # Core Vision Engine (VisualRoboticsBackend, inferensi YOLOv8n, logika safety interlock)
├── requirements.txt    # Spesifikasi dependensi lingkungan produksi
└── README.md           # Dokumentasi teknis sistem
