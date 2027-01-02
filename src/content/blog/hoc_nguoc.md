---
title: "Học ngược một ngôn ngữ lập trình"
description: "Một cách học ngôn ngữ mới khi có AI: bắt đầu từ code thật và kết thúc ở nền tảng. Kèm nguồn chính thức của 12 ngôn ngữ và câu trả lời cho sáu lo lắng thường gặp."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: true
dense: true
---

AI viết được code của hầu hết ngôn ngữ. Nhưng người đọc, sửa và chịu trách nhiệm cho code đó vẫn là bạn. Vì vậy bạn vẫn cần **nền tảng**, tức là hiểu vì sao ngôn ngữ hoạt động như vậy.

Học theo cách cũ thì lâu mới làm được việc. Ví dụ, [một bài hướng dẫn của GeeksforGeeks](https://www.geeksforgeeks.org/blogs/steps-to-learn-and-master-a-programming-language/) đi từ khái niệm cơ bản, đến phần nâng cao, đến luyện tập, rồi mới làm dự án. Học xong từng đó vẫn chưa hết, vì thư viện nhiều đến mức không ai đọc hết được. Vậy học thế nào để sớm làm được việc mà không mất nền tảng?

Câu trả lời của tôi là **học ngược**, dành cho người đã biết viết code. Bạn bắt đầu từ code thật, rồi đi ngược về nền tảng trong tài liệu chính thức. Muốn đi ngược thì phải biết đích ở đâu, nên tôi bắt đầu bằng bảng nguồn chính thức.

## Tra nguồn chính thức của 12 ngôn ngữ

Hai cột quan trọng nhất là **Tài liệu** và **Mã nguồn**, tức là code của chính ngôn ngữ đó. Đây là nơi bạn quay về để kiểm tra những gì AI nói. Các cột còn lại giúp bạn chọn ngôn ngữ, hỏi người thật và xem ngôn ngữ ra đời như thế nào.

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

Đừng đọc những tài liệu này từ đầu đến cuối, vì như vậy là quay lại cách cũ. Chúng dành cho bước cuối của công thức dưới đây.

## Học ngược từ code thật về nền tảng

> **Code thật → Pattern → Tự làm → Vì sao**

Tôi dùng Go làm ví dụ cho cả bốn bước.

### Chọn repo giống việc bạn muốn làm

**Code thật** là code của những sản phẩm đang chạy. Chọn vài repo cùng lĩnh vực với việc bạn muốn làm, vì chúng dùng đúng những thứ bạn sẽ gặp.

Go hay được dùng cho công cụ dòng lệnh và backend, nên ví dụ này lấy sáu repo: [GitHub CLI](https://github.com/cli/cli), [Docker CLI](https://github.com/docker/cli), [Prometheus](https://github.com/prometheus/prometheus), [Gin](https://github.com/gin-gonic/gin), [etcd](https://github.com/etcd-io/etcd) và [Hugo](https://github.com/gohugoio/hugo).

### Đếm để biết nên học gì trước

Sáu repo đó có hàng nghìn file, nên cũng không thể đọc hết. Thay vào đó, tìm **pattern**, tức là những thứ lặp lại nhiều nhất. Cái gì lặp lại thì học, cái gì hiếm thì tra.

Đừng hỏi AI "cái gì hay dùng nhất", vì nó có thể đoán. Bảo nó viết script để đếm trên code thật:

```text
Viết script đếm trong các repo
này: hàm nào của thư viện chuẩn
được gọi nhiều nhất, câu if nào
lặp lại nhiều nhất, thư viện
ngoài nào có ở nhiều repo nhất.
Bỏ file test và code tự sinh.
```

Kết quả ngắn hơn nhiều so với cả ngôn ngữ:

- **Hàm:** thư viện chuẩn của Go có hơn 1.600 hàm, nhưng 12 hàm đã chiếm một nửa số lần gọi. Đứng đầu là `fmt.Errorf`, hàm tạo ra một lỗi.
- **Cú pháp:** hơn một phần tư số câu `if` là `if err != nil`, câu kiểm tra xem có lỗi không.
- **Thư viện ngoài:** bốn trong sáu repo dùng `cobra`, một thư viện để làm công cụ dòng lệnh.

Hai kết quả đầu cùng chỉ về một chỗ: với Go, học cách xử lý lỗi trước. Ngôn ngữ khác hoặc repo khác sẽ cho danh sách khác, nhưng cách làm vẫn vậy.

### Tự viết lại trước khi hỏi AI

Biết nên học gì trước rồi thì xem vài chỗ trong repo dùng pattern đó. Sau đó **tự làm**: viết một chương trình nhỏ có dùng nó. Ở đây là chương trình đọc một file và báo lỗi khi không mở được. Phần chính chỉ có vài dòng:

```go
data, err := os.ReadFile(path)
if err != nil {
	return fmt.Errorf(
		"đọc file: %w", err)
}
```

Viết xong rồi mới nhờ AI góp ý, vì nhờ nó làm từ đầu thì bạn dễ học được ít hơn. Trong [một nghiên cứu với 52 developer](https://arxiv.org/abs/2601.20245v3) học một thư viện mới, nhóm dùng AI làm bài kiểm tra kém hơn nhóm tự làm, rõ nhất ở các câu về tìm lỗi. Bài [How to learn?](/chlog/blog/how_to_learn/) nói kỹ hơn về cách viết trước, sửa sau.

### Hỏi vì sao cho đến khi chạm nền tảng

Viết được đoạn code trên chưa có nghĩa là hiểu nó. Bước cuối là hỏi **vì sao** người ta viết như vậy, rồi tìm câu trả lời trong tài liệu chính thức ở bảng trên.

Vì sao Go phải kiểm tra lỗi bằng `if` nhiều như thế? [Tài liệu của Go](https://go.dev/doc/faq#exceptions) trả lời: nhóm làm Go cho rằng `try-catch` làm code rối, nên Go không có nó. Một hàm trả lỗi về như một giá trị bình thường, và nơi gọi hàm tự kiểm tra.

Đó là nền tảng: bạn không chỉ biết gõ `if err != nil`, mà còn hiểu vì sao Go cần nó. Xong một vòng, lấy pattern tiếp theo trong danh sách và làm lại.

## Trả lời sáu lo lắng khi học cùng AI

Bốn bước đó cũng trả lời những lo lắng thường gặp khi học. Năm lo lắng đầu đi theo thứ tự các bước, còn lo lắng cuối là về cả vòng.

**Bắt đầu từ đâu?** Từ vài repo giống việc bạn muốn làm. Nếu chưa từng viết code thì repo thật còn quá khó, nên học một khóa nhập môn trước, như [CS50](https://cs50.harvard.edu/x/) của Harvard.

**Quá nhiều thư viện thì học sao hết?** Không cần học hết. Bước đếm cho biết thư viện nào có ở nhiều repo, như `cobra` ở trên. Học những thư viện đó trước, và chỉ đọc phần bạn cần.

**Còn cần nhớ cú pháp không?** Không cần ngồi học thuộc. Cú pháp hay lặp lại như `if err != nil` thì gõ nhiều sẽ nhớ, còn cú pháp hiếm thì tra.

**Dùng AI có mất kỹ năng không?** Có thể, nếu bạn luôn để AI viết thay. Nhiều người cũng sợ điều này. Trong [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/ai), lý do phổ biến nhất để tránh dùng AI là sợ mất kỹ năng, hoặc sợ đang dạy AI để nó thay mình. Bước tự làm là để giữ kỹ năng đó.

**AI sai hoặc bịa ra thư viện thì sao?** AI giải thích gì thì so với tài liệu chính thức, như ở bước vì sao. Nó đề xuất thư viện nào thì kiểm tra trước khi cài. [Một nghiên cứu năm 2024](https://arxiv.org/abs/2406.10279) thấy cả 16 model được thử đều có lúc đề xuất thư viện không tồn tại, và kẻ xấu có thể đăng ký đúng cái tên đó để phát tán mã độc.

**Không có thời gian thì học sao?** Học ngay trong việc đang làm. [Một developer mới đi làm](https://news.ycombinator.com/item?id=50210502) kể rằng deadline quá gấp nên phải dùng AI, và không có được kinh nghiệm thật. Nếu bạn cũng vậy, mỗi task chỉ cần một vòng nhỏ: chọn một đoạn hay lặp lại mà bạn chưa hiểu, tự viết lại nó, rồi hỏi vì sao.

Quay lại câu hỏi ban đầu: học ngược giúp bạn sớm làm được việc vì bạn học thứ hay gặp trước, và không mất nền tảng vì vòng nào cũng kết thúc ở câu hỏi vì sao. Đây là ý tưởng của tôi, và tôi chưa thấy nghiên cứu nào kiểm chứng cả bốn bước. Tuần này, bạn có thể tự thử một vòng với một ngôn ngữ trong bảng.
