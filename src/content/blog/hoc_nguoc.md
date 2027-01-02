---
title: "Học ngược một ngôn ngữ lập trình"
description: "AI làm cho code không còn khan hiếm, nên viết được code không còn chứng tỏ là hiểu ngôn ngữ. Học ngược bắt đầu từ code thật và kết thúc ở nền tảng."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: true
dense: true
---

Cách học một ngôn ngữ lập trình gần như không đổi trong nhiều năm: khái niệm cơ bản trước, rồi cú pháp, rồi thư viện, và cuối cùng mới đến dự án thật.

Cách học này dựa trên một giả định: **viết code là việc khó**. Muốn có một chương trình chạy được, người viết phải hiểu ngôn ngữ trước. Vì vậy, viết được code là một thước đo khá tốt cho việc hiểu.

AI làm giả định này không còn đúng. Một người chưa học Go ngày nào vẫn có thể có một chương trình Go chạy được. Code không còn khan hiếm, nhưng sự hiểu biết thì vẫn khan hiếm. Khi chương trình hỏng, vẫn cần một người hiểu nó.

Nói cách khác, viết được code chỉ là một **thước đo gián tiếp**. Mục tiêu thật là **nền tảng**: hiểu vì sao ngôn ngữ hoạt động như vậy. Tôi mượn cách nhìn này từ bài nói [Math 2.0](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf) của Terence Tao. Ông lập luận tương tự về việc giải toán, khi AI giải được ngày càng nhiều bài.

Cách cũ vẫn đi đến mục tiêu đó, nhưng chậm. Code thật đến sau cùng, trong khi thư viện bây giờ nhiều đến mức không ai học hết được. Câu hỏi là làm sao sớm vào được việc thật mà vẫn có nền tảng. Đề xuất của tôi là đảo chiều học, gọi là **học ngược**:

<p style="text-align: center">Cách cũ: Khái niệm → Cú pháp → Thư viện → Code thật<br/><strong>Học ngược: Code thật → Pattern → Tự làm → Vì sao</strong></p>

<p style="text-align: center"><em>Hai chiều học một ngôn ngữ. Học ngược gặp code thật ở bước đầu, thay vì bước cuối.</em></p>

Học theo chiều này cần hai thứ: một nguồn để đối chiếu những gì AI nói, và một cách chọn thứ nên học trước. Hai phần tiếp theo nói về hai thứ đó.

## Nguồn chính thức của 12 ngôn ngữ

Code của AI có thể chạy được mà vẫn sai. Lời giải thích của AI có thể hợp lý mà vẫn sai. Vì vậy, người học cần một nguồn không phụ thuộc vào AI. Nguồn đó do chính những người làm ra ngôn ngữ duy trì, gồm **tài liệu** và **mã nguồn** của ngôn ngữ.

<div align="center">

| Ngôn ngữ | Dùng để làm gì | Dev dùng / Tin tuyển | Tài liệu | Mã nguồn | Diễn đàn | Video |
|---|---|---|---|---|---|---|
| **JavaScript** | Trang web, backend (Node.js) | 62,0% / 3,1% | [Chuẩn ECMAScript](https://tc39.es/ecma262/) | [V8](https://github.com/v8/v8) | [TC39](https://es.discourse.group/) (bàn về chuẩn) | [Xem](https://youtu.be/TdJrj8Up9Hk) |
| **SQL** | Truy vấn cơ sở dữ liệu | 58,4% / 7,7% | [PostgreSQL Docs](https://www.postgresql.org/docs/) | [PostgreSQL](https://github.com/postgres/postgres), [SQLite](https://github.com/sqlite/sqlite) | [PostgreSQL Lists](https://lists.postgresql.org/) | – |
| **Python** | AI, dữ liệu, tự động hóa | 58,0% / 10,7% | [Python Docs](https://docs.python.org) | [CPython](https://github.com/python/cpython) | [Python Discuss](https://discuss.python.org/) | [Xem](https://youtu.be/d81BcsZmAW4) |
| **TypeScript** | Ứng dụng web lớn, JavaScript có kiểu dữ liệu | 43,8% / 2,6% | [TypeScript Docs](https://www.typescriptlang.org/docs/) | [TypeScript](https://github.com/microsoft/TypeScript) | [Cộng đồng TypeScript](https://www.typescriptlang.org/community/) | – |
| **Java** | Phần mềm doanh nghiệp, Android | 27,6% / 4,4% | [Dev.java](https://dev.java/) | [OpenJDK](https://github.com/openjdk/jdk) | [Stack Overflow](https://stackoverflow.com/questions/tagged/java) | [Xem](https://youtu.be/8kEfqi5okKQ) |
| **C#** | Ứng dụng Windows, web, game (Unity) | 27,1% / 1,5% | [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/) | [Roslyn](https://github.com/dotnet/roslyn) | [Cộng đồng .NET](https://dotnet.microsoft.com/en-us/platform/community) | [Java vs .NET](https://youtu.be/2PUPH0wigsU) |
| **C++** | Game, trình duyệt, phần mềm cần tốc độ | 24,3% / 2,7% | [ISO C++](https://isocpp.org/) | [LLVM/Clang](https://github.com/llvm/llvm-project), [GCC](https://github.com/gcc-mirror/gcc) | [ISO C++](https://isocpp.org/std/forums) | [Xem](https://youtu.be/i76xPeDr8QA) |
| **C** | Hệ điều hành, thiết bị nhúng | 21,8% / – | [ISO C (WG14)](https://www.open-std.org/jtc1/sc22/wg14/) | [GCC](https://github.com/gcc-mirror/gcc), [LLVM/Clang](https://github.com/llvm/llvm-project) | [Stack Overflow](https://stackoverflow.com/questions/tagged/c) | – |
| **Rust** | Phần mềm hệ thống, công cụ dòng lệnh | 18,0% / 0,7% | [The Rust Book](https://doc.rust-lang.org/book/) | [rust](https://github.com/rust-lang/rust) | [Rust Users](https://users.rust-lang.org) | [Xem](https://youtu.be/LAy7EfGF_1w) |
| **PHP** | Website, WordPress | 17,7% / – | [PHP Docs](https://www.php.net/docs) | [php-src](https://github.com/php/php-src) | [Cộng đồng PHP](https://www.php.net/support.php) | [Xem](https://youtu.be/ozTMD4KxqPY) |
| **Go** | Cloud, backend (Docker, Kubernetes) | 16,5% / – | [Go Docs](https://go.dev/doc/) | [go](https://github.com/golang/go) | [Go Forum](https://forum.golangbridge.org/) | [Xem](https://youtu.be/iN69QnqCp4M) |
| **Pascal** | Dạy lập trình, ứng dụng desktop | 1,9% / – | [Free Pascal](https://www.freepascal.org/docs.html) | [Free Pascal](https://gitlab.com/freepascal.org/fpc/source) | [Lazarus](https://forum.lazarus.freepascal.org/) | [Xem](https://youtu.be/UI0PX0-M6wg) |

</div>

<p style="text-align: center"><em>Nguồn chính thức của 12 ngôn ngữ, xếp theo tỷ lệ developer đang dùng. Dấu – là chỗ chưa có số liệu hoặc video.</em></p>

Hai con số trong bảng dùng để chọn ngôn ngữ. **Dev dùng** là tỷ lệ developer đã làm nhiều với ngôn ngữ đó trong năm qua, theo [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/technology/data). Với Pascal, đây là số của Delphi, một ngôn ngữ phát triển từ nó. **Tin tuyển** là tỷ lệ tin tuyển dụng nhắc đến ngôn ngữ đó, theo [SeekerScore tháng 7/2026](https://www.seekerscore.com/blog/most-requested-programming-languages-2026). Số này nhỏ hơn nhiều vì nó tính trên mọi ngành nghề.

JavaScript, SQL, C và C++ không có một mã nguồn duy nhất, nên bảng dẫn những bản phổ biến. Các video đều của kênh Người Thành Công, kể về lịch sử của từng ngôn ngữ.

Bảng này cho biết tra ở đâu, nhưng không cho biết nên học gì trước. Đó là việc của công thức.

## Công thức đi từ code thật về nền tảng

<p style="text-align: center"><strong>Code thật → Pattern → Tự làm → Vì sao</strong></p>

Công thức này dành cho người đã biết một ngôn ngữ và muốn học thêm một ngôn ngữ bất kỳ. Để cụ thể, tôi lấy Go làm ví dụ và theo một pattern duy nhất qua cả bốn bước.

### Chọn code thật cùng lĩnh vực

**Code thật** là code của sản phẩm đang có người dùng. Nó không được viết để dạy, nên nó cho thấy ngôn ngữ thật sự được dùng như thế nào. Nhiều sản phẩm để code công khai trên GitHub, mỗi dự án là một **repo**. Người học nên chọn vài repo cùng lĩnh vực với việc mình muốn làm, vì mỗi lĩnh vực dùng ngôn ngữ theo một cách khác nhau.

Với Go, ví dụ này lấy sáu repo về công cụ dòng lệnh và backend: [GitHub CLI](https://github.com/cli/cli), [Docker CLI](https://github.com/docker/cli), [Prometheus](https://github.com/prometheus/prometheus), [Gin](https://github.com/gin-gonic/gin), [etcd](https://github.com/etcd-io/etcd) và [Hugo](https://github.com/gohugoio/hugo). Dưới đây là [một đoạn trong GitHub CLI](https://github.com/cli/cli/blob/dfdeb21ac541c614fa420a4ebff074904793255e/internal/skills/installer/installer.go#L324-L327), được ngắt dòng cho dễ đọc:

```go
content, err := os.ReadFile(p)
if err != nil {
	return fmt.Errorf(
		"could not read %s: %w",
		p, err)
}
```

Đoạn này đọc một file. Hàm `os.ReadFile` trả về hai giá trị: nội dung file và lỗi. Trong Go, `err` là lỗi và `nil` là không có gì, nên `if err != nil` nghĩa là "nếu có lỗi". Khi đó, `fmt.Errorf` tạo ra một lỗi mới, với `%s` là tên file và `%w` là lỗi gốc.

Riêng repo này có hơn 3.000 dòng `if err != nil`. Không ai đọc hết được một repo lớn như vậy, nhưng cũng không cần. Những gì lặp lại đã cho biết nên bắt đầu từ đâu.

### Đếm để tìm pattern

**Pattern** là thứ lặp lại nhiều lần trong code thật. Nguyên tắc ở bước này là: cái gì lặp lại thì học, cái gì hiếm thì tra. [Bài về cách học của MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Soft_skills/Research_and_learning) cũng cho rằng học pattern quan trọng hơn học nhiều cú pháp, nhưng không nói nên học pattern nào trước.

Câu hỏi đó trả lời được bằng cách đếm. Nếu hỏi thẳng AI, nó có thể đoán. Cách chắc hơn là yêu cầu nó viết một script để đếm trên code thật, rồi đếm tay vài file để kiểm tra script:

```text
Viết script tải các repo này
về rồi đếm: hàm nào trong thư
viện chuẩn của Go được gọi
nhiều nhất. Bỏ qua file test
và code do máy sinh ra.
```

Thư viện chuẩn là những hàm có sẵn khi cài Go. Có hơn 1.600 hàm như vậy. Trong sáu repo trên, **12 hàm chiếm một nửa số lần gọi**. Ba hàm đứng đầu là `fmt.Errorf`, `fmt.Sprintf` và `errors.New`, và hai trong ba hàm đó dùng để tạo ra lỗi.

Kết quả này khớp với hơn 3.000 dòng `if err != nil` ở trên. Với Go, thứ nên học đầu tiên là cách xử lý lỗi.

### Tự làm lại pattern đó

**Tự làm** là viết lại pattern mà không nhìn code mẫu và không nhờ AI viết. Trước đó, đọc đoạn mẫu cho đến khi giải thích được từng dòng, có thể hỏi AI hoặc tra tài liệu. Với Go, bài tập là viết một hàm đọc file, trả lỗi về nếu không đọc được, rồi gọi hàm đó và in lỗi ra. Khung chương trình có sẵn trong [bài bắt đầu của Go](https://go.dev/doc/tutorial/getting-started).

Viết xong mới đưa cho AI góp ý. Thứ tự này có lý do. Trong [một nghiên cứu với 52 developer](https://arxiv.org/abs/2601.20245v3) học một thư viện mới, nhóm dùng AI làm bài kiểm tra kém hơn nhóm tự làm, rõ nhất ở các câu về tìm lỗi. Bài [How to learn?](/chlog/blog/how_to_learn/) nói kỹ hơn về cách viết trước, sửa sau.

### Hỏi vì sao để về nền tảng

**Vì sao** là câu hỏi về lý do ngôn ngữ được làm như vậy. Một người viết đúng pattern mà chưa trả lời được câu này thì mới chỉ bắt chước. Với Go, câu hỏi khá tự nhiên: Python và Java gom lỗi lại xử lý bằng `try`, gọi là exception, vậy vì sao Go bắt kiểm tra từng lần?

Câu trả lời nằm trong nguồn chính thức. Tài liệu của Go có đúng mục này: [Why does Go not have exceptions?](https://go.dev/doc/faq#exceptions) Theo nhóm làm Go, exception làm code rối, và khiến người viết coi những lỗi bình thường, như không mở được file, là chuyện bất thường. Vì vậy trong Go, lỗi là một giá trị bình thường. Hàm trả nó về, và nơi gọi hàm phải tự kiểm tra.

Đây chính là nền tảng mà cách cũ dạy ở đầu. Khác biệt là bây giờ người học gặp nó khi đã có câu hỏi. Sau đó, quay lại danh sách đã đếm, lấy pattern tiếp theo và lặp lại. Mỗi vòng thêm một phần nền tảng.

## Trả lời sáu điều còn lo

Công thức này xuất phát từ những điều tôi lo khi học một ngôn ngữ mới. Dưới đây là sáu điều đó.

**Bắt đầu từ đâu?** Từ code thật. Riêng với người chưa từng viết code, code thật còn quá khó, và một khóa nhập môn như [CS50](https://cs50.harvard.edu/x/) của Harvard là điểm bắt đầu tốt hơn.

**Quá nhiều thư viện, học sao hết?** Không cần học hết. Thư viện cũng đếm được, vì mỗi repo có một file ghi nó dùng thư viện nào, như `go.mod` của Go hay `package.json` của JavaScript. Thư viện nào có ở nhiều repo thì học trước. Trong sáu repo Go ở trên, bốn repo dùng `cobra`, thư viện để làm công cụ dòng lệnh.

**Còn cần nhớ cú pháp không?** Không cần học thuộc. Cú pháp lặp lại nhiều sẽ tự nhớ sau vài lần viết. Cú pháp hiếm thì tra.

**Dùng AI có mất kỹ năng không?** Có thể, nếu để nó viết thay. Trong [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/ai), lý do phổ biến nhất để tránh dùng AI là sợ mất kỹ năng, hoặc sợ đang dạy AI để nó thay mình. Bước tự làm có trong công thức vì lý do này.

**AI nói sai thì sao?** Đối chiếu với nguồn chính thức, như ở bước cuối. Với thư viện thì cần cẩn thận hơn. [Một nghiên cứu năm 2024](https://arxiv.org/abs/2406.10279) thử 16 model, và model nào cũng có lúc đề xuất thư viện không tồn tại. Kẻ xấu có thể đăng ký đúng tên đó rồi đưa mã độc vào, nên phải kiểm tra trước khi cài.

**Không có thời gian thì sao?** Học ngay trong việc đang làm. [Một developer mới đi làm](https://news.ycombinator.com/item?id=50210502) kể rằng deadline quá gấp nên phải dùng AI, và không có được kinh nghiệm thật. Trong trường hợp đó, mỗi task một pattern là đủ: chọn một đoạn hay lặp lại mà mình chưa hiểu, tự viết lại, rồi hỏi vì sao.

Về phần AI, dùng nhiều hay ít không phải là vấn đề chính. Vấn đề là có hiểu hay không.

<div align="center">

| | Ít dùng AI | Dùng AI nhiều |
| --- | --- | --- |
| **Hiểu ít** | Mới bắt đầu | Phụ thuộc vào AI |
| **Hiểu nhiều** | Cách học cũ | **Học ngược** |

</div>

<p style="text-align: center"><em>Bốn vị trí của người học, phỏng theo bảng bốn ô trong bài nói của Tao.</em></p>

Hiểu ít không phải là điều xấu, vì ai cũng bắt đầu từ đó. Rủi ro xuất hiện khi hiểu ít đi cùng với dùng AI nhiều: code ra nhanh, nhưng không ai biết nó sai ở đâu. Học ngược nhằm đến ô còn lại, nơi vẫn dùng AI nhiều mà vẫn hiểu.

Đây là đề xuất của tôi, và tôi chưa thấy nghiên cứu nào kiểm chứng cả bốn bước. Nhưng nó dễ thử. Tuần này, chọn một ngôn ngữ trong bảng, đi một vòng với một pattern, và xem mình có trả lời được câu hỏi vì sao hay không.
