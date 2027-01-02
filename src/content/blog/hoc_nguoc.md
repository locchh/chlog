---
title: "Học ngược một ngôn ngữ lập trình"
description: "AI viết được code của hầu hết ngôn ngữ. Vậy học một ngôn ngữ mới thế nào cho nhanh mà không mất nền tảng? Một bảng nguồn chính thức, một công thức bốn bước và câu trả lời cho sáu lo lắng thường gặp."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: true
dense: true
---

AI viết được code của hầu hết ngôn ngữ. Nhưng muốn làm việc thật với một ngôn ngữ mới, bạn vẫn phải hiểu nó. Cách học cũ là đọc từng trang tài liệu, rồi từng trang thư viện. Bây giờ có quá nhiều thư viện, không ai đọc hết được.

Vậy học thế nào cho nhanh mà không mất nền tảng? Tôi bắt đầu từ nguồn chính thức, rồi đi ngược từ code thật về nền tảng.

## Nguồn chính thức của 12 ngôn ngữ

Học ngôn ngữ nào cũng cần nguồn chính thức trước. Không có nó, bạn không biết AI nói đúng hay sai. Bảng này xếp theo số developer đang dùng.

| Ngôn ngữ | Dùng để làm gì | Dev dùng / Tin tuyển | Tài liệu | Mã nguồn | Diễn đàn | Video |
|---|---|---|---|---|---|---|
| **JavaScript** | Trang web, backend (Node.js) | 62,0% / 3,1% | [Chuẩn ECMAScript](https://tc39.es/ecma262/) | [V8](https://github.com/v8/v8) | [TC39](https://es.discourse.group/) | [Xem](https://youtu.be/TdJrj8Up9Hk) |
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

- **Dev dùng** là phần trăm developer đã làm nhiều với ngôn ngữ đó trong năm qua, theo [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/technology/data). Số của Pascal là số của Delphi.
- **Tin tuyển** là phần trăm tin tuyển dụng có nhắc đến ngôn ngữ đó, theo [SeekerScore, tháng 7/2026](https://www.seekerscore.com/blog/most-requested-programming-languages-2026). Số này tính trên mọi ngành nghề, không chỉ lập trình.
- **SQL** không có một mã nguồn chung, nên tôi chọn PostgreSQL và SQLite.
- **Video** của kênh Người Thành Công kể ngôn ngữ đó ra đời như thế nào. Dấu – nghĩa là tôi chưa có số liệu hoặc video.

Bảng này cho biết tìm ở đâu. Nhưng mỗi nguồn có rất nhiều trang, nên câu hỏi tiếp theo là học cái gì trước.

## Công thức học ngược

> **Code thật → Pattern → Tự làm → Vì sao**

Cách cũ đi từ nền tảng đến cú pháp, đến thư viện, rồi mới đến dự án. Học ngược bắt đầu từ code thật và kết thúc ở nền tảng. Tôi dùng Go làm ví dụ cho cả bốn bước.

### 1. Code thật

Mở tài liệu chính thức trong bảng, rồi chọn vài repo tiêu biểu trong lĩnh vực bạn muốn làm. Với Go, tôi chọn sáu repo: [GitHub CLI](https://github.com/cli/cli), [Docker CLI](https://github.com/docker/cli), [Prometheus](https://github.com/prometheus/prometheus), [Gin](https://github.com/gin-gonic/gin), [etcd](https://github.com/etcd-io/etcd) và [Hugo](https://github.com/gohugoio/hugo).

### 2. Pattern

Đừng đọc các repo đó từ đầu đến cuối. Hãy nhờ AI viết một script đếm xem cái gì lặp lại nhiều nhất. **Cái gì lặp lại thì học, cái gì hiếm thì tra.**

Thư viện chuẩn của Go có hơn 1.600 hàm. Trong sáu repo này, chỉ **12 hàm** đã chiếm một nửa số lần gọi, và 77 hàm chiếm 80%. Đây là ba hàm đứng đầu:

| Hàm | Dùng để làm gì | Số lần gọi |
|---|---|---|
| `fmt.Errorf` | Tạo lỗi có kèm thông tin | 4.950 |
| `fmt.Sprintf` | Ghép chuỗi theo mẫu | 1.932 |
| `errors.New` | Tạo một lỗi mới | 1.573 |

Hai trong ba hàm này dùng để tạo lỗi. Vậy thứ nên học trước trong Go là cách xử lý lỗi.

### 3. Tự làm

Tự viết pattern đó trong một chương trình nhỏ của mình. AI chỉ góp ý, không viết hộ. Ví dụ, đây là cách Go báo lỗi khi không đọc được file:

```go
data, err := os.ReadFile(path)
if err != nil {
	return fmt.Errorf(
		"đọc file: %w", err)
}
```

Đừng bỏ bước này. Trong [một nghiên cứu với 52 developer](https://arxiv.org/abs/2601.20245v3) học một thư viện mới, nhóm dùng AI có điểm kiểm tra thấp hơn nhóm tự làm. Tôi viết thêm về việc tự gõ code trong bài [How to learn?](/chlog/blog/how_to_learn/).

### 4. Vì sao

Hỏi "vì sao họ viết như vậy?" cho đến khi chạm nền tảng. Bạn có thể hỏi AI, nhưng câu trả lời phải khớp với tài liệu chính thức.

Vì sao code Go tạo lỗi nhiều như thế? [Tài liệu của Go](https://go.dev/doc/faq#exceptions) trả lời: Go cố ý không có `try-catch`, vì họ cho rằng nó làm code rối. Trong Go, hàm trả lỗi về như một giá trị, và nơi gọi hàm phải kiểm tra. Đó là một nền tảng của Go, và bạn gặp nó ngay từ hàm được gọi nhiều nhất.

Xong bốn bước, lấy pattern tiếp theo và làm lại. Đây là cách của tôi, chưa có nghiên cứu nào kiểm chứng cả công thức.

## Công thức trả lời những lo lắng nào

Học một ngôn ngữ trong lúc AI viết code nhanh hơn mình thì nhiều người thấy lo. Một developer mới đi làm kể rằng [deadline quá gấp nên phải dùng AI](https://news.ycombinator.com/item?id=50210502), và không học được kinh nghiệm thật. Mỗi lo lắng dưới đây ứng với một bước trong công thức.

| Lo lắng | Bước trả lời |
|---|---|
| Bắt đầu từ đâu? | **Code thật:** tài liệu chính thức và vài repo tiêu biểu |
| Quá nhiều thư viện, không thể học từng trang? | **Pattern:** học cái lặp lại, tra cái hiếm |
| Còn cần nhớ cú pháp không? | **Pattern:** cái hay gặp thì nhớ, còn lại thì tra |
| Không có thời gian? | **Pattern:** học ít hơn, chỉ học cái dùng nhiều |
| Sợ mất kỹ năng? | **Tự làm:** tự viết lại pattern, AI chỉ góp ý |
| AI sai, hoặc [bịa tên thư viện](https://news.ycombinator.com/item?id=44810695)? | **Vì sao:** so với tài liệu chính thức trước khi tin |

Tuần này, bạn có thể thử với một ngôn ngữ trong bảng: chọn một repo, nhờ AI đếm, rồi học năm thứ đứng đầu.
