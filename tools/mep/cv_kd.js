// Công văn VNCN E&C gửi KD: chuẩn bị triển khai thi công hệ thống cơ điện
const fs = require('fs');
const { d, runs, P, C, cell, NOB } = require('./lib');
const { Document, Packer, AlignmentType, LevelFormat, Table, TableRow, WidthType } = d;
const J = AlignmentType.JUSTIFIED;
const FL = { firstLine: 567 };

const W = [3900, 5171]; // text width 9071 (A4, left 3 cm, right 2 cm)
const header = new Table({ width: { size: 9071, type: WidthType.DXA }, columnWidths: W, layout: 'fixed', borders: NOB, rows: [
  new TableRow({ children: [
    cell([C('CÔNG TY VNCN E&C', { bold: true, after: 0 }), C('Số: ……/CV/NOXH-YS', { after: 0 }),
      C('V/v: Chuẩn bị công tác đặt chờ cơ điện (MEP) trong kết cấu', { after: 0, size: 22 })], W[0]),
    cell([C('CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM', { bold: true, after: 0 }), C('Độc lập – Tự do – Hạnh phúc', { bold: true, after: 0 }),
      C('–––––––––––––––', { after: 60 }), C('Hà Nội, ngày …… tháng 12 năm 2026', { italics: true, after: 0 })], W[1]),
  ] })] });

const items = [
  ['Bản vẽ đặt chờ', 'Rà soát hồ sơ thiết kế phần cơ điện đã cung cấp; lập bản vẽ đặt chờ cho từng sàn, dầm, cột, vách, tường: ống lồng (sleeve) xuyên sàn, xuyên dầm, xuyên tường; lỗ mở, hộp chờ kỹ thuật; ống luồn và hộp điện âm sàn, âm tường; dây tiếp địa, chống sét; chi tiết chôn sẵn treo đỡ (bản mã, bu lông neo). Bản vẽ phải phối hợp với kết cấu, kiến trúc và trình Công ty phê duyệt tối thiểu [……] ngày trước ngày đổ bê tông của cấu kiện tương ứng.'],
  ['Vật tư đặt chờ', 'Chuẩn bị vật tư đúng chủng loại, quy cách theo Hồ sơ thiết kế; trình duyệt mẫu kèm CO, CQ; tập kết tại Công trường trước khi nhà thầu kết cấu thi công cốt thép cấu kiện tương ứng.'],
  ['Nhân lực', 'Bố trí kỹ sư giám sát thường trực và tổ đội thi công đặt chờ tại Công trường, làm việc theo ca, kíp của nhà thầu kết cấu.'],
  ['Phối hợp thi công', 'Nhận lịch thi công từng sàn từ Ban chỉ huy công trường; định vị, lắp đặt, cố định chắc chắn, bịt kín đầu ống trước khi nghiệm thu cốt thép; cử người trực trong quá trình đổ bê tông để kiểm tra, xử lý dịch chuyển; không làm hư hỏng cốt thép, ván khuôn.'],
  ['Nghiệm thu, hoàn công', 'Nghiệm thu công tác đặt chờ cùng nghiệm thu cốt thép với Tư vấn giám sát; lập bản vẽ hoàn công vị trí đặt chờ cho từng sàn.'],
  ['Trách nhiệm', 'Trường hợp thiếu, sai vị trí đặt chờ do lỗi của Quý Công ty, Quý Công ty chịu toàn bộ chi phí khoan, cắt, xử lý kết cấu và thiệt hại tiến độ. Không khoan, cắt kết cấu khi chưa được Công ty và Tư vấn thiết kế chấp thuận bằng văn bản.'],
];

const numbering = { config: [{ reference: 'cv', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
  style: { paragraph: { indent: { left: 567, hanging: 567 } } } }] }] };

const W2 = [4300, 4771];
const sign = new Table({ width: { size: 9071, type: WidthType.DXA }, columnWidths: W2, layout: 'fixed', borders: NOB, rows: [
  new TableRow({ children: [
    cell([P('Nơi nhận:', { bold: true, italics: true, after: 0, align: AlignmentType.LEFT }),
      P('- Như trên;', { after: 0, size: 22, align: AlignmentType.LEFT }),
      P('- PGĐ, TGĐ phụ trách (b/c);', { after: 0, size: 22, align: AlignmentType.LEFT }),
      P('- Lưu: VT, BĐH.', { after: 0, size: 22, align: AlignmentType.LEFT })], W2[0]),
    cell([C('CÔNG TY CP VNCN E&C', { bold: true, after: 0 })], W2[1]),
  ] })] });

const children = [
  header,
  P('', { after: 120 }),
  C('Kính gửi: Công ty Cổ phần Xây dựng & Kỹ thuật KD Việt Nam', { bold: true, size: 26, after: 180 }),
  P('Căn cứ kết quả chào giá gói thầu hệ thống cơ điện (MEP) – PCCC khối nhà ở xã hội CT1.2 và CT2 (CT2.1, CT2.2, CT2.3), Dự án Xây dựng nhà ở cho lực lượng vũ trang Công an nhân dân tại ô đất C3-ODK3 và C3-ODK4, phường Yên Sở, thành phố Hà Nội;', { indent: FL, align: J }),
  P('Căn cứ tiến độ thi công kết cấu thực tế tại Công trường.', { indent: FL, align: J }),
  P('Trong thời gian hai bên hoàn thiện thương thảo, ký kết hợp đồng thi công hệ thống cơ điện, Công ty CP Đầu tư Xây dựng và Kỹ thuật VNCN E&C có chủ trương giao Quý Công ty chuẩn bị và triển khai công tác đặt chờ cơ điện trong kết cấu theo tiến độ thi công kết cấu, bảo đảm không phải khoan, cắt kết cấu sau này. Đề nghị Quý Công ty thực hiện các nội dung sau:', { indent: FL, align: J, before: 60 }),
  ...items.map(([t, b]) => P(`**${t}:** ${b}`, { numbering: { reference: 'cv', level: 0 }, align: J })),
  P('Đề nghị Quý Công ty gửi kế hoạch triển khai, danh sách nhân sự và bản vẽ đặt chờ cho các sàn sắp thi công về Ban chỉ huy công trường Yên Sở trước ngày [……]/[……]/2026.', { indent: FL, align: J, before: 60 }),
  P('Khối lượng đặt chờ được tính trong giá trị hợp đồng thi công hệ thống cơ điện ký kết giữa hai bên; văn bản này không làm phát sinh chi phí, nghĩa vụ nào khác của Công ty.', { indent: FL, align: J }),
  P('Rất mong nhận được sự phối hợp của Quý Công ty.', { indent: FL, align: J }),
  P('Trân trọng./.', { indent: FL, align: J, after: 240 }),
  sign,
];

const doc = new Document({
  creator: 'BCH Yên Sở', title: 'CV chuẩn bị thi công cơ điện – KD',
  styles: { default: { document: { run: { font: 'Times New Roman', size: 24 } } } },
  numbering,
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1701, right: 1134 } } }, children }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
