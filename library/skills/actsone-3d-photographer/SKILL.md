---
name: actsone-3d-photographer
description: Dựng set chụp concept, ảnh lifestyle, key visual hoặc bộ ảnh sản phẩm BBIA và hince từ mẫu tham khảo. Làm Clay rồi render Blender, dùng Google Flow khi cần ảnh realistic và thêm bước đổi concept hoặc style khi được yêu cầu. Dùng để so màu, kiểm bao bì sau AI, làm sheet hoặc gallery duyệt các bước. Nếu chỉ sửa model gốc hoặc phối phòng OBS, dùng skill tương ứng.
---

# Chụp sản phẩm từ Blender đến Google Flow

Mỗi cảnh có một mã, một bản Blender chỉnh sửa được và một chuỗi ảnh có nguồn rõ. Làm tới **đúng bước được giao**. Nếu brief chỉ yêu cầu Blender hoặc cần duyệt trước, dừng ở preview phù hợp. Tự thử các góc và lặp preview nhẹ trong phạm vi task. “Tạm ngưng” là dừng mọi render. Chỉ xuất Blender chất lượng cao khi được yêu cầu.

## 01 · Đọc brief và chọn hướng

- Từ ảnh tham khảo, tách tỷ lệ khung, độ cao máy, đường dẫn mắt, sản phẩm chính, khoảng thở, tiền cảnh, mặt đỡ, ánh sáng và vật liệu. Ghi riêng điều cần giữ với điều có thể biến tấu. Không lấy nhãn, chữ quảng cáo hay watermark của mẫu vào set mới.
- Đối chiếu **brand, dòng, phiên bản, từng mã màu và số lượng** với `catalog.json` của kit, `Export/web/catalog.json` trong dự án hoặc `library/catalog.json` trên app. Xem Nukki đúng shade và mẫu thật. Đối với chiến dịch, đọc BOARD, guideline dòng và edition trong KV.ARCHIVE trước khi chọn màu nền, đạo cụ và lettering. Nếu thiếu dữ liệu quan trọng, nêu đúng chỗ thiếu. Không thay sản phẩm để lấp cảnh.
- Khi cần nhiều concept, làm mỗi phương án khác về bố cục, vật liệu và hướng sáng. Cho biết chi tiết sản phẩm nào dẫn tới ý tưởng ấy. Giữ nét riêng hai brand. Chẳng hạn cùng ý tưởng “nổi trong không khí”, BBIA Over Glaze có thể nghiêng trên mây quả đào, hince Raw Glow Gel Tint Chill Voyage có thể nổi trên bọt sóng cạnh vỏ sò. Chỉ dùng phương án hợp brief.
- Khóa mã như `B17_Bloom_Factory`, danh sách SKU, số bản lặp, khung đích và file tham chiếu. Chọn theo đầu ra, ví dụ 9:16 cho băng chuyền, 4:5 cho nhóm chai hoặc bục hoa, 3:4 cho chai trên bàn phản chiếu. Không ép tất cả ảnh mẫu về một tỷ lệ.

## 02 · Dựng set và Clay

1. Làm trong file job riêng, chia nhóm sản phẩm, bối cảnh, đèn. Append collection shade từ `.blend` theo catalog. Khi có cả bộ skill, dùng `scripts/product.py` của `actsone-3d-asset-production` để lấy đúng mẫu. Nếu dùng tay, chọn collection bắt đầu bằng mã đầy đủ và một khoảng trắng. Kiểm root `bcpp_shade_code`, scale 1 và các track NLA mute cho sản phẩm đóng. Không dùng GLB web thay model render.
2. Dàn bố cục bằng máy ảnh, khoảng cách và phối cảnh. Cảnh chai chính khổng lồ trước nhà xưởng dùng chai gần máy và băng chuyền xa. Giữ tỷ lệ vật lý giữa các chai. Với nhiều thỏi sắp xoáy, đổi độ sâu và góc xoay dọc một đường cong, chừa khoảng tách silhouette. Kiểm xuyên nhau, chân lơ lửng, giọt son dính sai điểm, bóng và nhãn bị che.
3. Chốt một camera cho từng cảnh. Dựng hình đúng cho sản phẩm. Decor có thể giản lược ở bước này nhưng cần đúng thể tích, tiếp xúc, hướng phản chiếu và độ che khuất. Đèn xiên tạo chiều sâu. Không tự thêm typography.
4. Render Clay thật trong Blender với một `material_override` trung tính, đèn trung tính, tắt DOF để đọc hình. Điểm xuất phát đã dùng là sRGB (226, 224, 220) chuyển linear, roughness 0,55. Giữ sản phẩm trong Clay chụp ảnh. Tắt các ảnh nền/compositor mang màu. Không khử bão hoà một ảnh đã render.
5. So Clay cạnh ảnh mẫu ở kích thước toàn khung rồi phóng lớn. Nếu cần duyệt bố cục, đưa đúng lựa chọn này trước. Lưu camera, frame, tỷ lệ, crop và mã cảnh để bước màu khớp. Khi thay hình học, làm mới cả Clay và render.

## 03 · Render 3D làm chuẩn

- Bỏ override đúng layer, khôi phục world, vật liệu, đèn và view transform đã duyệt của dòng. Giữ camera. Dùng Cycles preview nhẹ, key lớn, rim có kiểm soát, cờ tối tạo viền cho nhựa trong. Chỉ thêm DOF khi vẫn đọc được logo và mặt sản phẩm chính. Kiểm channel cháy sáng, bóng tiếp xúc, màu hắt vào nắp, khúc xạ đáy, phản xạ bạc giả và viền răng cưa.
- So từng SKU với Nukki. Kiểm **nắp, cổ, thân, đai logo, đáy trong, độ bóng, chữ dập và tem** riêng. Đừng biến đai nhựa trắng thành bạc do một highlight. Chai mở phải có đủ cổ, gạt, ngàm và cọ. Với cảnh Sun Garden cũ, kiểm các chi tiết `garden_closed_only` trước khi mở Raw Glow Gel Tint.
- Khi một bộ phận sai màu, so nguồn dòng → bản Append → đèn và color management → ảnh Flow. Ví dụ GLT_21 có nắp sRGB (228, 114, 147) và thân (228, 106, 143). Nắp nhạt dưới đèn mạnh cần kiểm lại rig trước. Giữ hiệu chỉnh phẳng của kho. Khi đối chiếu vùng màu, lấy trung vị vùng đặc, loại biên, nhãn và phản quang. Dùng crop riêng cho từng độ phân giải.
- Lưu PNG nguồn không có UI, sheet, viền, chữ phụ hay watermark. Tách file dùng cho Flow khỏi ảnh WebP nhẹ của gallery. Nếu Blender sai, sửa từ scene, không chuyển lỗi sang bước AI.

## 04 · Flow realistic khi brief cần

1. Dùng **Google Chrome với đúng profile công việc do chủ dự án chỉ định**. Tra hướng dẫn riêng của workspace trước. Kiểm cả danh tính profile Chrome và tài khoản đang hoạt động trong Flow. Nếu không xác minh được, không tự chuyển sang profile cá nhân. Không đưa tài khoản, cookie hay mã đăng nhập vào file bàn giao.
2. Tuân thủ cơ chế đăng nhập của công cụ đang dùng. Với tích hợp yêu cầu tạo project và đăng nhập mới, tạo project, mở đăng nhập, để người dùng tự đăng nhập và đóng cửa sổ rồi kiểm giao diện. Kiểm model hiện có, khổ, chất lượng, số ảnh mỗi lượt, credit và phạm vi cho phép trước khi gửi. Không suy giá từ job cũ. Chỉ gửi khi đã được phép dùng ảnh và chi phí tương ứng, kể cả khi công cụ đòi xác nhận riêng. Nếu bị chặn, giao phần Blender, PNG và prompt đã sẵn sàng, ghi đúng tình trạng.
3. Mỗi lượt dùng **PNG render của một cảnh** làm hình chính. Chỉ thêm Nukki đúng SKU nếu cần giữ màu hoặc chi tiết, nói rõ vai trò từng ảnh. Ảnh mood dùng định hướng. Chọn đúng tỷ lệ hoặc khổ gần nhất có kiểm crop. Nếu đang thử độ bám, làm một cảnh và kiểm trước khi nhân loạt.
4. Bắt đầu bằng prompt đơn giản. Ví dụ với cảnh ruy băng và trái cây, thay tên đạo cụ theo cảnh thực.

> Make this Blender render look like a real premium beauty photograph. Keep the camera, composition, count, placement and lighting direction. Make the ribbon, fruit and surface physically convincing with natural texture, contact shadows and reflections. Preserve the exact product silhouette, cap, shade, finish, clear base, logo and printed details. No added text or extra products.

5. Tải đúng ảnh kết quả, mở ảnh ở 100% và so với PNG, Nukki và mẫu. Kiểm tất cả bản lặp, chữ BBIA hoặc đủ năm chữ hince, nắp, thân, đáy, màu, vị trí và hướng đổ bóng. Nếu sai, quay lại PNG sạch, rút gọn yêu cầu, tăng ràng buộc đúng lỗi. Khi cần, giữ phần sản phẩm từ render qua matte phù hợp thay vì để AI vẽ lại chữ. Không dùng một ảnh lỗi làm nguồn kế tiếp. Dừng khi đạt hoặc chạm giới hạn đã duyệt. Ghi rõ phần đã compositing hoặc cân màu.

## 05 · Đổi style là bước riêng, tuỳ chọn

Dùng **bản realistic đã đạt** làm mốc, lưu nguyên bản đó. Khi cần thay hẳn concept, cho phép đổi không gian, mặt bàn, ánh sáng, đạo cụ và mood. Giữ hình, phiên bản, số lượng, màu và vật liệu sản phẩm. Chỉ thay pose hoặc bố cục khi brief cho phép. Với mùa lễ, tránh rải đồ trang trí sáo mòn. Thử nền vô cực với bóng có chủ đích hoặc thay đổi chiều sâu bằng các lớp kính.

> Restyle the environment as a contemporary winter gallery with frosted glass planes, a soft continuous backdrop and directional light. Replace the original props and rebuild coherent reflections and shadows. Keep the exact products, packaging geometry, cap and body colours, finish, labels and count. No new lettering or holiday stickers.

Nếu đổi góc làm lộ mặt chưa nhìn thấy, dựng lại bằng Blender để có thông tin thật. Không tạo bước style giả khi brief chỉ cần realistic.

## 06 · Kiểm tra và giao

Từ thư mục skill, dùng Python 3 và Pillow 10+ để làm sheet và biên nhận tại **thư mục mới**. Thay các đường dẫn bằng file thật. Có thể chạy chỉ với `--sku`, `--clay`, `--render` và `--out`. Lặp `--sku` và `--nukki` cùng thứ tự khi có nhiều mã. Thêm `--style` và `--style-id` khi có biến thể.

```bash
python3 scripts/proof.py --out review/B17 --sku GLT_21 --nukki bloom.png \
  --clay clay.png --render render.png --realistic selected.jpg --source-id "$MEDIA_ID"
```

- `--sample render:cap:x0,y0,x1,y1` và `--sample realistic:cap:x0,y0,x1,y1` đo vùng pixel đã chọn trên từng ảnh. Gốc trái trên, thứ tự trái, trên, phải, dưới. Dùng `nukki1` cho mẫu đầu tiên. Không sao chép tọa độ giữa các khổ hoặc giữa các job.
- Để kiểm lại lỗi nắp của **B17 Bloom Factory**, dùng đúng Nukki Watercolor 21 (231 × 640), bản Blender (576 × 1024) và ảnh realistic đã cân màu (1530 × 2720). Thêm `--sample nukki1:cap:89,27,141,94 --sample render:cap:270,285,306,321 --sample realistic:cap:717,747,813,862`. Cả ba vùng có trung vị sRGB (228, 114, 147). Kết quả này chỉ xác nhận vùng được chọn, cần xem cả các chai nhỏ trên băng chuyền.
- `proof.jpg` để đối chiếu. `proof.json` ghi kích thước, SHA-256, ID được cung cấp, cảnh báo và màu vùng đo. Công cụ không xác nhận đúng nhãn, đúng SKU hoặc tự duyệt. Giữ thêm provenance nội bộ về nguồn, đèn, crop, prompt, lần chỉnh và lựa chọn.
- Giao scene đã pack và mở thử lại, từng ảnh riêng và sheet hoặc gallery **mẫu → Clay → Blender → realistic → style nếu có**. Mỗi cảnh mỗi bước chỉ có một bản được chọn. Loại bản đã bị chê khỏi giao diện duyệt, giữ nguồn để quay lại. Ghi rõ trạng thái cần duyệt và phần chưa xác minh. Không tự đăng hay dùng ảnh concept làm chứng nhận màu.
