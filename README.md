# Assignment 4: Animation Engine

Dalam tugas ini, Anda akan melengkapi sebuah *engine* animasi 3D sederhana berbasis Python. Kerangka kerja dasar seperti rendering, input, dan struktur data sudah disediakan. Tugas Anda adalah mengimplementasikan logika inti matematika dan algoritma yang membuat karakter dapat bergerak.

## Struktur Project

Berikut adalah penjelasan singkat mengenai file-file yang ada:

*   **`main.py`**: Entry point program. Mengatur loop utama game, inisialisasi, dan rendering.
*   **`engine/`**: Berisi kode *low-level* untuk rendering dan input.
    *   `math_utils.py`: Kelas `Vector3` dan operasi matriks dasar.
    *   `renderer.py`: Menggambar titik dan garis 3D ke layar 2D.
*   **`model/`**: Struktur data karakter.
    *   `joint.py`: Representasi tulang/sendi (**TODO ada di sini**).
    *   `skeleton.py`: Kumpulan joint yang membentuk karakter.
*   **`animation/`**: Sistem animasi.
    *   `keyframe.py`: Data pose pada waktu tertentu.
    *   `interpolator.py`: Fungsi matematika untuk menghitung posisi di antara dua titik (**TODO ada di sini**).
    *   `animator.py`: Pengelola playback animasi (**TODO ada di sini**).
    *   `ik_solver.py`: Algoritma *Inverse Kinematics* (**TODO ada di sini**).
*   **`fsm/`**: *Finite State Machine* untuk mengatur status karakter (Idle, Walk, Run).

---

## Langkah Pengerjaan (Roadmap)

Kerjakan tugas ini sesuai urutan berikut agar Anda dapat memverifikasi setiap langkah secara bertahap.

### 1. Forward Kinematics (Dasar Pergerakan)
**File:** `model/joint.py`
**Fungsi:** `update_global_position`

Langkah pertama adalah memastikan kerangka karakter dapat terbentuk dengan benar. Anda perlu mengimplementasikan logika *Forward Kinematics*, di mana posisi dan rotasi global sebuah sendi (joint) dihitung berdasarkan transformasi parent-nya.

*   **Tugas:** Implementasikan transformasi hierarkis. Rotasi lokal joint harus ditambahkan ke rotasi global parent, dan posisi lokal harus diputar mengikuti rotasi parent sebelum ditambahkan ke posisi parent.

### 2. Interpolasi Dasar (Matematika Animasi)
**File:** `animation/interpolator.py`
**Fungsi:** `lerp` dan `catmull_rom`

Animasi membutuhkan perpindahan halus antar nilai. Anda perlu membuat dua fungsi interpolasi:
*   **`lerp` (Linear Interpolation):** Perpindahan garis lurus sederhana.
*   **`catmull_rom` (Spline Interpolation):** Perpindahan kurva halus menggunakan 4 titik kontrol.

### 3. Interpolasi Pose
**File:** `animation/interpolator.py`
**Fungsi:** `interpolate_pose`

Setelah fungsi dasar siap, gabungkan keduanya untuk menginterpolasi seluruh pose karakter (banyak joint sekaligus).

*   **Tugas:** Iterasi setiap joint dalam pose. Jika data lengkap tersedia (4 pose berurutan), gunakan `catmull_rom`. Jika tidak, gunakan `lerp` sebagai fallback.

### 4. Playback Animasi
**File:** `animation/animator.py`
**Fungsi:** `update`

Agar animasi berjalan, sistem perlu tahu frame mana yang harus ditampilkan saat ini.

*   **Tugas:**
    1.  Cari dua keyframe ($k_1$ dan $k_2$) yang mengapit waktu sekarang (`current_time`).
    2.  Hitung faktor $t$ (nilai 0.0 sampai 1.0) yang merepresentasikan seberapa jauh waktu sekarang berada di antara $k_1$ dan $k_2$.

### 5. Inverse Kinematics
**File:** `animation/ik_solver.py`
**Fungsi:** `set_chain` dan `solve`

*Inverse Kinematics* (IK) memungkinkan tangan karakter menyentuh target tertentu secara otomatis.

*   **`set_chain`:** Tentukan daftar joint yang terlibat (misal: Bahu -> Siku -> Tangan).
*   **`solve`:** Implementasikan algoritma **Gradient Descent** (atau CCD). Putar joint sedikit demi sedikit secara iteratif untuk meminimalkan jarak antara tangan (*end-effector*) dan target.

---

## Cara Menjalankan

Pastikan Anda memiliki Python dan library `pygame` terinstal.

1.  Install dependency:
    ```bash
    pip install pygame
    ```
2.  Jalankan program:
    ```bash
    python main.py
    ```

## Kontrol

*   **W / A / S / D**: Menggerakkan kamera (A/D) atau mengubah mode (W untuk Walk).
*   **R**: Run (Lari).
*   **E**: Wave (Melambaikan tangan).
*   **Spasi**: Pause/Resume animasi.
*   **Klik Kiri Mouse**: Aktifkan/Nonaktifkan mode IK.
*   **Gerak Mouse**: Menggerakkan target IK (saat mode IK aktif).
*   **Scroll Mouse**: Zoom in/out.

Selamat mengerjakan!
