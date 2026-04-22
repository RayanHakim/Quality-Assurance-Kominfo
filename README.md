# 🧪 Automation Testing - Web Portal Dinkominfostasandi Purworejo

Repository ini berisi implementasi **pengujian otomatis (Automation Testing)** pada sistem Web Portal Dinkominfostasandi Purworejo yang dikembangkan selama program magang.

Fokus utama README ini adalah pada **Quality Assurance (QA)**, mencakup:

- UI Testing (Selenium)
- Unit Testing (Pytest)
- Load Testing (Locust)

---

## 🎯 Tujuan Pengujian

Pengujian dilakukan untuk memastikan bahwa sistem:

- ✅ Berjalan sesuai fungsionalitas  
- ✅ Bebas dari bug pada fitur utama  
- ✅ Stabil saat diakses banyak user  
- ✅ Memiliki performa yang baik  
- ✅ Meminimalisir error pada production  
- ✅ Memberikan pengalaman pengguna yang optimal  

---

## 🧪 Jenis Pengujian

### 🔹 1. UI Testing (Selenium)

Pengujian ini menggunakan **Selenium WebDriver** untuk melakukan simulasi interaksi user secara langsung pada browser (end-to-end testing).  
Tujuannya adalah memastikan bahwa seluruh fitur dapat digunakan sebagaimana mestinya dari sisi user.

#### ⚙️ Pendekatan yang Digunakan:
- Menggunakan **Explicit Wait** untuk memastikan elemen siap digunakan.
- Menghindari **flaky test** dengan sinkronisasi DOM.
- Interaksi dengan berbagai elemen kompleks seperti: Form input, Button, Modal, Alert, dan Iframe (TinyMCE Editor).

#### 📌 Skenario Pengujian:
- Login admin berhasil dengan kredensial valid.
- Login admin gagal dengan kredensial salah.
- Menambahkan berita baru melalui dashboard admin.
- Mengisi konten berita menggunakan TinyMCE editor (iframe handling).
- Validasi redirect halaman setelah aksi tertentu.
- Handling alert setelah submit form.
- Searching Berita dari Sisi User
- Klik Tombol Theme User
- Klik Tombol Kanal Aduan

#### 📂 Lokasi:
`automation-testing/selenium/`

#### ⚙️ Fitur yang Diimplementasikan:
- 📸 Screenshot otomatis saat test sukses & gagal.
- 📝 Logging hasil pengujian ke file `.txt`.
- ⏱️ *Explicit wait* untuk stabilitas testing.
- 🔁 *Reusable test structure*.
- ❌ Error handling + debugging support.

#### 📊 Output:
- File log pengujian.
- Screenshot hasil test.
- Status pass/fail tiap skenario.

---

### 🔹 2. Unit Testing (Pytest)

Pengujian ini menggunakan **Pytest** untuk melakukan validasi terhadap endpoint dan logic backend secara cepat. Tujuannya adalah memastikan bahwa setiap bagian kecil dari sistem (unit) bekerja dengan benar secara independen.

#### ⚙️ Pendekatan yang Digunakan:
- Pengujian berbasis HTTP request menggunakan library `requests`.
- Validasi response code dan behavior endpoint.
- Pengujian ringan tanpa browser (*fast execution*).

#### 📌 Skenario Pengujian:
- Test akses homepage (`/`) → status 200.
- Test akses dashboard admin tanpa login → redirect (301/302).
- Test halaman tidak ditemukan → 404.
- Test akses file statis (CSS/JS).
- Test sederhana untuk validasi logic internal.

#### 📂 Lokasi:
`automation-testing/junit/`

#### ⚙️ Fitur:
- ⚡ Eksekusi cepat (*lightweight testing*).
- 📊 Support report dalam format HTML.
- 🔍 Validasi endpoint secara langsung.
- 🧩 Mudah diintegrasikan dengan CI/CD.

#### 📊 Output:
- Report testing (HTML).
- Status pass/fail tiap endpoint.
- Debug print untuk monitoring.

---

### 🔹 3. Load Testing (Locust)

Pengujian ini menggunakan **Locust** untuk mensimulasikan banyak user secara bersamaan guna mengukur performa sistem. Tujuannya adalah mengetahui batas kemampuan sistem serta memastikan stabilitas saat traffic tinggi.

#### ⚙️ Pendekatan yang Digunakan:
- Simulasi user realistis dengan behavior berbeda.
- Pembatasan jumlah request per user.
- Distribusi beban berdasarkan skenario.

#### 📌 Konfigurasi:
- 👥 **1000 virtual users**
- ⏱️ **Ramp-up:** 60 detik
- 📊 **Steady state:** 5 menit
- 📉 **Ramp-down:** 2 menit
- 🔒 Maksimal 50 request per user

#### 📌 Skenario Aktivitas User:
- Mengakses homepage.
- Membuka halaman login.
- Mengakses API endpoint.
- Mengakses dashboard (dengan simulasi login).

#### 📌 Endpoint yang diuji:
- `/` (Homepage)
- `/login`
- `/api/health`
- `/admin/dashboard`

#### 📂 Lokasi:
`automation-testing/jmeter/` (atau folder locust terkait)

#### ⚙️ Fitur:
- 📈 Monitoring response time.
- 📊 Statistik request (*success & failure*).
- 🔁 Simulasi behavior user realistis.
- 🧠 Custom load pattern (*ramp-up & ramp-down*).
- 🔒 Limit request untuk mencegah overkill.

#### 📊 Output:
- Dashboard Locust (real-time monitoring).
- Grafik performa (response time & throughput).
- Statistik error rate.

---

## 📂 Struktur Folder Testing

```text
automation-testing/
├── selenium/
│   ├── tests/          # Script test UI
│   ├── logs/           # Log hasil testing
│   └── screenshots/    # Screenshot hasil test
│
├── junit/
│   ├── test_routes.py  # Unit testing
│   └── reports/        # Report HTML
│
└── jmeter/             # Folder Load Testing
    ├── locustfile.py   # Script load testing
    └── results/        # Hasil pengujian
