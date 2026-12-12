---
name: actsone-3d-live-studio
description: Thiết kế và phối phòng livestream ảo BBIA hoặc hince cho MC quay phông xanh. Chọn studio B1–B10 hoặc H1–H10, đối chiếu KV.ARCHIVE với shade Blender, dựng quầy và TV, phối màu theo chiến dịch, kiểm crop điện thoại và xuất BG/FG cho OBS. Dùng cả khi sửa phòng 360°, đổi KV hay tách lớp. Chụp ảnh concept riêng dùng actsone-3d-photographer.
---

# Thiết kế phòng livestream từ kho 3D

Mục tiêu là **MC lên hình rõ, khách nhận ra sản phẩm và chiến dịch trên điện thoại**. Chốt brand, dòng/edition, mã shade bán, hero, số MC và tư thế, KV được phép dùng, nội dung TV, khung phát và kích thước điện thoại cần thử. Tận dụng tài liệu đã cung cấp. Nếu chưa có ảnh MC, dùng silhouette đúng tư thế và ghi là mô phỏng.

## 01 · Ghép brief với KV và đúng SKU

1. Vào KV.ARCHIVE của bộ Actsone. Nếu làm offline, dùng thư mục `brands/<brand>` của gói KV, hoặc `apps/kv-guideline-hub/public/brands/<brand>` trong repo app. Trên web, đi từ gốc KV.ARCHIVE vào `brands.json` rồi `brands/<brand>/index.json`. Full kit 3D chứa phòng và sản phẩm, KV lấy riêng. Thiếu KV thì vẫn có thể làm Clay, đánh dấu chờ xác minh phần phối.
2. Đọc `START_HERE.md`, tìm đúng `unit` trong `index.json` theo dòng, shade và edition. Kiểm bằng mắt `BOARD.webp` của dòng và collection. Đọc `brand/BRAND.md`, `FORMATS.md`, `LINE.md` của dòng gốc rồi biến thể, sau đó `COLLECTION.md`. Luật collection ưu tiên trên dòng, dòng trên brand. Quy tắc chữ thắng template minh hoạ. Bám `data.json`, lettering, element, logo và file gốc được duyệt. Không gõ lại logo bằng font gần giống.
3. Ghi bảng đối chiếu **tên SKU trên brief | mã 3D | unit KV và shade | vai trò | vị trí**. Mã 3D khác mã KV, ví dụ `GLT` ứng với `gt`, `RGGT` ứng với `rgt`. Không chọn theo số trần. Trong Chill Voyage, `RB_08` và `RB_09` có vỏ phiên bản riêng dù cũng ghi TP001/TP005 như `RB_02` và `RB_06`.
4. Với bản KV trên đĩa, chạy Python 3.9+ từ thư mục skill. `CAT` là file `catalog.json` của full kit hoặc bản web, `KV` là thư mục chứa các brand. Đọc danh sách `open` và xử lý mọi `review`. Script chỉ đối chiếu dữ liệu, không quyết định quyền dùng hay trạng thái duyệt.

```bash
python3 scripts/kv.py "$CAT" "$KV/bbia" ed_watercolor GLT_21 DC_12 LEP_05
python3 scripts/kv.py "$CAT" "$KV/hince" rgt_26ss_chill_voyage RGGT_R037 MDG_09 RB_08
```

## 02 · Chọn một phòng có lý do

Tìm `studios[]` theo đúng `brand + id` trong catalog. Bản tải nằm ở `Studio/<Brand>/` trong full kit. Trong dự án, dùng `Studio/Edition/Blender/<ID>.blend` để lấy phòng trống đã hoàn thiện. Mở **bản làm việc riêng** và giữ nguyên bản đã duyệt. GLB clay dùng để xoay kiểm kiến trúc. Nếu muốn khôi phục đúng một demo cũ, đọc bàn giao Edition và tạo nhánh từ bản theo chủ đề, tránh dựng lại đè bản đã sửa tay.

| Màn hình trong cảnh | BBIA | hince |
|---|---|---|
| Dọc 4:5 trái | B2 Cloud Nine, B5 Paper Bloom, B8 Lucky Catch | H1 Tide House, H3 Silk Salon, H6 Hanok Dawn, H10 Grand Suite |
| Dọc 4:5 phải | B1 Cherry Press, B3 Peach Club, B7 Pool Club, B10 Ribbon Room | H2 Olive Court, H4 Night Library, H7 Dune House, H9 Atelier 9 |
| Ngang 16:9 phía trên | B4 Pulse Stage, B6 Vinyl Pop, B9 Color Lab | H5 Lightwell, H8 Ice Gallery |

- Muốn thử nhiều phòng, thay kiến trúc, hướng nhìn, chiều sâu, cách treo TV và cấu trúc quầy. Giữ khoảng trống cho MC, tay và thao tác demo. Tránh phòng hộp kín, TV mặc định ở giữa, dán ô KV vuông lên mặt bàn và lặp một thiết kế cho hai brand.
- Phân biệt **mã phòng, mã chiến dịch và mã shoot**. Trong Edition, `months.json` có 5 phối mẫu mỗi brand. `B1` trong dữ liệu KV có thể là chủ đề 01, không buộc dùng phòng B1. Số tháng demo không phải lịch bán. Ghi riêng cả room và unit trong tên file.

## 03 · Clay → Render 3D → KV

1. **Clay.** Mở scene `Clay`, một override ngà mờ sRGB (226, 224, 220), roughness 0,55, đèn trung tính riêng. Kiểm kiến trúc, quầy trống, chữ nổi và khung TV. Không đưa sản phẩm, tray chiến dịch, poster hoặc texture vào bản thô chuẩn. Render từ hình học. Lưu preview trước khi trang trí vì hai scene dùng chung camera và một số collection.
2. **Kiểm 360°.** Xoay trước/sau, trên cao, hai bên và cận. Mở lại phần vỏ ẩn trong Outliner khi cần. Kiểm nẹp trái/phải đều và có điểm kết, vòm không đảo normal, đồ treo có neo, cầu thang chạm sàn và có chiếu nghỉ, cột không xuyên bậc, chân bàn không nổi. Loại mặt trùng gây sọc/nhấp nháy ở mặt quầy và tường. Phân biệt lỗi geometry với bóng khi đổi đèn. Nếu giao GLB, kiểm bản đã xuất xoay được toàn phòng.
3. **Render 3D.** Chọn scene mang tên phòng, layer `Beauty`. Giữ camera để so bước. Quầy và sản phẩm đặt dưới `02   •   COUNTER`, đồ trang trí sau MC đặt dưới `01   •   ROOM`. Tránh để SKU ở scene root vì có thể lọt sang cả hai lớp. Append đúng collection từ file dòng, giữ scale 1, tính theo mét, kiểm đáy chạm khay, khoảng hở, nhãn và trục nhìn. Xếp hero trước, nhóm shade theo trật tự KV. Đồ lặp dùng instance. Với `scripts/product.py` của skill asset, truyền `parent=` collection đích trong scene. Đừng đổi vật liệu sản phẩm theo màu set.
4. **KV.** Trích màu chính, nền phụ, điểm nhấn và màu đèn. Phối vật liệu tường, quầy, khay, đạo cụ, ánh sáng và tác phẩm trên TV thành một set. Đọc trên khung nhỏ. Chọn màu chữ logo tường và bàn **độc lập** theo nền thật, kể cả emission. Đổi tông không được làm mất độ nhám, kính, nổi khối hoặc cháy nắp son. Nếu thêm collection mới, mở lại Clay và loại đồ mới ở layer Clay để giữ phòng trống.
5. **Đối chiếu.** Ví dụ B5 Watercolor, thử giấy ngà và nét loang nhẹ, nhóm 20/11/04 tông ấm bên trái, 21/12/05 lạnh bên phải theo board. Apple Edition từng dùng kem trên xanh lá và đỏ táo trên nền sáng. Với hince Chill Voyage, thử H1 hướng biển, ánh sáng xuyên vật liệu và chi tiết tiết chế. Đây là gợi ý theo từng campaign, đối chiếu lại guideline trước khi dùng.

Ví dụ đưa một hero vào quầy trong bản sao H1. `kit` là đường dẫn gốc của full kit đã giải nén, `xyz` là vị trí tâm đáy tính theo mét đã đo trên khay trong scene. Chọn scene màu trước. Khi tách Clay, loại collection mới trên đúng view layer. Nếu đặt `hide_render=True` cho collection dùng chung, sản phẩm cũng biến mất ở Beauty.

```python
from pathlib import Path
import bpy, runpy
asset = runpy.run_path(str(Path(kit) / "skills/actsone-3d-asset-production/scripts/product.py"))
counter = bpy.context.scene.collection.children["02   •   COUNTER"]
hero, shade = asset["append_product"](kit, "RGGT_R037", xyz, parent=counter)
clay = bpy.data.scenes["Clay"].view_layers[0]
clay.layer_collection.children[counter.name].children[shade.name].exclude = True
clay.update()
```

## 04 · Ghép OBS và kiểm crop thật

- Với file studio nguyên bản, chạy lệnh dưới trước và sau sửa trên **bản làm việc đã lưu**. Thay mã và đường dẫn. Script chỉ đọc, kiểm camera, layer, khung TV theo tọa độ từ góc trái trên, liên kết ngoài và scale SKU nhận diện được. Nhãn vật liệu TV có thể ghi 4x5 cả khi TV thực tế là 16:9. Đọc `TV_aspect`. Preview 50% cần nhân tọa độ với 0,5. Với TV xoay nghiêng, dùng bốn góc chiếu thực để ghép.
  
```bash
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/check_room.py -- H2 "$ROOM"
```

- Kiểm `detected_products` với bảng SKU và vị trí. Sửa khi sản phẩm lọt vào Clay, sai lớp hoặc sai tỷ lệ. Đối với bản giao độc lập, `links` và `unpacked_paths` phải bằng 0. `append_references` chỉ đếm dấu vết nguồn do Blender ghi sau Append. Chạy thêm **File → External Data → Report Missing Files** sau khi mở lại. Script không thay thế kiểm hình, đặc biệt khi các sản phẩm nằm trong nhóm instance lồng nhau.
- `Beauty` là ảnh ghép kiểm. Render riêng `OBS • Room` thành BG, `OBS • Counter` thành FG PNG RGBA, cùng camera, khung, % và frame. File tải bật `use_single_layer` nên chọn đúng layer để render từng lượt hoặc cấu hình rõ output theo layer. BG loại quầy. FG giữ ánh sáng hắt từ phòng qua `indirect_only`. Kiểm alpha trên nền caro và nền tương phản, không bake MC thử hay UI lên sóng.
- **TV thay trực tiếp** dùng `holdout` tại `TV  /  image only` của lớp Room. Xếp từ dưới lên **video/KV → BG có lỗ TV → MC đã key → FG**. **TV tĩnh** thay ảnh tại node `Artwork`, tắt holdout, pack KV và render lại BG. Nếu chèn video lên BG kín, clip đúng mặt TV trước lớp MC. Test viền sáng, lọt nền và mép khung màn.
- Ghép canvas 9:16 trước, crop từ tâm **toàn bộ tổ hợp** theo kích thước máy, rồi mới giả lập bình luận, thẻ hàng, voucher và nút. Với 1080 × 1920, màn 9:19.5 cắt khoảng 97 px mỗi bên, 9:20 cắt 108 px. Kiểm thêm đúng máy yêu cầu qua `showcase/#live/overlay`. Không kéo lệch từng lớp để bù. Dời chi tiết trong scene nếu logo, TV, mặt, tay hoặc hero bị che.

## 05 · Giao cho team quay

Tự render preview nhẹ trong phạm vi task, dừng cả preview khi nghe “tạm ngưng”. Chỉ xuất chất lượng cao khi được yêu cầu. Giao **.blend chỉnh sửa được + ảnh Clay, Beauty, phối KV + BG/FG + ảnh ghép thử MC có và không có giao diện** theo brief. Ghi room, SKU, đường dẫn KV, trạng thái duyệt, kích thước, TV, thứ tự lớp và ngoại lệ. Mở lại file để kiểm texture packed và không phụ thuộc máy dựng. Tách demo khỏi file phát thật. Không tự phát sóng hay đăng tải.
