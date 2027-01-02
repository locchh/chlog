---
title: "Học ngược một ngôn ngữ lập trình"
description: "Học từ trang đầu của sách thì lâu, giao hết cho AI thì không hiểu gì. Đây là cách thứ ba: mở code thật ra trước, rồi đi ngược về nền tảng."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: true
dense: true
---

Giả sử tuần sau bạn phải làm một dự án viết bằng Go, mà bạn chưa viết dòng Go nào. Bạn sẽ mở gì ra trước?

Cách thứ nhất là mở sách, học từ trang đầu: biến, vòng lặp, hàm. Cách này chắc, nhưng lâu. Học cả tháng vẫn chưa đụng đến dự án thật.

Cách thứ hai là bảo AI viết hết. Cách này nhanh, cho đến khi code bị lỗi. Lúc đó bạn mở ra đọc và không hiểu gì cả.

Cách đầu cho bạn nền tảng, nhưng lâu mới làm được dự án. Cách sau xong dự án, nhưng bạn không hiểu code. Có cách nào được cả hai không?

Hãy nhớ lại bạn học tiếng Việt như thế nào. Không ai dạy bạn ngữ pháp trước. Bạn nghe người lớn nói, câu nào nghe nhiều thì bắt chước, nói sai thì được sửa. Mấy năm sau đi học, bạn mới biết danh từ với động từ là gì.

Ngôn ngữ lập trình cũng học được như vậy. Xem code thật trước, bắt chước thứ hay gặp, rồi mới hỏi vì sao. Tôi gọi đó là **học ngược**.

Nhưng bắt chước thì phải bắt chước đúng người. AI có thể nói sai mà nghe vẫn rất đúng. Vì vậy, việc đầu tiên là biết chỗ nào đáng tin.

## Biết chỗ nào đáng tin trước khi học

Chỗ đáng tin nhất là nơi do chính những người làm ra ngôn ngữ viết. Mỗi ngôn ngữ có hai chỗ như vậy: **tài liệu** chính thức, và **mã nguồn**, tức là code của chính ngôn ngữ đó.

Tôi gom sẵn chúng cho 12 ngôn ngữ. Nếu bạn đã biết mình cần học gì, chỉ cần xem đúng một dòng. Nếu chưa, xem cột **Dùng để làm gì** trước, rồi xem có bao nhiêu người dùng và bao nhiêu tin tuyển dụng nhắc đến nó.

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

Số **Dev dùng** lấy từ [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/technology/data): bao nhiêu phần trăm developer đã làm nhiều với ngôn ngữ đó trong năm qua. Pascal được tính qua Delphi, một ngôn ngữ phát triển từ nó. Số **Tin tuyển** lấy từ [SeekerScore tháng 7/2026](https://www.seekerscore.com/blog/most-requested-programming-languages-2026), tính trên tin tuyển dụng của mọi ngành nghề, nên nhìn thấp hơn.

Dấu **–** là chỗ tôi chưa có số liệu hoặc video. Các video đều của kênh Người Thành Công, kể ngôn ngữ đó ra đời như thế nào.

Chọn được dòng của mình rồi thì lưu link lại, khoan đọc. Đọc từ đầu đến cuối là quay về cách thứ nhất. Khi nào có câu hỏi, bạn mới mở nó ra.

Vậy câu hỏi ở đâu ra? Từ code thật.

## Đi từ code thật về nền tảng

> **Code thật → Pattern → Tự làm → Vì sao**

Nghĩa là mở code thật ra xem, tìm thứ lặp lại nhiều, tự viết lại nó, rồi hỏi vì sao nó như vậy. Giờ đi thử một vòng với Go, ngôn ngữ bạn phải học tuần sau.

### Mở code thật ra xem

Code thật là code của những sản phẩm người ta đang dùng. Rất nhiều sản phẩm để code công khai trên GitHub, mỗi dự án nằm trong một **repo**. Bạn chọn repo nào giống thứ bạn sắp làm. Đây không phải cột **Mã nguồn** trong bảng. Cột đó là code của chính ngôn ngữ, để dành tra sau.

Ví dụ, [GitHub CLI](https://github.com/cli/cli) là công cụ để dùng GitHub bằng dòng lệnh, viết bằng Go. Mở [một file](https://github.com/cli/cli/blob/dfdeb21ac541c614fa420a4ebff074904793255e/internal/skills/installer/installer.go#L324-L327) trong đó, bạn gặp đoạn này (tôi ngắt dòng cho dễ đọc):

```go
content, err := os.ReadFile(p)
if err != nil {
	return fmt.Errorf(
		"could not read %s: %w",
		p, err)
}
```

Chưa hiểu cũng không sao. Cứ kéo lên một chút, bạn lại thấy `if err != nil`. Kéo thêm chút nữa, lại thấy nó. Ba lần trong chưa tới 30 dòng. Cả repo có hơn 3.000 dòng như vậy.

Một thứ lặp lại nhiều đến thế thì chắc chắn phải học. Nhưng còn những thứ nào khác cũng lặp lại như vậy?

### Tìm thứ lặp lại nhiều nhất

Thứ lặp đi lặp lại đó gọi là **pattern**. Nên học pattern trước, vì học một lần mà gặp lại cả nghìn lần. Còn thứ hiếm gặp thì khi nào gặp hãy tra.

Muốn biết thứ nào lặp lại nhiều thì phải đếm. Dễ đếm nhất là các hàm trong **thư viện chuẩn**, tức là những hàm có sẵn khi cài Go. Nhưng đếm bằng mắt thì không nổi. Hỏi AI "cái gì hay dùng nhất" thì nó có thể đoán. Cách chắc hơn là bảo AI viết một script, rồi để script đếm:

```text
Viết script tải các repo này
về rồi đếm: hàm nào trong thư
viện chuẩn của Go được gọi
nhiều nhất. Bỏ qua file test
và code do máy sinh ra.
```

Để không phụ thuộc vào một repo, ví dụ này đếm trên sáu repo: GitHub CLI, [Docker CLI](https://github.com/docker/cli), [Prometheus](https://github.com/prometheus/prometheus), [Gin](https://github.com/gin-gonic/gin), [etcd](https://github.com/etcd-io/etcd) và [Hugo](https://github.com/gohugoio/hugo).

Thư viện chuẩn của Go có hơn 1.600 hàm, nhưng **chỉ 12 hàm đã chiếm một nửa số lần gọi**. Giống như tiếng Anh: từ điển rất dày, nhưng nói chuyện hằng ngày chỉ cần khoảng 3.000 từ.

Ba hàm đứng đầu là `fmt.Errorf`, `fmt.Sprintf` và `errors.New`. Hàm thứ nhất và thứ ba đều dùng để tạo ra một lỗi. Vậy là bạn biết phải học gì đầu tiên: với Go, đó là **cách xử lý lỗi**.

Giờ nhìn lại đoạn code lúc nãy thì hiểu được. `os.ReadFile` đọc một file và trả về hai thứ: nội dung file và lỗi. `nil` là không có gì, nên `if err != nil` nghĩa là "nếu có lỗi". Khi đó `fmt.Errorf` tạo ra một lỗi mới, trong đó `%s` là tên file và `%w` là lỗi gốc.

### Tự viết lại thứ đó

Đọc hiểu rồi vẫn chưa phải là biết. Đóng repo lại và tự viết một chương trình thật nhỏ: một hàm đọc file, không đọc được thì trả lỗi về, rồi `main` gọi hàm đó và in lỗi ra. Phần khung thì chép từ [bài bắt đầu của Go](https://go.dev/doc/tutorial/getting-started).

Lần đầu chắc sẽ sai. Sai chỗ nào thì đó là chỗ bạn chưa biết. Lúc này mới đưa code cho AI và hỏi sai ở đâu.

Sao không nhờ AI viết luôn cho nhanh? Vì như vậy giống nhờ người khác tập tạ hộ: tạ vẫn lên, nhưng bạn không khỏe hơn. Có [một nghiên cứu với 52 developer](https://arxiv.org/abs/2601.20245v3) học một thư viện mới. Khi kiểm tra lại, nhóm dùng AI làm kém hơn nhóm tự làm, rõ nhất ở phần tìm lỗi. Bài [How to learn?](/chlog/blog/how_to_learn/) nói kỹ hơn về cách viết trước, sửa sau này.

### Hỏi vì sao nó như vậy

Giờ bạn viết được `if err != nil`. Nhưng nếu từng viết Python hay Java, bạn sẽ thấy nó lạ. Ở đó người ta gom lỗi lại xử lý một chỗ bằng `try`, gọi là exception. Vì sao Go bắt kiểm tra từng lần một?

Đây là câu hỏi thật đầu tiên của bạn, và là lúc mở link tài liệu đã lưu. Tài liệu Go có đúng câu này: [Why does Go not have exceptions?](https://go.dev/doc/faq#exceptions) Họ trả lời rằng cách kia làm code rối. Nó còn khiến người ta coi những lỗi bình thường, như không mở được file, là chuyện bất thường. Nên trong Go, hàm trả lỗi về như một giá trị bình thường, và bạn phải tự xem có lỗi hay không.

Đó là một mảnh **nền tảng**. Bạn bắt đầu từ vài dòng code không hiểu gì, và kết thúc bằng việc hiểu vì sao Go được làm như vậy. Mỗi vòng sau thêm một mảnh nữa.

> **Bài học:** đừng học xong ngôn ngữ rồi mới đọc code. Đọc code để biết mình cần học gì.

Xong một vòng. Vòng sau lấy hàm tiếp theo trong danh sách, ở đây là `fmt.Sprintf` (ghép giá trị vào chuỗi, giống f-string của Python), rồi làm lại.

## Những điều bạn vẫn còn lo

Trước khi có công thức này, tôi cũng lo mấy chuyện dưới đây.

**Chưa biết gì thì bắt đầu từ đâu?** Nếu chưa từng viết code bằng ngôn ngữ nào, code thật còn quá khó. Học một khóa nhập môn trước, như [CS50](https://cs50.harvard.edu/x/) của Harvard, rồi quay lại đây. Nếu đã biết một ngôn ngữ khác, bắt đầu từ repo luôn.

**Nhưng repo nào cũng dùng cả đống thư viện, học sao hết?** Không cần học hết. Đếm giống như đếm hàm. Mỗi repo có một file ghi nó dùng thư viện nào: Go là `go.mod`, JavaScript là `package.json`. Bảo AI viết script đếm thư viện nào có ở nhiều repo nhất. Trong sáu repo Go ở trên, bốn repo dùng `cobra`, thư viện để làm công cụ dòng lệnh. Học nó trước, và chỉ đọc phần bạn cần.

**Còn cú pháp, có phải học thuộc không?** Không. Thứ lặp lại nhiều như `if err != nil` thì viết vài lần là nhớ. Thứ hiếm thì tra.

**Cái gì cũng tra, cũng hỏi AI, lâu dần có mất kỹ năng không?** Có thể, nếu bạn luôn để AI viết thay. Nhiều người cũng sợ điều này. Trong [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/ai), lý do phổ biến nhất để tránh dùng AI là sợ mất kỹ năng, hoặc sợ đang dạy AI để nó thay mình. Vì vậy bước tự viết là bước không được bỏ.

**Mà AI nói sai thì sao biết?** So với tài liệu chính thức, như vừa làm ở bước cuối. Riêng thư viện thì phải kiểm tra trước khi cài. [Một nghiên cứu năm 2024](https://arxiv.org/abs/2406.10279) thử 16 model, và model nào cũng có lúc bịa ra thư viện không tồn tại. Kẻ xấu có thể đăng ký đúng cái tên bịa đó rồi bỏ mã độc vào.

**Làm từng đó thì lấy đâu ra thời gian?** Làm ngay trong việc hằng ngày. [Một developer mới đi làm](https://news.ycombinator.com/item?id=50210502) kể rằng deadline gấp quá nên phải dùng AI, và rốt cuộc không có được kinh nghiệm thật. Nếu bạn cũng vậy, mỗi task chỉ lấy một đoạn hay lặp lại mà bạn chưa hiểu. Tự viết lại nó, rồi hỏi vì sao.

Vậy nếu tuần sau phải làm Go, đừng mở trang đầu của sách, cũng đừng giao hết cho AI. Mở một repo, tìm thứ lặp lại nhiều nhất, tự viết lại nó, rồi hỏi vì sao. Tôi chưa thấy nghiên cứu nào kiểm chứng cả bốn bước này, nên bạn cứ thử đúng một vòng. Cuối tuần, xem mình giải thích được điều gì mà đầu tuần còn chưa biết.
