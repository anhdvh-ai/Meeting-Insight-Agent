# Meeting Minutes — Monthly CEO Review: Soundbox Deployment
**Ngày họp:** 29/05/2025 | **Ngày tạo:** 13/06/2026

---

### 1. Meeting Metadata

| Field | Value |
|---|---|
| Tên cuộc họp | Monthly CEO Review — Soundbox Deployment |
| Ngày họp | 29/05/2025 |
| Thời lượng | ~70 phút |
| Loại cuộc họp | Monthly Review |
| Người chủ trì | Chi (CEO) |
| Người tham dự | Chi (CEO) · Tuấn Anh (Head SMEX – Biz Soundbox) · Quốc Anh (Head PO) · Jason (Online Sales – FB/TikTok/Shopee) · Sang (PO Lead) · Tân Phôi Ngọc (ME – MB/MN/CTV) · Hạ Anh (SnP) · Lộc (MKT) · Sơn (Biz Solution) |
| Được đề cập (ngoài danh sách) | Anh Quý (Head CS – tiên phong AI adoption) · Tín (PO – dưới Quốc Anh) · Nhơn, Hiếu (PO – dưới Sang) |

---

### 2. Executive Summary

Cuộc họp monthly giữa CEO và các team leads xoay quanh 3 chủ đề chính:

**Chủ đề 1 — Active Merchant Metrics:** CEO phát hiện chỉ số active merchant bị thiếu trong memo tuần trước. Sơn xác nhận nguyên nhân là lỗi copy-paste từ file internal sang official — không phải do dữ liệu thiếu. Retention rate hiện tại: kênh VPBank ~60% (A30–A90), cohort A330 ~70%. Metric này là phần bắt buộc trong mọi memo và cần đảm bảo không bị drop.

**Chủ đề 2 — Merchant Settlement Behavior:** Thảo luận về hành vi thanh toán của merchant liên quan đến retention. Có 2 nhóm merchant với nhu cầu khác nhau: nhóm muốn settlement về ví ngay (sợ thuế, cần cảm giác tiền thật) và nhóm muốn gom cuối ngày để đối soát. Team cần xác định rõ segment nào để prioritize trước. Mục tiêu cuối vẫn là MC lending — merchant retention là chỉ số proxy quan trọng.

**Chủ đề 3 — AI Adoption Project:** Team đã ký kick-off project AI adoption cross-function (biz, designer, dev, QC) với 2 track: AI in coding và optimize sprint. Target demo tuần 3 tháng 6. CEO đồng ý với hướng đi nhưng đặt điều kiện rõ về ownership, scope (không all-hands), chiến lược ship MVP trước — polish sau khi validate user adoption. CEO cảnh báo về QC bottleneck và lo ngại plan thiếu milestone cụ thể.

---

### 3. Nội dung thảo luận chi tiết

---

#### 3.1 Active Merchant Metrics — Lỗi thiếu dữ liệu trong memo

**Vấn đề được nêu:**
CEO Chi phát hiện chỉ số active merchant không có trong memo được gửi hôm trước và hỏi nguyên nhân.

**Giải trình của Sơn:**
- Nguyên nhân: dữ liệu bị missed trong quá trình **copy-paste từ file internal sang file official** — không phải do dữ liệu không tồn tại.
- Sáng hôm họp mới xác nhận được nguyên nhân sau khi hỏi lại team.
- Đây là phần **luôn luôn được include trong tất cả các memo** — CEO đã quen với việc thấy nó.

**Số liệu retention tại thời điểm họp:**

| Cohort | Kênh | Retention Rate |
|---|---|---|
| A30 / A60 / A90 | VPBank | ~60% |
| A330 | Tổng hợp | ~70% |

> Lưu ý: Retention phụ thuộc từng kênh — không nên nhìn một con số chung. VPBank được dùng làm ví dụ minh họa.

**Kết luận:**
- Lỗi đã được xác định, không ảnh hưởng đến số liệu thực tế.
- Cần fix quy trình để đảm bảo section này không bị drop ở các lần sau.
- Metric active merchant là chỉ số **proxy trực tiếp** cho mục tiêu MC lending của team.

---

#### 3.2 Merchant Settlement Behavior — Hành vi thanh toán & Tác động đến Retention

**Bối cảnh thảo luận:**
Team thảo luận về lý do một số nhóm merchant chưa adopt hoặc churn — dẫn đến câu hỏi về cách merchant muốn nhận tiền.

**Hai nhóm merchant được xác định:**

| Nhóm | Đặc điểm | Nhu cầu Settlement | Lý do |
|---|---|---|---|
| **Nhóm A** (phổ biến hơn) | Merchant muốn tiền về ví ngay trong ngày | Same-day settlement | Sợ thuế; cần cảm giác "tiền thật" trong tay — tâm lý sở hữu |
| **Nhóm B** (merchant vùng xa / quy mô lớn hơn) | Chấp nhận gom cuối ngày | End-of-day batch settlement | Để đối soát dễ hơn; đã quen với mô hình này |

**Insight chính từ Sơn:**
- Merchant **không muốn mình giữ tiền của họ** — dù chỉ nửa ngày. Điều này không liên quan đến lãi suất mà là **tâm lý**: tiền trong ví cảm giác "thật" hơn tiền đang được giữ hộ.
- Team đã thử thuyết phục merchant theo model giữ tiền → thất bại vì đúng vào vấn đề tâm lý này (anh Sang cũng xác nhận merchant rất sợ thuế).
- Nhóm B ban đầu cũng settle theo thời gian, sau đó nhận ra nhu cầu batch vì quy mô giao dịch lớn hơn.

**Điểm CEO nhấn mạnh về Retention & Marketing:**
- Marketing là **yếu tố then chốt** với retention — không chỉ là sản phẩm tốt là đủ.
- Cần theo dõi **số active merchant đang đi vào kênh** là bao nhiêu.
- Cần có **call-to-action** để merchant đi vào nhưng không nên quá ồn ào.
- Quan trọng hơn: focus vào **casting user** — theo dõi journey của merchant từ lúc mua đến lúc họ tự khám phá tính năng. Cách họ tự discover sẽ bền hơn là push.

**Câu hỏi cần làm rõ:**
- Segment nào (Nhóm A hay B) đang contribute nhiều hơn vào cohort A30/A90/A330?
- Nên prioritize giải quyết nhu cầu của segment nào trước để tối ưu retention?

---

#### 3.3 AI Adoption Project — Kick-off & Kế hoạch triển khai

**Trạng thái:**
Project đã được ký kick-off. Cross-function gồm: biz, designer, dev, QC.

**2 track chính:**

| Track | Mô tả |
|---|---|
| **Track 1: AI in Dev** | Dùng AI để speed up coding, design, và các bước trong product development |
| **Track 2: Optimize Sprint** | Tối ưu lại cách chạy sprint — handover tasks phù hợp cho AI |

**Kế hoạch triển khai:**
- Mỗi team break out theo từng đầu việc trong assessment.
- **Weekly cadence** để review assessment — thống nhất sprint có thay đổi gì, có thể handover task nào cho AI.
- **Milestone chính: Demo full luồng vào tuần 3 tháng 6** — từ biz lên spec → designer mockup → dev → QC — so sánh tốc độ với quy trình hiện tại.
- Nếu demo thành công → roll out cho các tính năng khác.

**Vai trò của Business team:**
- AI chỉ speed up phần execution (ideation → release) — **cần biz team phối hợp** để ensure merchant biết đến tính năng mới.
- Khi review lại full cycle: mới evaluate được AI adoption insertion có work hay không.
- Cần biz + MKT phối hợp go-to-market song song với product release.

**Quan điểm và điều kiện của CEO Chi:**

| Điều kiện | Nội dung |
|---|---|
| **Ownership rõ ràng** | CEO hỏi trực tiếp: *"Đứa nào đang own cái AI adoption motion đó?"* — chưa có câu trả lời rõ trong meeting |
| **Không all-hands** | Không nhất thiết mọi người đều học AI coding. Người nào cần thì dùng — kết quả riêng của họ là đủ. Không cần force toàn team |
| **Cảnh báo QC bottleneck** | Nếu chỉ apply AI cho coding: tốc độ code ship quá nhanh, QC không test kịp (chỉ 1 người), không có gì để collaborate. Bottleneck dịch chuyển sang QC thay vì được giải quyết |
| **Chiến lược ship** | Ship rough version nhanh để test: người ta có dùng không thôi. Không cần consistent hay polished. Nếu user dùng → mới đầu tư polish |
| **Test nội bộ trước** | Ưu tiên 1: test nội bộ. Ưu tiên 2: release ra ngoài |
| **Lo ngại scope creep** | CEO lo ngại plan đang đi vòng — cần milestone cụ thể, không được chỉ dừng ở visual/presentation |
| **Focus platform** | CEO không có nhu cầu test across platform — focus vào business define use case trước, cụ thể là **SME shop** |

**Hiện trạng AI tools theo team:**

| Team / Người | Tool đang dùng | Trạng thái |
|---|---|---|
| Designer | Codex (ChatGPT) | Đang dùng |
| PO | [Cloud tool - chưa xác nhận tên] | Đang dùng, có thể cần đổi |
| Anh Quý (Head CS) | 2 tools khác nhau | Đang trial, tiên phong |
| Team UIPress | Plimberry (priority framework) | Đã thử |
| Dev | Đang trial AI for code (2 bạn) | Quality output chưa đủ ok |
| QC | Chưa có tool phù hợp | Manus AI chưa chạy được local |

**Model quản lý tools & budget:**
- Mỗi cá nhân tự define tool cần dùng + token budget → propose lên.
- Team aggregate và có thể cấp budget per person luôn (theo đề xuất CEO).

**Challenge lớn nhất:**
- Thiếu tài liệu/seminar về AI-assisted QC và AI cho designer.
- ZaloPay design system (zerobase) đang được dùng nhưng không có đủ tài liệu để team học cùng AI.
- Manus AI chưa chạy được trên local machine → QC không test được trong app.

---

### 4. Key Decisions

| Decision | Lý do | Impact | Trích dẫn |
|---|---|---|---|
| Fix quy trình memo để active merchant metrics không bị drop | Lỗi copy-paste lặp lại sẽ ảnh hưởng đến độ tin cậy báo cáo | Quy trình nội bộ | *"bị missed trong quá trình copy-paste từ file internal... sang file official"* |
| Ưu tiên nghiên cứu segment merchant theo nhu cầu settlement trước | Nhu cầu khác nhau rõ ràng giữa 2 nhóm — không thể one-size-fits-all | Retention & product roadmap | *"mình muốn focus vào nhóm merchant nào, nhu cầu như thế nào để ưu tiên cover"* |
| Kick-off AI Adoption project cross-function | Speed up execution từ ideation đến release | Toàn bộ product + biz team | *"hôm qua cũng đã ký kick-off... cross-function với các team: biz, designer, dev và QC"* |
| Không apply AI all-hands — mỗi người define tool và nhu cầu riêng | Linh hoạt, tránh lãng phí training cost | Budget & adoption strategy | *"không nhất thiết mọi người đều phải apply AI cùng một cách"* |
| Ship MVP nhanh để test user adoption — polish sau | Tiết kiệm nguồn lực, validate trước khi đầu tư | Release strategy | *"mục tiêu mình test nhanh tính năng đó — người ta có dùng không thôi"* |
| Focus AI adoption vào SME shop use case trước | CEO không có nhu cầu test across platform | Scope control | *"chị không có nhu cầu [test across]... focus đến từ business define use case"* |

---

### 5. Action Items

| # | Task | Owner | Deadline | Priority | Status | Note |
|---|---|---|---|---|---|---|
| 1 | Fix quy trình memo: đảm bảo section active merchant metrics không bị drop khi chuyển internal → official | Sơn | ASAP | 🔴 High | Open | Đã xác định nguyên nhân — cần fix process, không chỉ fix một lần |
| 2 | Xác định rõ segment merchant cần prioritize: same-day settlement vs end-of-day batch — và map với cohort A30/A90/A330 | ⚠️ TBD (Sang / Tuấn Anh) | ⚠️ Not Specified | 🔴 High | Open | Kết quả ảnh hưởng đến retention strategy và product roadmap |
| 3 | Assign owner rõ ràng cho AI adoption motion | ⚠️ TBD | Tuần tới | 🔴 High | Open | CEO hỏi trực tiếp trong meeting — chưa có câu trả lời ⚠️ |
| 4 | Demo full luồng AI adoption (biz spec → design → dev → QC) | Sơn / Cross-function team | Tuần 3 tháng 6/2025 | 🔴 High | Open | Milestone quyết định có roll out sang tính năng khác không |
| 5 | Thiết lập weekly cadence review AI adoption assessment | Sơn | Ngay sau kick-off | 🔴 High | Open | Review sprint changes + handover opportunities hàng tuần |
| 6 | Business + MKT phối hợp go-to-market cho tính năng mới song song với product release | ⚠️ TBD (Biz / Lộc MKT) | Trước demo tuần 3/6 | 🔴 High | Open | Cần biz team ensure merchant biết đến tính năng để evaluate AI adoption có work không |
| 7 | Từng cá nhân define AI tool cần dùng + token budget → propose lên team | Tất cả team members | ⚠️ Not Specified | 🟡 Medium | Open | Team aggregate → có thể cấp budget per person |
| 8 | Tổng hợp AI tools & token budget từ toàn team | Sơn | Sau khi nhận propose từ các team | 🟡 Medium | Open | — |
| 9 | Theo dõi Manus AI update — khi nào chạy được local để QC test trong app | ⚠️ TBD | ⚠️ Not Specified | 🟡 Medium | Open | Hiện tại Manus chưa chạy được local |
| 10 | Xây dựng cơ chế theo dõi merchant discovery journey (casting users) | ⚠️ TBD (MKT / SnP) | ⚠️ Not Specified | 🟡 Medium | Open | Theo chỉ đạo CEO: cần track cách merchant tự khám phá tính năng — quan trọng hơn push quảng cáo |

---

### 6. Stakeholder Summary

| Người | Vai trò | Đóng góp chính trong meeting |
|---|---|---|
| Chi | CEO | Phát hiện lỗi memo; đặt điều kiện rõ cho AI adoption (owner, scope, ship strategy); cảnh báo QC bottleneck; nhấn mạnh vai trò marketing trong retention; lo ngại plan AI đi vòng |
| Sơn | Biz Solution | Giải trình lỗi memo + retention data; trình bày AI adoption plan; chia sẻ merchant settlement insights; update AI tools landscape |
| Sang | PO Lead | Được đề cập trong bối cảnh merchant settlement — xác nhận merchant sợ thuế |
| Anh Quý | Head CS | Được đề cập: tiên phong dùng AI (2 tools), team UIPress của anh đã thử plimberry priority |
| Các thành viên khác | — | Không được capture đủ trong transcript hiện có |

---

### 7. Risks & Blockers

| # | Risk / Blocker | Likelihood | Impact | Suggested Mitigation |
|---|---|---|---|---|
| 1 | **QC Bottleneck**: AI chỉ apply cho coding → tốc độ ship vượt capacity QC (1 người, không có tool collaborate) | High | High | Apply AI cho QC song song; hoặc ship MVP không cần full QC khi test nội bộ |
| 2 | **Thiếu owner AI adoption** — CEO đã hỏi trực tiếp, chưa có câu trả lời | High | High | Assign owner cụ thể trong tuần tới |
| 3 | **Merchant settlement mismatch** — model hiện tại không phù hợp với tâm lý sở hữu tiền của merchant → ảnh hưởng trực tiếp đến retention | High | High | Segment merchant theo nhu cầu; ưu tiên same-day settlement cho nhóm A |
| 4 | **Plan AI adoption thiếu milestone** — CEO lo ngại đi vòng | Medium | High | Define clear milestones sau demo tuần 3/6; mỗi weekly review phải ra quyết định cụ thể |
| 5 | **Thiếu tài liệu AI** cho QC và designer — không có đủ seminar/resources để team học | Medium | Medium | Tham khảo cách Zalo đang làm; tổ chức internal sharing session |
| 6 | **Manus AI chưa chạy local** → QC không test được trong app | Medium | Medium | Theo dõi update; dùng tool khác trong thời gian chờ |
| 7 | **Retention metric bị drop khỏi memo** — lỗi quy trình có thể tái diễn | Medium | Medium | Fix process copy-paste; checklist trước khi gửi memo |

---

### 8. Follow-up Meeting

| Field | Value |
|---|---|
| Cần họp tiếp? | Có |
| Thời gian dự kiến | Tuần 3 tháng 6/2025 (demo AI adoption) + Weekly AI review cadence |
| Agenda sơ bộ | (1) Demo full luồng AI adoption; (2) Review assessment từng team; (3) Quyết định roll out hay không; (4) Update merchant segment analysis |
| Người cần tham dự | Sơn, Quốc Anh, team dev, designer, QC; CEO nếu cần sign-off |

---

### 9. Memo for Management

---

**SUBJECT:** Meeting Summary – Monthly CEO Review: Soundbox Deployment | 29/05/2025

**TO:** Ban Lãnh đạo

**FROM:** Chief of Staff

**DATE:** 13/06/2026

---

**Overview**

Buổi họp monthly ngày 29/05 xoay quanh 3 vấn đề: (1) làm rõ lỗi thiếu chỉ số active merchant trong memo tuần trước, (2) phân tích hành vi settlement của merchant và tác động đến retention, (3) kick-off project AI adoption cross-function. CEO đồng ý với hướng AI adoption và đưa ra các điều kiện rõ về ownership, scope và chiến lược ship.

**Key Decisions**

- Lỗi memo đã được xác định (copy-paste) — cần fix quy trình, không để tái diễn.
- Merchant có 2 nhóm nhu cầu settlement khác nhau — cần segment và prioritize trước khi build.
- AI Adoption kick-off: 2 track (AI in dev + optimize sprint) — demo tuần 3/6.
- Không all-hands AI: mỗi người define tool riêng, propose budget lên.
- Ship MVP để test adoption — không cần polished; test nội bộ trước, release sau.

**Actions Required**

- **Fix quy trình memo active merchant** — Owner: Sơn | Deadline: ASAP | Priority: 🔴 High
- **Assign owner AI adoption motion** — Owner: ⚠️ TBD | Deadline: Tuần tới | Priority: 🔴 High
- **Phân tích segment merchant settlement** và map với cohort retention — Owner: ⚠️ TBD (Sang/Tuấn Anh) | Priority: 🔴 High
- **Demo full luồng AI adoption** — Owner: Sơn / Cross-function | Deadline: Tuần 3 tháng 6 | Priority: 🔴 High
- **Business + MKT go-to-market cho tính năng mới** — Owner: ⚠️ TBD | Deadline: Trước demo | Priority: 🔴 High

**Risks**

- QC bottleneck nếu chỉ apply AI cho coding — code ship nhanh hơn QC test được.
- Chưa có owner AI adoption — CEO đã hỏi trực tiếp, chưa có người nhận.
- Merchant settlement mismatch với model hiện tại → ảnh hưởng retention trực tiếp.

**Next Steps**

- Tuần tới: Assign owner AI adoption.
- Tuần 3/6: Demo full luồng AI adoption.
- Ongoing: Weekly cadence review AI adoption; song song phân tích merchant segment.

---

> 💡 *Nếu cần bản Memo bằng tiếng Anh, vui lòng yêu cầu.*
