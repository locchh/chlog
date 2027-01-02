---
title: "Học ngược một ngôn ngữ lập trình"
description: "AI viết được code của hầu hết ngôn ngữ, nhưng bạn vẫn là người đọc và sửa code đó. Đây là một cách học ngôn ngữ mới, từ code thật đi ngược về nền tảng, kèm nguồn chính thức của 12 ngôn ngữ và sáu lo lắng thường gặp."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: true
dense: true
---

AI viết được code của hầu hết ngôn ngữ. Nhưng người đọc, sửa và chịu trách nhiệm cho code đó vẫn là bạn, nên bạn vẫn phải hiểu ngôn ngữ.

Vấn đề là học theo cách cũ thì quá lâu. Ví dụ, [một bài hướng dẫn của GeeksforGeeks](https://www.geeksforgeeks.org/blogs/steps-to-learn-and-master-a-programming-language/) đi từ nền tảng, đến phần nâng cao, đến luyện tập, rồi mới làm dự án. Bây giờ mỗi ngôn ngữ lại có thêm rất nhiều thư viện, không ai đọc hết được. Vậy học thế nào để sớm làm được việc mà không mất nền tảng?

Câu trả lời của tôi là **học ngược**: bắt đầu từ code thật và kết thúc ở nền tảng. Nhưng trước khi bắt đầu, bạn cần một chỗ đáng tin để kiểm tra những gì AI nói.

## Tra nguồn chính thức của 12 ngôn ngữ

Chỗ đáng tin đó là tài liệu chính thức và mã nguồn. Bảng này gom chúng cho 12 ngôn ngữ, xếp theo số developer đang dùng. Tôi thêm diễn đàn để bạn hỏi người thật, và video kể ngôn ngữ đó ra đời như thế nào.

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

- **Dev dùng** là phần trăm developer đã làm nhiều với ngôn ngữ đó trong năm qua, theo [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/technology/data). Pascal được tính qua Delphi, một ngôn ngữ phát triển từ Pascal.
- **Tin tuyển** là phần trăm tin tuyển dụng có nhắc đến ngôn ngữ đó, tính trên mọi ngành nghề, theo [SeekerScore tháng 7/2026](https://www.seekerscore.com/blog/most-requested-programming-languages-2026).
- **SQL** không có một mã nguồn chung, nên tôi chọn hai cơ sở dữ liệu phổ biến là PostgreSQL và SQLite.
- Dấu **–** nghĩa là tôi chưa có số liệu hoặc video. Các video đều của kênh Người Thành Công.

Có nguồn rồi, bạn vẫn chưa biết nên đọc trang nào trước. Công thức học ngược trả lời câu đó.

## Học ngược từ code thật về nền tảng

> **Code thật → Pattern → Tự làm → Vì sao**

Bốn bước dưới đây dùng chung một ví dụ là Go.

### Chọn repo giống việc bạn muốn làm

**Code thật** là code đang chạy trong một sản phẩm, không phải ví dụ trong sách. Chọn vài repo cùng lĩnh vực với việc bạn muốn làm, vì chúng dùng đúng những thứ bạn sẽ gặp.

Go hay được dùng cho công cụ dòng lệnh và backend, nên ví dụ này lấy sáu repo: [GitHub CLI](https://github.com/cli/cli), [Docker CLI](https://github.com/docker/cli), [Prometheus](https://github.com/prometheus/prometheus), [Gin](https://github.com/gin-gonic/gin), [etcd](https://github.com/etcd-io/etcd) và [Hugo](https://github.com/gohugoio/hugo).

### Đếm để biết nên học gì trước

Sáu repo đó có hàng nghìn file, nên đừng đọc từ đầu đến cuối. Tìm **pattern**, tức là những thứ lặp lại nhiều nhất. Cái gì lặp lại thì học, cái gì hiếm thì tra.

Nếu hỏi thẳng AI "hàm nào hay dùng nhất", nó có thể đoán. Vì vậy, bảo nó viết script để đếm trên code thật:

```text
Viết script đếm các hàm của
thư viện chuẩn trong những
repo này. Dùng parser của
ngôn ngữ, không dùng regex.
Bỏ file test và code tự sinh.
In 20 hàm được gọi nhiều nhất.
```

Thư viện chuẩn của Go có hơn 1.600 hàm, nhưng **12 hàm đã chiếm một nửa số lần gọi** trong sáu repo. Python cũng vậy. Trong sáu repo Django, Flask, FastAPI, Requests, Black và Scrapy, chỉ 9 hàm chiếm một nửa.

Hàm đứng đầu còn cho thấy nên học nền tảng nào trước. Với Go, đó là `fmt.Errorf`, hàm tạo ra một lỗi, nên học cách xử lý lỗi trước. Với Python, đó là `isinstance`, hàm kiểm tra kiểu của một giá trị, nên học về kiểu trước.

Repo khác sẽ cho danh sách khác. Đó là lý do bước chọn repo quan trọng.

### Tự viết lại trước khi hỏi AI

Biết nên học gì trước rồi thì phải **tự làm**: viết một chương trình nhỏ có dùng pattern đó. Với Go, đó có thể là chương trình đọc một file và báo lỗi khi không mở được. Phần chính chỉ có vài dòng:

```go
data, err := os.ReadFile(path)
if err != nil {
	return fmt.Errorf(
		"đọc file: %w", err)
}
```

Viết xong rồi mới nhờ AI góp ý, vì nhờ nó làm từ đầu thì bạn dễ học được ít hơn. Trong [một nghiên cứu với 52 developer](https://arxiv.org/abs/2601.20245v3) học một thư viện mới, nhóm dùng AI làm bài kiểm tra kém hơn nhóm tự làm, rõ nhất ở các câu về tìm lỗi. Tôi nói kỹ hơn về cách viết trước, sửa sau trong bài [How to learn?](/chlog/blog/how_to_learn/).

### Hỏi vì sao cho đến khi chạm nền tảng

Viết được đoạn code trên chưa có nghĩa là hiểu nó. Bước cuối là hỏi **vì sao** người ta viết như vậy, rồi tìm câu trả lời trong tài liệu chính thức.

Vì sao code Go có nhiều dòng `if err != nil` như thế? [Tài liệu của Go](https://go.dev/doc/faq#exceptions) trả lời: nhóm làm Go cho rằng `try-catch` làm code rối, nên Go không có nó. Một hàm trả lỗi về như một giá trị bình thường, và nơi gọi hàm tự kiểm tra.

Vậy là bắt đầu từ hàm được gọi nhiều nhất, bạn hiểu được vì sao cả ngôn ngữ xử lý lỗi theo kiểu đó. Hiểu lý do như vậy chính là nền tảng. Xong một vòng, lấy pattern tiếp theo trong danh sách và làm lại.

## Trả lời sáu lo lắng khi học cùng AI

Công thức thì ngắn, nhưng lúc học vẫn có nhiều điều làm bạn lo. Dưới đây là sáu lo lắng và cách công thức trả lời chúng.

**Bắt đầu từ đâu?** Từ vài repo giống việc bạn muốn làm, không phải từ trang đầu của tài liệu. Nếu chưa từng viết code thì repo thật còn quá khó. Khi đó học một khóa nhập môn trước, như [CS50](https://cs50.harvard.edu/x/) của Harvard. Khóa này cũng dạy cách tự học ngôn ngữ mới.

**Quá nhiều thư viện thì học sao hết?** Không cần học hết, vì repo thật đã chọn giúp bạn. Mở file liệt kê thư viện của chúng, như `go.mod` hoặc `package.json`, rồi xem tên nào có ở nhiều repo. Ví dụ, bốn trong sáu repo Go ở trên dùng `cobra`, một thư viện để làm công cụ dòng lệnh. Học những tên đó trước, và chỉ đọc phần bạn cần.

**Còn cần nhớ cú pháp không?** Không cần ngồi học thuộc. Cú pháp hay gặp thì gõ nhiều sẽ nhớ. Ví dụ, `if err != nil` chiếm hơn một phần tư số câu `if` trong sáu repo Go. Cú pháp hiếm thì tra. [Một khóa học của Đại học Washington](https://courses.cs.washington.edu/courses/cse341/19sp/course_motivation.pdf) còn ví cú pháp như màu ghế xe: biết cách chiếc xe chạy mới quan trọng.

**Không có thời gian thì học sao?** Học ngay trong việc đang làm. [Một developer mới đi làm](https://news.ycombinator.com/item?id=50210502) kể rằng deadline quá gấp nên phải dùng AI, và không có được kinh nghiệm thật. Nếu bạn cũng vậy, mỗi task chọn một đoạn hay lặp lại mà bạn chưa hiểu trong code AI viết, tự viết lại nó, rồi hỏi vì sao.

**Dùng AI có mất kỹ năng không?** Nhiều người cũng sợ vậy. Trong [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/ai), lý do phổ biến nhất để tránh dùng AI là sợ mất kỹ năng, hoặc sợ đang dạy AI để nó thay mình. Bước tự viết là để giữ kỹ năng đó.

**AI sai hoặc bịa ra thư viện thì sao?** AI giải thích gì thì mở tài liệu chính thức ra so. Còn thư viện thì phải kiểm tra trước khi cài, vì [một nghiên cứu năm 2024](https://arxiv.org/abs/2406.10279) thấy cả 16 model được thử đều có lúc đề xuất thư viện không tồn tại.

Kẻ xấu có thể đăng ký đúng cái tên bịa đó và đặt mã độc vào. Vì vậy, thư viện có trên npm hay PyPI chưa chắc đã an toàn. Mở mã nguồn và xem có ai thật sự dùng nó không.

Công thức này là ý tưởng của tôi, và tôi chưa thấy nghiên cứu nào kiểm chứng cả bốn bước. Nhưng thử nó không khó. Tuần này, chọn một ngôn ngữ trong bảng và vài repo giống việc bạn muốn làm. Đếm, tự viết lại thứ đứng đầu, rồi tìm trong tài liệu chính thức vì sao người ta viết như vậy.
