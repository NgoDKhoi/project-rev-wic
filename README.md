# LASense 5th — REV WIC 2026 (Round 1 Reproducible Simulation)

**LASense 5th**: *Lớp Giám sát Không phận Đô thị Tầm thấp Đa trạm Ứng dụng 5G ISAC (30–300 m, thí điểm tại SHTP)* — **Đội UnITEd** (Trường ĐH Công nghệ Kỹ thuật TP.HCM & Trường ĐH Công nghệ Thông tin – ĐHQG TP.HCM, Nhóm 3 — Đô thị & Giao thông thông minh).

- **Giá trị đề xuất**: Tận dụng sóng 5G công cộng băng thông 100 MHz sẵn có và cụm 3 hộp thu thụ động hướng trời (`RX-only`, không thêm nguồn phát, không sửa trạm gốc, không giải mã dữ liệu thuê bao) để sàng lọc và cảnh báo sớm UAV xâm nhập trái phép (*Dark Drone*).
- **Mục đích kho mã công khai này**: Cung cấp mã nguồn mô phỏng Python kiểm chứng vật lý Vòng 1 tái lập 100% (`seed=2026`, không phát sóng RF trái phép) phục vụ Hội đồng Giám khảo **REV WIC 2026**.

## Hướng dẫn chạy mô phỏng

Yêu cầu: Python 3.x, `numpy`, `matplotlib` (không cần `scipy`, không cần GPU).

```bash
python round1/LASense_r1_sim.py
```

Khi chạy, script tự động kiểm chứng toàn bộ số liệu vật lý và xuất 2 biểu đồ 300 DPI vào thư mục `round1/figures/`:
- `fig1_range_doppler_ecab.png` — Bản đồ Range–Doppler trước/sau triệt nhiễu `ECA-B` + `2D CA-CFAR`
- `fig2_bistatic_link_budget.png` — Link Budget `n78`/`n41` & độ phân giải Bistatic `ΔR_bi(β)`

### Kết quả kiểm chứng chính (`seed = 2026`)
- **Tái tạo chòm sao 16-QAM mức ký hiệu (không giải mã thuê bao)**: `SER = 0.000000`
- **Triệt nhiễu sóng trực tiếp DSI & 4 tòa nhà tĩnh (`ECA-B`)**: **`-60,6 dB`** *(n78 3,75 GHz, 100 MHz, TDD 4:1 gồm 32/40 khe DL, tích hợp 20 ms)*
- **Phát hiện `2D CA-CFAR` (`Pfa = 10⁻⁴`)**:
  - `UAV SHTP`: **`165 m`**, **`-8,1 m/s`**, **`SNR = 22,6 dB`**
  - `Dark Drone`: **`300 m`**, **`+12,5 m/s`**, **`SNR = 16,6 dB`**
- **Link Budget Bistatic (`Gr = 16 dBi`, dự phòng đô thị `12 dB`)**:
  - `n78 (3,75 GHz)` GĐ1: **`0,76–0,88 km`** *(thân `0,01 m²`)* | Cánh quạt: **`436 m`**
  - `n41 (2,55 GHz)` GĐ1: **`0,93–1,07 km`** *(thân `0,01 m²`)* | Cánh quạt: **`529 m`**
  - Độ phân giải `5G 100 MHz`: **`1,50–3,00 m`** (`0–120°`), vùng mù **`170°`** giãn **`17,21 m`** → cơ sở dùng cụm 3 hộp thu đa góc.
