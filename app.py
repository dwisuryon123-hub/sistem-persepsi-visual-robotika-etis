import streamlit as st
import numpy as np
from PIL import Image
from cv_backend import VisualRoboticsBackend

# Konfigurasi Halaman
st.set_page_config(
    page_title="Prototipe Computer Vision & Robotika Etis",
    page_icon="🤖",
    layout="wide"
)

# Cache model agar tidak dimuat ulang setiap kali slider digeser
@st.cache_resource
def load_backend():
    return VisualRoboticsBackend("yolov8n.pt")

backend = load_backend()

# Header Aplikasi
st.title("🤖 Sistem Persepsi Visual & Robotika Etis")
st.markdown(
    "Purwarupa *Computer Vision* dengan pemisahan arsitektur **Backend-UI**, "
    "kontrol *Confidence Threshold*, simulasi keputusan aktuator, dan *Privacy-by-Design*."
)

# --- SIDEBAR: KONTROL PARAMETER & TATA KELOLA ETIKA ---
st.sidebar.header("⚙️ Kontrol Parameter & Etika")

input_mode = st.sidebar.radio("1. Sumber Input Visual:", ["Unggah Gambar", "Kamera Web (Live Capture)"])

conf_threshold = st.sidebar.slider(
    "2. Confidence Threshold (Sensitivitas):",
    min_value=0.10, max_value=0.95, value=0.50, step=0.05,
    help="Menekan False Positive dengan menyaring deteksi berkeyakinan rendah."
)

st.sidebar.subheader("3. Preprocessing & Tata Kelola")
enable_denoise = st.sidebar.checkbox("Aktifkan Preprocessing Denoise", value=False)
enable_privacy = st.sidebar.checkbox("Privacy-by-Design (Auto-Blur Wajah)", value=True)

# --- LANGKAH 1: UNGGAH & PREVIEW ---
image_input = None
if input_mode == "Unggah Gambar":
    uploaded_file = st.file_uploader("Unggah foto objek/lingkungan (JPG/PNG):", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        image_input = Image.open(uploaded_file).convert("RGB")
else:
    camera_file = st.camera_input("Ambil gambar dari kamera:")
    if camera_file is not None:
        image_input = Image.open(camera_file).convert("RGB")

# --- LANGKAH 2 & 3: PROSES & OVERLAY ---
if image_input is not None:
    img_array = np.array(image_input)

    with st.spinner("Menjalankan pipeline Computer Vision..."):
        annotated_img, df_results, metrics = backend.process_image(
            img_array,
            conf_threshold=conf_threshold,
            enable_privacy=enable_privacy,
            enable_denoise=enable_denoise
        )

    # Peringatan Keselamatan Fisik jika manusia terdeteksi di zona kerja robot
    if metrics["emergency_triggered"]:
        st.error(
            "🚨 **PERINGATAN KESELAMATAN FISIK (HUMAN OVERSIGHT):** "
            "Manusia terdeteksi di area operasi! Sistem memicu **EMERGENCY STOP** pada aktuator robot."
        )

    # Tampilan Perbandingan Visual (Sebelum vs Sesudah)
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("1. Citra Asli (Input)")
        st.image(image_input, use_container_width=True)
    with col2:
        st.subheader("2. Hasil Persepsi & Anotasi")
        st.image(annotated_img, use_container_width=True)

    st.divider()

    # --- LANGKAH 4: INSIGHT METRIK & EKSPOR LAPORAN ---
    st.subheader("📊 Metrik Operasional & Audit Etika")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Objek Terdeteksi", f"{metrics['total_objects']} Objek")
    m2.metric("Latency Inferensi", f"{metrics['latency_ms']} ms")
    m3.metric("Throughput Estimasi", f"{metrics['fps']} FPS")
    m4.metric("Wajah Dianonimkan", f"{metrics['faces_blurred']} Wajah")

    st.subheader("📋 Log Keputusan Aktuator & Human-in-the-Loop")
    if not df_results.empty:
        st.dataframe(df_results, use_container_width=True)

        # Tombol Unduh Laporan Observasi (CSV)
        csv_data = df_results.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Unduh Laporan Observasi (CSV)",
            data=csv_data,
            file_name="laporan_observasi_cv_robotika.csv",
            mime="text/csv"
        )
    else:
        st.info("Tidak ada objek yang melewati ambang batas Confidence Threshold saat ini. Coba turunkan nilai slider di sidebar.")

else:
    st.info("👈 Silakan unggah gambar atau aktifkan kamera melalui panel di sebelah kiri untuk memulai simulasi.")