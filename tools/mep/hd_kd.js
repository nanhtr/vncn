// Dự thảo HĐ thi công hệ thống cơ điện VNCN E&C – KD Việt Nam
const fs = require('fs');
const { d, runs, P, C, cell, grid, NOB } = require('./lib');
const { Document, Packer, Paragraph, TextRun, AlignmentType, LevelFormat, Table, TableRow,
  WidthType, Footer, PageNumber, TabStopType, LevelSuffix } = d;

const SO = '……/2026/HĐXD/VNCNEC-KD';
const TEN_GOI = 'Cung cấp vật tư, thiết bị, thi công lắp đặt, chạy thử và hoàn thành hệ thống cơ điện (MEP) – PCCC cho khối nhà ở xã hội CT1.2 và CT2 (CT2.1, CT2.2, CT2.3)';
const DU_AN = 'Xây dựng nhà ở cho lực lượng vũ trang Công an nhân dân tại ô đất C3-ODK3 và C3-ODK4 thuộc phân khu đô thị H2-4, phường Yên Sở, thành phố Hà Nội';

// ---------- CONTENT ----------
// D: Điều | K: khoản | a: điểm | i: tiết | - : gạch dưới khoản | -- : gạch dưới điểm | p: đoạn dưới khoản | pa: đoạn dưới điểm
const B = [
['D','GIẢI THÍCH TỪ NGỮ'],
['K','**Chủ đầu tư**: Liên danh Công ty CP Đầu tư Tài chính và An ninh Công nghệ IFT và Công ty TNHH Phát triển Tiền Phong.'],
['K','**Bên A**: Công ty CP Đầu tư Xây dựng và Kỹ thuật VNCN E&C, thành viên Liên danh tổng thầu thực hiện Hợp đồng thầu chính.'],
['K','**Bên B**: Công ty Cổ phần Xây dựng & Kỹ thuật KD Việt Nam.'],
['K','**Dự án**: Dự án ' + DU_AN + ' (Dự án NOXH Yên Sở).'],
['K','**Công trình**: khối nhà ở xã hội CT1.2 (02 tầng hầm, 21 tầng nổi, 311 căn hộ) và khối nhà ở xã hội CT2 gồm CT2.1, CT2.2, CT2.3 (02 tầng hầm, 21 tầng nổi, 939 căn hộ) cùng hạ tầng kỹ thuật ngoài nhà thuộc phạm vi Hợp đồng.'],
['K','**Hợp đồng thầu chính**: Hợp đồng tổng thầu thi công xây dựng số 01/2026/HĐTTXL/LDIFT-TP & LD VNCNEC-VH ngày 16/7/2026 giữa Chủ đầu tư và Liên danh tổng thầu, kể cả các phụ lục.'],
['K','**Hồ sơ thiết kế**: hồ sơ thiết kế kỹ thuật phần cơ điện do Công ty CP Tư vấn Đầu tư và Thiết kế Xây dựng Việt Nam (CDC) lập (danh mục tại Phụ lục B), hồ sơ thiết kế phòng cháy chữa cháy được thẩm duyệt và hồ sơ thiết kế bản vẽ thi công được phê duyệt, kể cả các sửa đổi, bổ sung.'],
['K','**Bản vẽ triển khai**: bản vẽ do Bên B lập trên cơ sở Hồ sơ thiết kế, thể hiện chi tiết lắp đặt và phối hợp giao diện giữa các hệ thống với kết cấu, kiến trúc, hoàn thiện; chỉ được dùng để thi công sau khi được Bên A, Tư vấn giám sát phê duyệt.'],
['K','**Chạy thử**: các công tác kiểm tra, thử nghiệm, chạy thử đơn động, liên động, có tải và hiệu chỉnh để chứng minh từng hệ thống và toàn bộ Hệ thống cơ điện đạt thông số thiết kế.'],
['K','**Hệ thống cơ điện**: toàn bộ các hệ thống nêu tại khoản 3.1.'],
['K','**Nhà thầu khác**: nhà thầu do Chủ đầu tư hoặc Bên A lựa chọn để thực hiện công việc ngoài phạm vi Hợp đồng trên Công trường (kết cấu, hoàn thiện, nhôm kính, cảnh quan…).'],
['K','**Công trường**: địa điểm thi công Công trình và các khu vực khác do Bên A chỉ định.'],
['K','**Ngày**: ngày dương lịch; **ngày làm việc**: ngày dương lịch trừ thứ Bảy, Chủ nhật và ngày nghỉ lễ, Tết theo quy định.'],
['K','Từ ngữ khác chưa giải thích tại Điều này được hiểu theo Hợp đồng thầu chính và pháp luật về xây dựng.'],

['D','HỒ SƠ HỢP ĐỒNG VÀ THỨ TỰ ƯU TIÊN'],
['K','Hồ sơ Hợp đồng gồm các tài liệu sau, theo thứ tự ưu tiên giảm dần:'],
['a','Phụ lục sửa đổi, bổ sung Hợp đồng ký sau ngày ký Hợp đồng;'],
['a','Hợp đồng này;'],
['a','Các Phụ lục A, B, C, D, E, F kèm theo Hợp đồng;'],
['a','Hồ sơ thiết kế, chỉ dẫn kỹ thuật;'],
['a','Báo giá của Bên B ngày [……] được Bên A chấp thuận, chỉ đối với phần không trái với Hợp đồng;'],
['a','Các tài liệu khác có liên quan.'],
['K','Trường hợp các tài liệu mâu thuẫn, áp dụng tài liệu có thứ tự ưu tiên cao hơn; riêng yêu cầu về chất lượng, kỹ thuật, an toàn và phòng cháy chữa cháy áp dụng yêu cầu cao hơn. Văn bản giải thích của Bên A là căn cứ thực hiện và không làm phát sinh chi phí.'],
['K','Trong phạm vi công việc của Hợp đồng, Bên B chịu các nghĩa vụ mà Bên A phải chịu với Chủ đầu tư theo Hợp đồng thầu chính (nguyên tắc back to back). Bên B xác nhận đã nhận, nghiên cứu các nội dung liên quan của Hợp đồng thầu chính do Bên A cung cấp.'],

['D','PHẠM VI CÔNG VIỆC'],
['K','Bên A giao và Bên B nhận cung cấp vật tư, thiết bị; thi công lắp đặt; thí nghiệm, Chạy thử; nghiệm thu, bàn giao, hướng dẫn vận hành và bảo hành các hệ thống sau cho Công trình:'],
['a','Hệ thống điện: trạm biến áp, máy phát điện dự phòng, tủ điện, thanh dẫn (busway), cáp, thang máng cáp, chiếu sáng, ổ cắm, điện căn hộ, chống sét, nối đất, điện cấp cho hệ thống điều hòa, thông gió;'],
['a','Hệ thống điện nhẹ;'],
['a','Hệ thống cấp thoát nước;'],
['a','Hệ thống điều hòa không khí, thông gió;'],
['a','Hệ thống tăng áp, hút khói;'],
['a','Vật tư chống cháy lan;'],
['a','Hệ thống phòng cháy chữa cháy (PCCC);'],
['a','Thang máy;'],
['a','Thẻ từ thang máy, camera thang máy;'],
['a','Chiếu sáng ngoài nhà;'],
['a','Trạm xử lý nước thải.'],
['p','Khối lượng và giá trị chi tiết theo Phụ lục A; phân chia trách nhiệm theo Phụ lục C.'],
['K','Phạm vi công việc của Bên B bao gồm toàn bộ công việc để Hệ thống cơ điện hoàn chỉnh, vận hành an toàn, đúng thông số thiết kế và được cơ quan nhà nước có thẩm quyền chấp thuận kết quả nghiệm thu, gồm:'],
['a','Khảo sát hiện trường, nghiên cứu Hồ sơ thiết kế; phát hiện và thông báo bằng văn bản cho Bên A các sai sót, thiếu sót của thiết kế trước khi thi công;'],
['a','Lập Bản vẽ triển khai, bản vẽ phối hợp tổng hợp kỹ thuật, biện pháp thi công, tiến độ chi tiết và kế hoạch trình duyệt vật tư, thiết bị;'],
['a','Cung cấp toàn bộ vật tư chính, vật tư phụ, thiết bị, phụ kiện, giá đỡ, vật liệu tiêu hao, nhân công, máy và dụng cụ thi công; vận chuyển, bốc xếp, nâng hạ đến vị trí lắp đặt, lưu kho, bảo quản;'],
['a','Cung cấp, lắp đặt ống chờ, ống lồng (sleeve), hộp chờ, chi tiết chôn sẵn, ống luồn và dây tiếp địa trong kết cấu, tường xây theo tiến độ thi công của Nhà thầu khác;'],
['a','Khoan, cắt, đục, chèn bịt, chống thấm và chống cháy lan tại các lỗ xuyên do công việc của Bên B; hoàn trả các bề mặt bị hư hỏng;'],
['a','Thí nghiệm, thử áp, đo kiểm, Chạy thử; kiểm định thiết bị có yêu cầu nghiêm ngặt về an toàn lao động (thang máy, bình chịu áp lực…) theo quy định;'],
['a','Lập hồ sơ, thực hiện thủ tục và phối hợp nghiệm thu với cơ quan Cảnh sát phòng cháy, chữa cháy và cứu nạn, cứu hộ, đơn vị điện lực, cấp nước, thoát nước, viễn thông; đóng điện, đấu nối chính thức. Phí, lệ phí và chi phí đấu nối do đơn vị cung cấp dịch vụ thu: [Bên … chịu];'],
['a','Lập hồ sơ quản lý chất lượng, bản vẽ hoàn công, tài liệu hướng dẫn vận hành, bảo trì; đào tạo, chuyển giao vận hành cho Chủ đầu tư và đơn vị quản lý vận hành;'],
['a','Cung cấp phụ tùng thay thế, dụng cụ chuyên dùng theo Hồ sơ thiết kế và khuyến cáo của nhà sản xuất [danh mục, thời gian cung cấp: ……];'],
['a','Công tác chuẩn bị phục vụ công việc của Bên B: văn phòng hiện trường, kho, lán trại, điện nước thi công từ điểm đấu nối do Bên A chỉ định, giàn giáo, biện pháp an toàn; thu dọn, vận chuyển phế thải đến nơi đổ thải hợp pháp;'],
['a','Bảo hành theo Điều 11 và các công việc khác theo Phụ lục C.'],
['p','Công việc không thể hiện trong Hồ sơ thiết kế hoặc Phụ lục A nhưng cần thiết theo khoản này thuộc phạm vi của Bên B và đã bao gồm trong giá Hợp đồng, trừ trường hợp thay đổi thiết kế theo Điều 10.'],
['K','Bên A cung cấp hồ sơ thiết kế bản vẽ thi công theo tiến độ. Trong vòng [07] ngày kể từ ngày nhận, Bên B phải rà soát và thông báo bằng văn bản các sai sót, thiếu sót, xung đột; quá thời hạn này, Bên B chịu trách nhiệm đối với sai sót mà nhà thầu có kinh nghiệm phải phát hiện được.'],
['K','Bên B phối hợp với Nhà thầu khác và tuân thủ sự điều phối của Bên A. Trường hợp thiếu, sai vị trí chờ do lỗi của Bên B, Bên B chịu toàn bộ chi phí đục phá, sửa chữa, hoàn trả và thiệt hại về tiến độ. Chậm trễ của Nhà thầu khác chỉ là căn cứ để Bên A xem xét gia hạn theo khoản 5.4; Bên B không được yêu cầu bồi thường chi phí dừng chờ.'],

['D','CHẤT LƯỢNG, VẬT TƯ, THIẾT BỊ VÀ NGHIỆM THU'],
['K','Bên B thi công đúng Hồ sơ thiết kế, chỉ dẫn kỹ thuật, quy chuẩn, tiêu chuẩn áp dụng và quy định về phòng cháy chữa cháy. Vật tư, thiết bị phải mới 100%, chưa qua sử dụng, sản xuất từ năm [……] trở về sau, đúng xuất xứ, thương hiệu, thông số tại Phụ lục D.'],
['K','Trình duyệt vật tư, thiết bị', 'title'],
['a','Tối thiểu [……] ngày trước khi đặt hàng, Bên B trình mẫu, catalogue, thông số kỹ thuật, bản tính chọn thiết bị và tài liệu xuất xứ để Bên A, Tư vấn giám sát, Chủ đầu tư phê duyệt;'],
['a','Bên B không được đặt hàng, đưa vào Công trình vật tư, thiết bị chưa được phê duyệt. Thay đổi thương hiệu, xuất xứ chỉ được thực hiện khi Bên A chấp thuận bằng văn bản và không làm tăng giá; trường hợp vật tư thay thế có giá thấp hơn, giá Hợp đồng được giảm tương ứng;'],
['a','Vật tư, thiết bị đưa đến Công trường phải có chứng nhận xuất xứ (CO), chứng nhận chất lượng (CQ), phiếu đóng gói, tờ khai hải quan (đối với hàng nhập khẩu) và biên bản thử nghiệm xuất xưởng; được kiểm tra với sự chứng kiến của Bên A, Tư vấn giám sát;'],
['a','Bên A có quyền kiểm tra tại nơi sản xuất đối với thiết bị chính [máy biến áp, máy phát điện, tủ điện hạ thế, thang máy, máy bơm, quạt…]. Bên B chịu chi phí tổ chức kiểm tra.'],
['K','Bên B lập kế hoạch Chạy thử trình Bên A phê duyệt và thực hiện bằng chi phí của mình. Hệ thống không đạt phải được sửa chữa và Chạy thử lại. Chi phí điện, nước, nhiên liệu cho Chạy thử: [Bên … chịu].'],
['K','Nghiệm thu', 'title'],
['a','Nghiệm thu công việc, giai đoạn và hoàn thành theo quy định của pháp luật về quản lý chất lượng công trình xây dựng và Hợp đồng thầu chính. Bên B phải thông báo bằng văn bản cho Bên A tối thiểu 24 giờ trước khi che khuất;'],
['a','Bên B chủ trì chuẩn bị hồ sơ, phối hợp để cơ quan có thẩm quyền kiểm tra, chấp thuận kết quả nghiệm thu về phòng cháy chữa cháy, kiểm định thang máy, nghiệm thu đóng điện đối với phần việc thuộc phạm vi Hợp đồng. Bên B khắc phục bằng chi phí của mình mọi tồn tại do cơ quan có thẩm quyền yêu cầu trong phạm vi công việc của Bên B;'],
['a','Việc kiểm tra, nghiệm thu của Bên A không miễn trừ, không làm giảm trách nhiệm của Bên B.'],
['K','Bên B chỉ được bàn giao khi: Hệ thống cơ điện đã Chạy thử đạt yêu cầu; có văn bản chấp thuận kết quả nghiệm thu của cơ quan có thẩm quyền đối với phần việc thuộc phạm vi Hợp đồng; đã nộp đủ hồ sơ hoàn công, tài liệu vận hành, bảo trì, phụ tùng; đã hoàn thành đào tạo và thu dọn mặt bằng.'],
['K','Vật tư, thiết bị thuộc quyền sở hữu của Bên A kể từ khi đưa đến Công trường hoặc khi được thanh toán, tùy thời điểm nào đến trước. Bên B chịu rủi ro mất mát, hư hỏng đối với vật tư, thiết bị và phần đã lắp đặt cho đến khi bàn giao cho Bên A.'],
['K','Công việc không đạt yêu cầu phải được sửa chữa hoặc phá dỡ, làm lại bằng chi phí của Bên B trong thời hạn Bên A ấn định. Quá thời hạn, Bên A có quyền tự thực hiện hoặc thuê đơn vị khác thực hiện và khấu trừ chi phí vào các khoản phải thanh toán cho Bên B.'],

['D','TIẾN ĐỘ THỰC HIỆN'],
['K','Thời gian thực hiện Hợp đồng: [……] ngày kể từ [ngày ký Hợp đồng / ngày Bên A thông báo khởi công], bao gồm thứ Bảy, Chủ nhật, ngày nghỉ lễ, Tết. Các mốc tiến độ bắt buộc (chi tiết tại Phụ lục E):'],
['-','Hoàn thành trình duyệt vật tư, thiết bị chính: [……];'],
['-','Công tác chờ cơ điện trong kết cấu: theo tiến độ thi công kết cấu từng sàn của Nhà thầu khác;'],
['-','Hoàn thành lắp đặt khối CT1.2: [……]; khối CT2: [……];'],
['-','Đóng điện, cấp nước chính thức: [……];'],
['-','Hoàn thành Chạy thử, nghiệm thu phòng cháy chữa cháy: [……];'],
['-','Bàn giao Hệ thống cơ điện: [……].'],
['K','Trong vòng [07] ngày kể từ ngày ký Hợp đồng, Bên B trình Bên A tiến độ chi tiết, kế hoạch nhân lực, thiết bị, cung ứng vật tư. Bên B điều chỉnh tiến độ theo yêu cầu của Bên A cho phù hợp tiến độ tổng thể. Việc chấp thuận tiến độ không làm giảm trách nhiệm của Bên B.'],
['K','Khi tiến độ bị chậm hoặc có nguy cơ chậm, Bên B phải tăng cường nhân lực, thiết bị, làm thêm giờ bằng chi phí của mình. Sau [07] ngày kể từ ngày Bên A thông báo bằng văn bản mà Bên B không khắc phục, Bên A có quyền giao phần việc bị chậm cho đơn vị khác; Bên B chịu chi phí chênh lệch và thiệt hại phát sinh.'],
['K','Bên B chỉ được gia hạn khi đồng thời: (i) sự kiện do lỗi của Bên A, Chủ đầu tư, do thay đổi thiết kế hoặc bất khả kháng; (ii) ảnh hưởng trực tiếp đến đường găng; (iii) Bên B thông báo bằng văn bản trong vòng [07] ngày kể từ khi phát sinh sự kiện; (iv) được Bên A xác nhận bằng văn bản. Thời gian gia hạn không vượt quá thời gian Bên A được Chủ đầu tư gia hạn tương ứng. Quá thời hạn thông báo, Bên B mất quyền yêu cầu gia hạn.'],

['D','GIÁ HỢP ĐỒNG'],
['K','Loại Hợp đồng: [hợp đồng theo đơn giá cố định / hợp đồng trọn gói]. Giá Hợp đồng và đơn giá không điều chỉnh do biến động giá vật tư, thiết bị, nhân công, tỷ giá, thuế nhập khẩu, trừ trường hợp quy định tại Điều 10.'],
['K','Giá Hợp đồng (tạm tính): [……] đồng (chưa bao gồm thuế GTGT); thuế GTGT [……]%: [……] đồng; tổng cộng: [……] đồng (Bằng chữ: [……]). Chi tiết tại Phụ lục A.'],
['K','Giá Hợp đồng đã bao gồm toàn bộ chi phí để hoàn thành phạm vi công việc tại Điều 3: vật tư, thiết bị, vận chuyển, bảo hiểm hàng hóa, thuế nhập khẩu, thủ tục hải quan, lắp đặt, thí nghiệm, kiểm định, Chạy thử, nghiệm thu, hồ sơ, đào tạo, bảo hành, công tác chuẩn bị, chi phí chung, lợi nhuận, rủi ro và các loại thuế, phí theo quy định.'],
['K','Khối lượng thanh toán', 'title'],
['a','Trường hợp hợp đồng theo đơn giá cố định: khối lượng thanh toán là khối lượng thực tế thi công đúng thiết kế, được nghiệm thu, không vượt quá khối lượng Chủ đầu tư nghiệm thu, thanh toán cho Bên A;'],
['a','Trường hợp hợp đồng trọn gói: Bên B chịu trách nhiệm về khối lượng do mình bóc tách; giá Hợp đồng không điều chỉnh do sai lệch khối lượng, trừ thay đổi phạm vi theo Điều 10.'],

['D','BẢO LÃNH, TẠM ỨNG, THANH TOÁN VÀ QUYẾT TOÁN'],
['K','Bảo lãnh thực hiện Hợp đồng', 'title'],
['p','Giá trị [……]% giá trị Hợp đồng; bảo lãnh vô điều kiện, không hủy ngang của ngân hàng thương mại được Bên A chấp thuận, theo mẫu tại Phụ lục F; nộp trong vòng [14] ngày kể từ ngày ký Hợp đồng; có hiệu lực đến khi Bên B hoàn thành bàn giao và nộp bảo đảm bảo hành. Bên A được thu toàn bộ giá trị bảo lãnh khi Bên B từ chối thực hiện Hợp đồng hoặc Hợp đồng bị chấm dứt do lỗi của Bên B.'],
['K','Tạm ứng', 'title'],
['p','[Không áp dụng / ……% giá trị Hợp đồng]. Trường hợp áp dụng: Bên B nộp bảo lãnh tạm ứng bằng 100% giá trị tạm ứng và bảo lãnh thực hiện Hợp đồng; tạm ứng được thu hồi dần vào các đợt thanh toán và thu hồi hết khi giá trị thanh toán đạt [……]% giá trị Hợp đồng; Bên B sử dụng tạm ứng đúng mục đích.'],
['K','Thanh toán', 'title'],
['a','Thanh toán theo [tháng / giai đoạn], theo tỷ lệ sau:'],
['--','Vật tư, thiết bị đã đưa đến Công trường và nghiệm thu đầu vào: [……]% giá trị tương ứng;'],
['--','Lắp đặt hoàn thành, được nghiệm thu: lũy kế đến [……]% giá trị tương ứng;'],
['--','Hoàn thành Chạy thử, nghiệm thu phòng cháy chữa cháy và bàn giao: lũy kế đến [……]%;'],
['--','Quyết toán: thanh toán đến 100% giá trị quyết toán sau khi trừ giá trị bảo đảm bảo hành theo điểm a khoản 11.3;'],
['a','Hồ sơ thanh toán gồm: đề nghị thanh toán; biên bản nghiệm thu; bảng xác định khối lượng, giá trị hoàn thành được Bên A xác nhận; CO, CQ của vật tư, thiết bị; hóa đơn giá trị gia tăng hợp lệ;'],
['a','Thời hạn thanh toán: [……] ngày làm việc kể từ ngày Bên A nhận đủ hồ sơ hợp lệ. Trường hợp Chủ đầu tư chậm thanh toán phần công việc tương ứng, thời hạn thanh toán được lùi tương ứng; Bên A không bị coi là vi phạm và không phải trả lãi chậm thanh toán;'],
['a','Giá trị xác nhận giữa kỳ là tạm thời và được điều chỉnh ở các kỳ sau. Bên A có quyền bù trừ các khoản Bên B phải trả, tạm giữ khoản tiền tương ứng với vi phạm, thanh toán trực tiếp cho nhà cung cấp, người lao động của Bên B khi Bên B chậm trả và khấu trừ tương ứng;'],
['a','Đồng tiền thanh toán: Đồng Việt Nam; hình thức: chuyển khoản.'],
['K','Quyết toán', 'title'],
['p','Trong vòng 30 ngày kể từ ngày bàn giao, Bên B nộp hồ sơ quyết toán theo mẫu của Bên A. Bên A xem xét trong vòng [30] ngày kể từ ngày nhận đủ hồ sơ hợp lệ. Sau văn bản yêu cầu lần thứ ba mà Bên B không lập hồ sơ quyết toán, Bên A có quyền xác định giá trị quyết toán căn cứ hồ sơ hiện có.'],

['D','QUYỀN VÀ NGHĨA VỤ CỦA BÊN A'],
['K','Bên A có quyền:'],
['a','Kiểm tra, giám sát chất lượng, tiến độ, an toàn; đình chỉ thi công, từ chối nghiệm thu công việc không đạt yêu cầu;'],
['a','Yêu cầu Bên B thay thế nhân sự, vật tư, thiết bị không đáp ứng Hợp đồng;'],
['a','Điều chỉnh tiến độ, phạm vi công việc theo yêu cầu của Chủ đầu tư;'],
['a','Tự thực hiện hoặc thuê đơn vị khác thực hiện nghĩa vụ Bên B không thực hiện và khấu trừ chi phí vào các khoản phải thanh toán cho Bên B;'],
['a','Các quyền khác theo Hợp đồng và pháp luật.'],
['K','Bên A có nghĩa vụ:'],
['a','Bàn giao mặt bằng thi công theo hiện trạng, phù hợp tiến độ;'],
['a','Cung cấp Hồ sơ thiết kế và tài liệu liên quan mà Bên A có;'],
['a','Chỉ định điểm đấu nối điện, nước thi công. Chi phí điện, nước sử dụng: [Bên … chịu];'],
['a','Cử đại diện quản lý Hợp đồng; tổ chức nghiệm thu; thanh toán theo Hợp đồng.'],
['p','Bên A không có nghĩa vụ nào khác ngoài các nghĩa vụ nêu tại khoản này và Phụ lục C.'],

['D','QUYỀN VÀ NGHĨA VỤ CỦA BÊN B'],
['K','Bên B có quyền yêu cầu Bên A thanh toán, cung cấp tài liệu theo Hợp đồng; đề xuất thay đổi biện pháp thi công không làm tăng giá, giảm chất lượng; từ chối yêu cầu trái pháp luật.'],
['K','Nhân sự', 'title'],
['p','Trong vòng [07] ngày kể từ ngày ký Hợp đồng, Bên B trình danh sách chỉ huy trưởng, kỹ sư điện, cấp thoát nước, điều hòa thông gió, phòng cháy chữa cháy, cán bộ an toàn có chứng chỉ phù hợp. Bên B không được thay đổi nhân sự chủ chốt khi chưa được Bên A chấp thuận bằng văn bản và phải thay thế nhân sự theo yêu cầu của Bên A.'],
['K','An toàn, vệ sinh môi trường, phòng chống cháy nổ', 'title'],
['p','Bên B tuân thủ pháp luật, nội quy Công trường và yêu cầu của Bên A; công việc phát sinh nhiệt (hàn, cắt) phải có giấy phép làm việc; Bên B quản lý hệ thống điện thi công sau điểm đấu nối. Khi Bên B vi phạm, Bên A có quyền tạm dừng công việc, tự khắc phục và khấu trừ chi phí.'],
['K','Bên B bảo vệ phần việc đã thi công và công trình của Nhà thầu khác; bồi thường mọi hư hỏng do Bên B gây ra.'],
['K','Bên B không được chuyển nhượng Hợp đồng, giao thầu lại toàn bộ hoặc một phần công việc khi chưa được Bên A chấp thuận bằng văn bản; Bên B chịu trách nhiệm toàn bộ đối với thầu phụ, nhà cung cấp của mình.'],
['K','Bên B thanh toán đầy đủ cho người lao động, thầu phụ, nhà cung cấp; không để phát sinh khiếu nại, ngăn cản thi công.'],
['K','Bên B bảo đảm Bên A không phải chịu trách nhiệm, khiếu nại, yêu cầu bồi thường của bên thứ ba phát sinh từ công việc của Bên B; trường hợp Bên A phải chịu, Bên B bồi hoàn toàn bộ cho Bên A.'],
['K','Bên B báo cáo Bên A hằng ngày, hằng tuần, hằng tháng về tiến độ, chất lượng, nhân lực, an toàn; ghi nhật ký thi công.'],
['K','Bên B chuyển giao cho Chủ đầu tư bản quyền phần mềm, mật khẩu, mã truy cập của các hệ thống điều khiển, giám sát khi bàn giao.'],
['K','Khi hoàn thành, Bên B thu dọn, hoàn trả mặt bằng; nếu Bên B không thực hiện, Bên A tự thực hiện và khấu trừ chi phí.'],

['D','THAY ĐỔI VÀ PHÁT SINH'],
['K','Chỉ đại diện có thẩm quyền của Bên A được yêu cầu thay đổi bằng văn bản. Công việc phát sinh phải được hai bên ký phụ lục Hợp đồng trước khi thực hiện; công việc thực hiện trước không được thanh toán, trừ trường hợp khẩn cấp được Bên A yêu cầu bằng văn bản.'],
['K','Đơn giá phát sinh: áp dụng đơn giá trong Hợp đồng; trường hợp chưa có, Bên B lập đơn giá kèm căn cứ trình Bên A, nhưng không vượt quá đơn giá Chủ đầu tư chấp thuận cho Bên A trừ [……]%.'],
['K','Không được coi là phát sinh: Bản vẽ triển khai, bản vẽ phối hợp; điều chỉnh tuyến, cao độ, vị trí do phối hợp giao diện; thay đổi biện pháp thi công; công việc cần thiết theo khoản 3.2; yêu cầu của cơ quan có thẩm quyền để nghiệm thu khi không thay đổi thiết kế được duyệt; khắc phục sai sót.'],
['K','Bên A có quyền giảm bớt phạm vi công việc (kể cả giao cho nhà thầu khác) theo yêu cầu của Chủ đầu tư. Giá trị giảm tính theo đơn giá Hợp đồng; Bên B không được yêu cầu bồi thường.'],

['D','BẢO HIỂM VÀ BẢO HÀNH'],
['K','Bên B mua bảo hiểm cho người lao động, thiết bị thi công, hàng hóa vận chuyển và bảo hiểm trách nhiệm dân sự đối với bên thứ ba với hạn mức không thấp hơn [5.000.000.000] đồng/vụ; nộp bản sao cho Bên A trước khi huy động. Bên B chịu các tổn thất không được bảo hiểm và mức khấu trừ bảo hiểm đối với phần việc của mình.'],
['K','Thời hạn bảo hành: [24] tháng kể từ ngày Chủ đầu tư nghiệm thu đưa Công trình vào sử dụng, nhưng không ngắn hơn thời hạn bảo hành của Bên A theo Hợp đồng thầu chính và của nhà sản xuất. [Thời hạn riêng cho thang máy, máy phát điện, máy biến áp: ……].'],
['K','Trách nhiệm bảo hành', 'title'],
['a','Bảo đảm bảo hành: Bên A giữ lại [5]% giá trị quyết toán hoặc Bên B nộp bảo lãnh bảo hành có giá trị tương đương;'],
['a','Bên B có mặt trong vòng [24] giờ và khắc phục trong vòng [72] giờ kể từ khi nhận thông báo; đối với sự cố ảnh hưởng đến phòng cháy chữa cháy, cấp điện, cấp nước, thang máy, Bên B có mặt trong vòng [04] giờ. Quá thời hạn, Bên A thuê đơn vị khác khắc phục, khấu trừ vào giá trị bảo đảm bảo hành; Bên B hoàn trả phần vượt;'],
['a','Bên B bảo trì định kỳ trong thời hạn bảo hành theo quy trình bảo trì và khuyến cáo của nhà sản xuất;'],
['a','Bộ phận, thiết bị được thay thế được bảo hành lại từ ngày thay thế.'],

['D','TẠM DỪNG VÀ CHẤM DỨT HỢP ĐỒNG'],
['K','Bên A có quyền tạm dừng toàn bộ hoặc một phần công việc khi Bên B vi phạm chất lượng, an toàn, tiến độ hoặc theo yêu cầu của Chủ đầu tư, cơ quan nhà nước có thẩm quyền. Tạm dừng do lỗi của Bên B không được gia hạn và thanh toán chi phí. Chi phí dừng chờ chỉ được xem xét khi việc tạm dừng do lỗi trực tiếp của Bên A, kéo dài liên tục quá [14] ngày và có biên bản xác nhận.'],
['K','Bên A có quyền đơn phương chấm dứt Hợp đồng sau 07 ngày kể từ ngày gửi thông báo bằng văn bản khi:'],
['a','Bên B ngừng thi công 14 ngày liên tục không có lý do chính đáng;'],
['a','Bên B chậm quá [30] ngày so với mốc tiến độ bắt buộc hoặc tổng tiền phạt đạt mức tối đa theo khoản 14.1;'],
['a','Bên B đã bị Bên A nhắc nhở bằng văn bản đến lần thứ ba về cùng một vi phạm;'],
['a','Bên B chuyển nhượng Hợp đồng, giao thầu lại trái khoản 9.5; sử dụng vật tư, thiết bị không đúng phê duyệt hoặc không rõ xuất xứ;'],
['a','Bên B không nộp, không gia hạn bảo lãnh, bảo hiểm theo Hợp đồng; lâm vào tình trạng phá sản, giải thể;'],
['a','Hợp đồng thầu chính bị chấm dứt hoặc Chủ đầu tư yêu cầu.'],
['K','Bên B có quyền đơn phương chấm dứt Hợp đồng sau 28 ngày kể từ ngày thông báo khi Bên A chậm thanh toán quá [60] ngày (trừ trường hợp Chủ đầu tư chậm thanh toán theo điểm c khoản 7.3) hoặc Bên A phá sản.'],
['K','Hậu quả chấm dứt', 'title'],
['a','Bên B ngừng thi công, bàn giao hồ sơ, vật tư, thiết bị đã được thanh toán cho Bên A trong vòng 03 ngày làm việc;'],
['a','Bên A chỉ thanh toán khối lượng đã được nghiệm thu hợp lệ. Trường hợp chấm dứt do lỗi của Bên B, Bên B chịu phạt, bồi thường và chi phí chênh lệch để hoàn thành công việc; Bên A có quyền tạm giữ vật tư, thiết bị của Bên B trên Công trường cho đến khi các khoản này được thanh toán;'],
['a','Trường hợp chấm dứt theo điểm f khoản 12.2, Bên A thanh toán khối lượng đã nghiệm thu và vật tư, thiết bị đã đặt hàng không thể hủy có chứng từ hợp lệ [……]; Bên A không chịu phạt và không bồi thường.'],

['D','BẤT KHẢ KHÁNG VÀ GIẢI QUYẾT TRANH CHẤP'],
['K','Sự kiện bất khả kháng theo Điều 156 Bộ luật Dân sự. Bên bị ảnh hưởng thông báo bằng văn bản trong vòng 03 ngày kể từ ngày xảy ra sự kiện. Bên B chỉ được gia hạn tương ứng thời gian bị ảnh hưởng trực tiếp, không vượt quá thời gian Bên A được Chủ đầu tư gia hạn, và tự chịu chi phí, thiệt hại của mình.'],
['K','Tranh chấp được giải quyết bằng thương lượng; sau [30] ngày không thương lượng được, một bên có quyền đưa ra [Tòa án nhân dân có thẩm quyền tại thành phố Hà Nội]. Trong thời gian giải quyết tranh chấp, Bên B tiếp tục thực hiện Hợp đồng.'],

['D','PHẠT VI PHẠM VÀ BỒI THƯỜNG'],
['K','Tổng mức phạt vi phạm không vượt quá 12% giá trị phần Hợp đồng bị vi phạm. Phạt vi phạm không loại trừ nghĩa vụ bồi thường. Bên A có quyền khấu trừ tiền phạt, bồi thường vào các khoản phải thanh toán hoặc bảo lãnh.'],
['K','Chậm tiến độ: [……]% giá trị Hợp đồng cho mỗi ngày chậm so với từng mốc tiến độ bắt buộc.'],
['K','Vật tư, thiết bị không đúng phê duyệt: [……]% giá trị vật tư, thiết bị vi phạm, đồng thời Bên B phải thay thế bằng chi phí của mình.'],
['K','Vi phạm an toàn, vệ sinh môi trường, nội quy Công trường: theo quy định của Bên A và Hợp đồng thầu chính.'],
['K','Chậm nộp hồ sơ, tài liệu theo Hợp đồng hoặc yêu cầu của Bên A: [……] đồng/lần.'],
['K','Bên B bồi thường toàn bộ thiệt hại thực tế cho Bên A, bao gồm các khoản Bên A bị Chủ đầu tư phạt, khấu trừ hoặc yêu cầu bồi thường do lỗi của Bên B.'],

['D','ĐIỀU KHOẢN CHUNG'],
['K','Hợp đồng chịu sự điều chỉnh của pháp luật Việt Nam; ngôn ngữ áp dụng là tiếng Việt.'],
['K','Mọi thông báo phải lập bằng văn bản, gửi đến địa chỉ các bên tại Hợp đồng; thư điện tử của đại diện được chỉ định có giá trị như văn bản.'],
['K','Các bên bảo mật nội dung Hợp đồng và thông tin Dự án, trừ trường hợp cung cấp theo yêu cầu của cơ quan nhà nước có thẩm quyền.'],
['K','Mọi sửa đổi, bổ sung Hợp đồng được lập thành phụ lục Hợp đồng. Phụ lục là bộ phận không tách rời của Hợp đồng.'],
['K','Hợp đồng có hiệu lực kể từ ngày ký. Các điều khoản về bảo hành, phạt vi phạm, bồi thường và giải quyết tranh chấp tiếp tục có hiệu lực sau khi Hợp đồng chấm dứt.'],
['K','Hợp đồng được lập thành [08] bản có giá trị pháp lý như nhau, Bên A giữ [05] bản, Bên B giữ [03] bản.'],
];

// ---------- NUMBERING ----------
const ind = (left, hanging) => ({ paragraph: { indent: { left, hanging } } });
const numbering = { config: [
  { reference: 'hd', levels: [
    { level: 0, format: LevelFormat.DECIMAL, text: 'Điều %1.', alignment: AlignmentType.LEFT, suffix: LevelSuffix.SPACE,
      style: { run: { bold: true, font: 'Times New Roman', size: 24 }, paragraph: { indent: { left: 0, hanging: 0 } } } },
    { level: 1, format: LevelFormat.DECIMAL, text: '%1.%2.', alignment: AlignmentType.LEFT, style: ind(567, 567) },
    { level: 2, format: LevelFormat.LOWER_LETTER, text: '%3)', alignment: AlignmentType.LEFT, style: ind(1134, 567) },
    { level: 3, format: LevelFormat.LOWER_ROMAN, text: '(%4)', alignment: AlignmentType.LEFT, style: ind(1701, 567) },
  ]},
  { reference: 'b1', levels: [{ level: 0, format: LevelFormat.BULLET, text: '-', alignment: AlignmentType.LEFT, style: ind(1134, 567) }] },
  { reference: 'b2', levels: [{ level: 0, format: LevelFormat.BULLET, text: '-', alignment: AlignmentType.LEFT, style: ind(1701, 567) }] },
  { reference: 'pl', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: ind(567, 567) }] },
]};

function body() {
  const out = [];
  for (const [t, txt, flag] of B) {
    if (t === 'D') out.push(P(txt.toUpperCase(), { bold: true, numbering: { reference: 'hd', level: 0 }, before: 120, keepNext: true }));
    else if (t === 'K') out.push(P(txt, { numbering: { reference: 'hd', level: 1 }, bold: flag === 'title', keepNext: flag === 'title' }));
    else if (t === 'a') out.push(P(txt, { numbering: { reference: 'hd', level: 2 } }));
    else if (t === 'i') out.push(P(txt, { numbering: { reference: 'hd', level: 3 } }));
    else if (t === '-') out.push(P(txt, { numbering: { reference: 'b1', level: 0 } }));
    else if (t === '--') out.push(P(txt, { numbering: { reference: 'b2', level: 0 } }));
    else if (t === 'p') out.push(P(txt, { indent: { left: 567 } }));
    else if (t === 'pa') out.push(P(txt, { indent: { left: 1134 } }));
  }
  return out;
}

// ---------- HEADER / PARTIES ----------
function partyTable() {
  const W = [2000, 300, 6913];
  const row = (a, b, o = {}) => new TableRow({ children: [cell(P(a, { bold: o.h, after: 20 }), W[0]), cell(P(':', { after: 20 }), W[1]), cell(P(b, { bold: o.h, after: 20 }), W[2])] });
  const blank = () => new TableRow({ children: [cell(P('', { after: 0 }), W[0]), cell(P('', { after: 0 }), W[1]), cell(P('', { after: 0 }), W[2])] });
  return new Table({ width: { size: 9213, type: WidthType.DXA }, columnWidths: W, layout: 'fixed', borders: NOB, rows: [
    row('BÊN A', 'CÔNG TY CP ĐẦU TƯ XÂY DỰNG VÀ KỸ THUẬT VNCN E&C', { h: true }),
    row('Địa chỉ', 'Tầng 18, tòa nhà Vinaconex, số 34 Láng Hạ, phường Láng, Hà Nội'),
    row('Điện thoại', '024 37765888          Fax: 024 37765999'),
    row('Mã số thuế', '0102261441'),
    row('Số tài khoản', '0491001572401 tại Ngân hàng Vietcombank – Chi nhánh Thăng Long'),
    row('Đại diện', 'Ông Nguyễn Duy Quang          Chức vụ: Tổng Giám đốc'),
    blank(),
    row('BÊN B', 'CÔNG TY CỔ PHẦN XÂY DỰNG & KỸ THUẬT KD VIỆT NAM', { h: true }),
    row('Địa chỉ', 'Số nhà 24 liền kề 20, KĐT mới Văn Khê, phường Hà Đông, Hà Nội'),
    row('Điện thoại', '024 3552 8328'),
    row('Mã số thuế', '0104725628'),
    row('Số tài khoản', '2023 458 8888 tại Ngân hàng TMCP Tiên Phong (TPBank) – Chi nhánh Nam Từ Liêm'),
    row('Đại diện', 'Ông Nguyễn Đăng Phong          Chức vụ: Tổng Giám đốc'),
  ]});
}

function sign() {
  const W = [4606, 4607];
  return new Table({ width: { size: 9213, type: WidthType.DXA }, columnWidths: W, layout: 'fixed', borders: NOB, rows: [
    new TableRow({ children: [cell(C('ĐẠI DIỆN BÊN A', { bold: true }), W[0]), cell(C('ĐẠI DIỆN BÊN B', { bold: true }), W[1])] }) ] });
}

// ---------- APPENDICES ----------
const plHead = (ma, ten) => [
  C('PHỤ LỤC ' + ma, { bold: true, pageBreak: true, after: 0 }),
  C(ten.toUpperCase(), { bold: true, after: 0 }),
  C('(Kèm theo Hợp đồng số ' + SO + ' ngày …… tháng …… năm 2026)', { italics: true, after: 120 }),
];
const R = AlignmentType.RIGHT, CE = AlignmentType.CENTER, L = AlignmentType.LEFT;

function plA() {
  const items = ['Hệ thống điện', 'Hệ thống điện nhẹ', 'Hệ thống cấp thoát nước', 'Hệ thống điều hòa không khí, thông gió',
    'Hệ thống tăng áp, hút khói', 'Vật tư chống cháy lan', 'Hệ thống phòng cháy chữa cháy (PCCC)', 'Thang máy',
    'Thẻ từ thang máy, camera thang máy', 'Chiếu sáng ngoài nhà', 'Trạm xử lý nước thải'];
  const W = [600, 3813, 1600, 1600, 1600];
  const rows = items.map((t, i) => [String(i + 1), t, '[……]', '[……]', '[……]']);
  rows.push(['', 'Cộng giá trị trước thuế GTGT', '[……]', '[……]', '[……]']);
  rows.push(['', 'Thuế GTGT [……]%', '', '', '[……]']);
  rows.push(['', 'Tổng cộng sau thuế GTGT', '', '', '[……]']);
  rows.slice(-3).forEach(r => r.bold = true);
  return [...plHead('A', 'Biểu giá Hợp đồng'),
    P('Đơn vị tính: đồng', { italics: true, align: R }),
    grid(W, ['TT', 'Hạng mục', 'CT1.2', 'CT2 (CT2.1, CT2.2, CT2.3)', 'Tổng cộng'], rows, { aligns: [CE, L, R, R, R] }),
    P('', { after: 60 }),
    P('Ghi chú:', { bold: true }),
    P('Bảng chi tiết khối lượng, đơn giá từng công tác theo phụ lục bổ sung, lập trên cơ sở báo giá của Bên B được Bên A chấp thuận, tách riêng giá vật tư, thiết bị và giá lắp đặt.', { numbering: { reference: 'pl', level: 0 } }),
    P('Đơn giá đã bao gồm toàn bộ chi phí theo khoản 6.3 Hợp đồng.', { numbering: { reference: 'pl', level: 0 } }),
  ];
}

function plB() {
  const W = [600, 5413, 3200];
  const rows = [
    ['1', 'Thuyết minh thiết kế kỹ thuật phần cơ điện (20261116_Yen So – Thuyet minh TKKT_MEP)', 'CDC'],
    ['2', 'Phụ lục tính toán: điện, cấp thoát nước, điều hòa thông gió, tăng áp hút khói', 'CDC'],
    ['3', 'Bản vẽ thiết kế kỹ thuật (PDF, CAD): điện, điện điều hòa thông gió, điện nhẹ, cấp thoát nước, điều hòa thông gió, tăng áp hút khói', 'CDC'],
    ['4', 'Bảng khối lượng (BOQ) theo khối CT1.2, CT2.1, CT2.2, CT2.3 và ngoài nhà', 'CDC'],
    ['5', 'Chỉ dẫn kỹ thuật và quy trình bảo trì', 'CDC'],
    ['6', 'Hồ sơ thiết kế phòng cháy chữa cháy được thẩm duyệt', 'Bên A cung cấp'],
    ['7', 'Hồ sơ thiết kế bản vẽ thi công được phê duyệt', 'Bên A cung cấp theo tiến độ'],
  ];
  return [...plHead('B', 'Danh mục hồ sơ thiết kế'),
    grid(W, ['TT', 'Tài liệu', 'Đơn vị lập / cung cấp'], rows, { aligns: [CE, L, L] }),
    P('', { after: 60 }),
    P('Hồ sơ mục 1 đến mục 5 được Bên A cung cấp qua đường dẫn: https://drive.google.com/drive/folders/1XHkphFKaMd6SJRzkpN3Vh4c8e4G3T-q5. Bên B xác nhận đã nhận và nghiên cứu đầy đủ trước khi ký Hợp đồng.'),
  ];
}

function plC() {
  const W = [600, 6213, 1200, 1200];
  const r = (n, t, a, b) => [n, t, a, b];
  const rows = [
    r('1', 'Bàn giao mặt bằng thi công theo hiện trạng', 'P', 'C'),
    r('2', 'Cung cấp Hồ sơ thiết kế, thiết kế bản vẽ thi công', 'P', 'C'),
    r('3', 'Rà soát thiết kế; lập Bản vẽ triển khai, bản vẽ phối hợp, biện pháp, tiến độ', 'C', 'P'),
    r('4', 'Trình duyệt vật tư, thiết bị; cung cấp vật tư, thiết bị, nhân công, máy thi công', 'C', 'P'),
    r('5', 'Ống chờ, sleeve, chi tiết chôn sẵn trong kết cấu, tường xây', 'C', 'P'),
    r('6', 'Khoan cắt, chèn bịt, chống cháy lan, chống thấm lỗ xuyên; hoàn trả bề mặt', 'C', 'P'),
    r('7', 'Điểm đấu nối điện, nước thi công', 'P', '-'),
    r('8', 'Điện, nước thi công sau điểm đấu nối; chi phí sử dụng điện, nước', '[…]', '[…]'),
    r('9', 'Vận thăng, cẩu tháp dùng chung (theo lịch điều phối của Bên A)', '[…]', '[…]'),
    r('10', 'Văn phòng hiện trường, kho, lán trại, giàn giáo của Bên B', '-', 'P'),
    r('11', 'Vận chuyển, nâng hạ vật tư, thiết bị đến vị trí lắp đặt', '-', 'P'),
    r('12', 'An toàn lao động, vệ sinh môi trường, phòng chống cháy nổ khu vực Bên B', 'C', 'P'),
    r('13', 'Thí nghiệm, kiểm định, Chạy thử, hiệu chỉnh', 'C', 'P'),
    r('14', 'Hồ sơ, thủ tục nghiệm thu phòng cháy chữa cháy, điện lực, cấp thoát nước, viễn thông', 'C', 'P'),
    r('15', 'Phí, lệ phí, chi phí đấu nối do đơn vị cung cấp dịch vụ thu', '[…]', '[…]'),
    r('16', 'Hồ sơ hoàn công, tài liệu vận hành, bảo trì; đào tạo, chuyển giao', 'C', 'P'),
    r('17', 'Bảo vệ thành phẩm đến khi bàn giao; thu dọn, vận chuyển phế thải', 'C', 'P'),
    r('18', 'Bảo hành, bảo trì trong thời hạn bảo hành', 'C', 'P'),
  ];
  return [...plHead('C', 'Ma trận phân chia trách nhiệm'),
    P('Ký hiệu: P – thực hiện, chịu chi phí; C – kiểm tra, phối hợp; “-” – không thuộc trách nhiệm.', { italics: true }),
    grid(W, ['TT', 'Công việc', 'Bên A', 'Bên B'], rows, { aligns: [CE, L, CE, CE] }),
    P('', { after: 60 }),
    P('Công việc không nêu tại Phụ lục này nhưng cần thiết để hoàn thành phạm vi tại Điều 3 Hợp đồng thuộc trách nhiệm của Bên B.'),
  ];
}

function plOther() {
  return [...plHead('D, E, F', 'Các phụ lục hoàn thiện khi ký Hợp đồng'),
    P('**Phụ lục D – Danh mục vật tư, thiết bị chính**: chủng loại, thông số, xuất xứ, thương hiệu theo Hồ sơ thiết kế và báo giá của Bên B được Bên A chấp thuận.', { numbering: { reference: 'pl', level: 0, instance: 2 } }),
    P('**Phụ lục E – Tiến độ thực hiện**: tiến độ thi công và các mốc bắt buộc theo Điều 5 Hợp đồng.', { numbering: { reference: 'pl', level: 0, instance: 2 } }),
    P('**Phụ lục F – Mẫu bảo lãnh**: bảo lãnh thực hiện Hợp đồng, bảo lãnh tạm ứng, bảo lãnh bảo hành theo mẫu của Bên A.', { numbering: { reference: 'pl', level: 0, instance: 2 } }),
  ];
}

// ---------- ASSEMBLE ----------
const canCu = [
  'Căn cứ Bộ luật Dân sự số 91/2015/QH13 ngày 24/11/2015;',
  'Căn cứ Luật Xây dựng số 135/2025/QH15 ngày 10/12/2025;',
  'Căn cứ Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ số 55/2024/QH15 ngày 29/11/2024;',
  'Căn cứ Nghị định số 207/2026/NĐ-CP ngày 15/6/2026 của Chính phủ quy định chi tiết một số nội dung về quản lý chất lượng, thi công xây dựng và bảo trì công trình xây dựng;',
  'Căn cứ Nghị định số 210/2026/NĐ-CP ngày 15/6/2026 của Chính phủ quy định chi tiết và hướng dẫn thi hành một số điều của Luật Xây dựng về hợp đồng xây dựng;',
  'Căn cứ Hợp đồng tổng thầu thi công xây dựng số 01/2026/HĐTTXL/LDIFT-TP & LD VNCNEC-VH ngày 16/7/2026;',
  'Căn cứ hồ sơ thiết kế kỹ thuật phần cơ điện Dự án do CDC lập;',
  'Căn cứ báo giá của Bên B ngày [……] và kết quả thương thảo ngày [……];',
  'Căn cứ nhu cầu của Bên A và năng lực của Bên B.',
];

const children = [
  P('DỰ THẢO 21/12/2026', { bold: true, italics: true, align: R, after: 0, size: 22 }),
  C('CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM', { bold: true, after: 0 }),
  C('Độc lập – Tự do – Hạnh phúc', { bold: true, after: 0 }),
  C('–––––––––––––––', { after: 120 }),
  C('HỢP ĐỒNG THI CÔNG XÂY DỰNG', { bold: true, size: 28, after: 0 }),
  C('Số: ' + SO, { after: 120 }),
  P([...runs('Về việc: ', { bold: true }), ...runs(TEN_GOI, { bold: true })], { align: AlignmentType.CENTER, after: 0 }),
  P([...runs('Dự án: ', { bold: true }), ...runs(DU_AN, { bold: true })], { align: AlignmentType.CENTER, after: 180 }),
  ...canCu.map(t => P(t, { italics: true, indent: { firstLine: 567 }, after: 20 })),
  P('Hôm nay, ngày …… tháng …… năm 2026, tại Văn phòng Công ty CP Đầu tư Xây dựng và Kỹ thuật VNCN E&C, chúng tôi gồm:', { indent: { firstLine: 567 }, before: 120 }),
  partyTable(),
  P('HAI BÊN THỎA THUẬN KÝ KẾT HỢP ĐỒNG VỚI CÁC ĐIỀU KHOẢN SAU:', { bold: true, before: 120, after: 120 }),
  ...body(),
  P('', { after: 60 }),
  sign(),
  P('', { after: 1600 }),
  ...plA(), ...plB(), ...plC(), ...plOther(),
];

const footer = new Footer({ children: [new Paragraph({
  tabStops: [{ type: TabStopType.RIGHT, position: 9213 }],
  children: [new TextRun({ text: 'Dự thảo HĐ thi công hệ thống cơ điện – HĐ số ' + SO, font: 'Times New Roman', size: 20, italics: true }),
    new TextRun({ children: ['\tTrang ', PageNumber.CURRENT], font: 'Times New Roman', size: 20 })] })] });

const doc = new Document({
  creator: 'BCH Yên Sở', title: 'Dự thảo HĐ thi công hệ thống cơ điện – KD Việt Nam',
  styles: { default: { document: { run: { font: 'Times New Roman', size: 24 } } } },
  numbering,
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, right: 1134, left: 1559 } } },
    footers: { default: footer }, children }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok', process.argv[2]); });
