---
name: actsone-3d-asset-production
description: Dựng mới, sửa hoặc chuẩn hoá model sản phẩm BBIA và hince trong Blender. Dùng khi cần khớp hình, vật liệu, màu theo Nukki, tem và logo, bản lề, nắp, đầu cọ, pivot, NLA, GLB, hoặc lấy đúng shade từ kho để làm packshot hay motion. Phối phòng live theo KV dùng actsone-3d-live-studio. Chụp concept và hậu kỳ Flow dùng actsone-3d-photographer.
---

# Dựng và dùng asset sản phẩm

Phân biệt ngay **sửa sản phẩm gốc** và **đưa sản phẩm vào job**. Với job, làm trên scene riêng. Với yêu cầu sửa nguồn, xác định lỗi ở file gốc, bản đã Append, ánh sáng hay hình sau xử lý trước khi động đến kho.

## 01 · Xác định sản phẩm

- Trong dự án Blender, mở `Assets/README.md` và tra `Export/web/catalog.json`. Bản full kit có `catalog.json` ở ngay cạnh `blender_assets.cats.txt`. Trên web tra `library/catalog.json` theo đường dẫn tương đối từ gốc app 3D.LIBRARY. Bản chỉ tải skill chưa có model.
- Khoá **brand + dòng + phiên bản + mã shade**. Giữ mã dạng chuỗi, kể cả tiền tố và số 0. `NBT_011` là Blow bản full, `NBTM_011` không có trong bộ hiện tại. `NGC_21` và `NGC_21H` khác bản. Nếu brief dùng tên Hàn, so `ko` và `name`. Thiếu hoặc trùng thì nêu ứng viên và hỏi đúng điểm còn thiếu. Không sơn lại shade gần nhất.
- Đối chiếu mẫu thật nhiều góc cho dáng, lòng nắp, độ dày, cơ cấu và bề mặt. Dùng catalog chính hãng cho tên, mã và số đo. Kích thước suy từ tỷ lệ ảnh phải ghi **ước lượng**. Nukki chính thức trên nền trắng là chuẩn màu. Thumbnail/GLB đủ để nhận dạng nhanh, không thay ảnh màu gốc.

Kiểm SKU bằng Python 3 từ thư mục chứa `SKILL.md`, truyền thư mục gốc full kit hoặc dự án. Lệnh chỉ đọc, trả về file Blender, kích thước đóng W × D × H theo mm và clip.

```bash
python3 scripts/product.py "$ROOT" GLT_21 LVT_V05
```

## 02 · Dựng mới hoặc sửa dòng gốc

1. Đọc quy tắc dự án, header script dựng dòng và bảng hiệu chỉnh. Dùng nguồn `<Line>/build_*.py` hoặc script chung tương ứng. Bộ kit chỉ có thành phẩm editable. Nếu thiếu project build, dựng trên bản làm việc riêng và nêu rõ phần chưa cập nhật vào nguồn.
2. Với dòng mới, dựng **một shade mẫu**. So hình chính diện, nghiêng, sau, đáy, đóng và mở. Canh silhouette bằng chồng ảnh cùng tiêu cự, kiểm tỷ lệ giữa từng phần, không ép theo ảnh quảng cáo ghép. Duyệt hình rồi duyệt vật liệu mẫu trước khi nhân shade. Giữ các duyệt còn hiệu lực khi sửa cục bộ.
3. Mô hình hoá thành vỏ và lòng trong, khe ráp, wiper, lỗ thông và chân đế. Kiểm cạnh bo, normals, mặt đồng phẳng nhấp nháy, xuyên mesh và tiếp xúc ở đầu, giữa, cuối hành trình. Lỗ phải có lòng. Tem sau không lộ qua mặt trước nếu mẫu thật không có. Loại vết xước, vết son, sticker tester.
4. Dùng outline logo chính thức, kiểm cả khoảng âm và chiều đọc. BBIA viết hoa, hince không chân. Phân biệt in, dập, nhựa trong, nhám và foil theo mẫu. Một điểm phản sáng chưa chứng minh bề mặt mạ bạc.
5. Giữ **một file .blend mỗi dòng**, tất cả shade trong lưới không chồng. Dùng chung mesh khi hình học giống nhau. Mỗi shade có collection asset, root Empty ở tâm đáy Z=0 với `instance_offset` bằng vị trí root và metadata `bcpp_*`. Mỗi bộ phận thuộc đúng một collection. Giữ UUID, mã và vocabulary của kho. Scene dùng mét, hiển thị mm. Top level chỉ dòng sản phẩm và `Preview`, một `CAM_Preview` và `Light_Preview`.
6. Trong project nguồn, build bằng tham số của dòng (`--no-render` khi hỗ trợ), rồi `make_library.py` theo đúng chế độ một file hoặc `PER_SHADE`. Chuẩn hoá bằng quy trình có sẵn. Không tự ghi manifest hay catalog UUID. Chạy `check_library.py` cho tất cả dòng bị ảnh hưởng, xử lý tới 0 lỗi. Sau đó `export_web.py` và `render_previews.py` cho dòng đổi hình/vật liệu, đồng bộ app bằng `npm run sync` nếu thuộc phạm vi. Chỉ xuất spin đủ bộ hoặc publish khi được yêu cầu.

Ví dụ kiểm file đã gom trong dự án nguồn, từ thư mục gốc. Thay `blender` bằng executable trên máy.

```bash
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P check_library.py -- "$PWD/Assets/BBIA/BBIA Glow Tint.blend"
```

## 03 · Lấy asset, bố trí và tạo chuyển động

Dùng Asset Browser hoặc **Append** collection của shade vào file job. Ví dụ collection thật `LVT_V05 Extra Force`, root `LVT_V05_Extra_Force`. Chỉ Link khi chấp nhận phụ thuộc nguồn. Khi giao độc lập, localize, pack và mở lại để thử. Đừng import cả dòng, camera preview hoặc ghi đè file kho.

Trong Python của Blender, cung cấp `skill_dir` và `root_dir` là thư mục skill và gốc thư viện. Hàm kiểm tên, metadata, tỷ lệ, đưa đáy vào vị trí theo mét và trả về root cùng collection. Không tự lưu file.

```python
from pathlib import Path
import runpy
product = runpy.run_path(str(Path(skill_dir) / "scripts/product.py"))
root, shade = product["append_product"](root_dir, "GLT_21", (0, 0, 0))
```

- Đặt root tại mặt đỡ thật, giữ scale 1. Đổi khoảng cách tới máy để thay độ lớn biểu kiến. Dùng `bcpp_size_mm` chia 1000 để tính khoảng cách. Với vật lặp, instance cùng collection, kiểm offset và tránh render trùng bản nguồn. Nếu thay vị trí root, cập nhật offset tương ứng.
- Clip có sẵn là track NLA mute trên Empty `<PFX>_<CODE>_<Group>_Pivot`. Bật đúng track, ví dụ `Cap_Open`, `Lid_Open`, `Puff_Lift`. Dời/giãn strip để đổi timing. Nếu Python unmute mà chưa chạy, dựng lại depsgraph hoặc mở lại **file job**. Clip thiếu thì animate pivot và báo. Xoay toàn sản phẩm ở root, không key riêng các mảnh cùng cụm.
- Với GLB web, kiểm Draco, trục Y-up, mét, gốc đáy, trạng thái đóng và các clip chạy hai chiều. So bằng Blender gốc khi cần kiểm lông cọ, nhũ, chiết suất và vân nổi đã bị giản lược.

## 04 · Tìm nguyên nhân lệch màu

1. So lần lượt **ảnh Nukki → nguồn dòng → bản Append → render → hậu kỳ** ở cùng vùng và cùng không gian sRGB. Tách nắp, ruột, vỏ và đáy trong, né logo, biên và highlight. Ghi trung vị từng kênh và sai số. Khi hiệu chỉnh bảng shade, nhắm lệch tối đa 2 mức mỗi kênh nếu khả thi, ghi rõ phần vượt. Không áp ngưỡng này cho mọi pixel dưới đèn sáng tạo.
2. Xem view transform, exposure, cân bằng trắng, vật phản xạ và ánh sáng hắt. Với Cycles và nhiều lớp trong suốt, thử transmission ≥ 8, tổng bounce ≥ 12. So lại dưới nguồn sáng trung tính. Nếu chỉ file Append cũ sai, nhập lại từ bản đúng. Nếu chỉ ảnh job lệch, chỉnh đèn hoặc mask của job.
3. **Glow Tint 21 Bloom** từng bị nắp hồng phấn dưới đèn mạnh. Bảng `LastVelvetTint/bbia_tint_shades.json` ghi nắp sRGB (228, 114, 147), thân (228, 106, 143). Trên đúng Nukki Watercolor 21 kích thước 231 × 640, so trung vị vùng nắp `89,27,141,94` và thân `82,336,148,443` theo thứ tự trái, trên, phải, dưới từ góc trái trên. Không bê vùng đo sang bản resize hoặc ảnh khác góc.
4. Giữ luật `fit="flat"` của Glow Tint, chuyển sRGB sang linear đúng một lần. Không refit bằng công cụ calibrate chung để bù một setup. Các giá trị trên chỉ dành cho 21 Bloom. Với 22 Blush, `nukki_cap` đang trống, nắp là **ước lượng** theo chênh lệch nắp và thân của dòng. Không báo đã đo từ ảnh thực.

## 05 · Bàn giao

Tự render preview nhẹ sau mỗi lần sửa, được chạy theo loạt trong phạm vi job. Chỉ render chất lượng cao khi có yêu cầu. Khi nhận “tạm ngưng”, dừng cả preview. Giao sheet **ảnh thật | Nukki | 3D** và cận cảnh lỗi đã sửa. Mở lại file độc lập để kiểm kết cấu, texture/font packed, scale, pivot, clip, không liên kết ngoài và không thiếu ảnh. Báo mã, nguồn, số mẫu, kết quả kiểm, phần ước lượng và trạng thái duyệt thực tế.
