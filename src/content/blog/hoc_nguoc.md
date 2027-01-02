---
title: "Học ngược một ngôn ngữ lập trình"
description: "Bây giờ ai cũng có thể nhờ AI viết code, nên có code chạy được chưa chắc đã hiểu ngôn ngữ. Học ngược là đọc code thật trước, rồi từ đó học về fundamental."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: true
dense: true
---

Nhiều năm nay, học một ngôn ngữ lập trình thường đi theo một thứ tự: khái niệm cơ bản, cú pháp, thư viện, rồi mới đến dự án thật.

Thứ tự này hợp lý khi **viết code còn khó**. Muốn có một chương trình chạy được thì phải hiểu ngôn ngữ. Vì vậy, ai viết được code thì thường là người hiểu nó.

Có AI thì không còn như vậy. Người chưa học Go ngày nào vẫn có thể có một chương trình Go chạy được. Code bây giờ dễ có, nhưng hiểu code thì vẫn khó. Khi chương trình bị lỗi, vẫn cần một người hiểu nó.

Như vậy, có code chạy được không còn chứng tỏ là mình hiểu ngôn ngữ. Cái cần học là **fundamental**, tức là hiểu vì sao ngôn ngữ hoạt động như vậy. Tôi mượn cách nghĩ này từ bài nói [Math 2.0](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf) của Terence Tao. Ông nói điều tương tự về toán: giải được bài từng là cách đo khá đúng, nhưng khi AI giải được nhiều bài thì cách đo đó bị lệch.

Cách học cũ vẫn cho mình fundamental, nhưng lâu. Học gần xong mới được đụng vào code thật, mà thư viện bây giờ nhiều đến mức không ai học hết. Vậy làm sao để sớm làm được việc thật mà vẫn có fundamental? Cách của tôi là đảo thứ tự lại, gọi là **học ngược**:

<p style="text-align: center">Cách cũ: Khái niệm → Cú pháp → Thư viện → Code thật<br/><strong>Học ngược: Code thật → Pattern → Tự làm → Vì sao</strong></p>

<p style="text-align: center"><em>Cách cũ để code thật ở cuối. Học ngược đưa nó lên đầu.</em></p>

Muốn học như vậy phải có hai thứ: official source để kiểm tra lại lời AI, và một cách để biết nên học gì trước. Trước hết là các ngôn ngữ và official source của chúng.

## Một số loại ngôn ngữ phổ biến trong lập trình

Bảng dưới đây gồm 12 ngôn ngữ phổ biến: dùng để làm gì, có nhiều người dùng không, và **official source** ở đâu. Official source là docs do chính nhóm làm ra ngôn ngữ viết, và source code của ngôn ngữ đó. Cần nó vì code AI viết ra chạy được chưa chắc đã đúng, và lời AI giải thích nghe hợp lý cũng chưa chắc đã đúng. Bảng còn có forum để hỏi và video về lịch sử của từng ngôn ngữ.

<div align="center">

| Ngôn ngữ | Dùng để làm gì | Dev dùng / Tin tuyển | Docs | Source code | Forum | Video |
|---|---|---|---|---|---|---|
| **JavaScript** | Trang web, backend (Node.js) | 62,0% / 3,1% | [Chuẩn ECMAScript](https://tc39.es/ecma262/) | [V8](https://github.com/v8/v8) | [TC39](https://es.discourse.group/) (bàn về chuẩn) | [Xem](https://youtu.be/TdJrj8Up9Hk) |
| **SQL** | Truy vấn cơ sở dữ liệu | 58,4% / 7,7% | [PostgreSQL Docs](https://www.postgresql.org/docs/) | [PostgreSQL](https://github.com/postgres/postgres), [SQLite](https://github.com/sqlite/sqlite) | [PostgreSQL Lists](https://lists.postgresql.org/) | – |
| **Python** | AI, dữ liệu, tự động hóa | 58,0% / 10,7% | [Python Docs](https://docs.python.org) | [CPython](https://github.com/python/cpython) | [Python Discuss](https://discuss.python.org/) | [Xem](https://youtu.be/d81BcsZmAW4) |
| **TypeScript** | Ứng dụng web lớn, JavaScript có type | 43,8% / 2,6% | [TypeScript Docs](https://www.typescriptlang.org/docs/) | [TypeScript](https://github.com/microsoft/TypeScript) | [Cộng đồng TypeScript](https://www.typescriptlang.org/community/) | – |
| **Java** | Phần mềm doanh nghiệp, Android | 27,6% / 4,4% | [Dev.java](https://dev.java/) | [OpenJDK](https://github.com/openjdk/jdk) | [Stack Overflow](https://stackoverflow.com/questions/tagged/java) | [Xem](https://youtu.be/8kEfqi5okKQ) |
| **C#** | Ứng dụng Windows, web, game (Unity) | 27,1% / 1,5% | [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/) | [Roslyn](https://github.com/dotnet/roslyn) | [Cộng đồng .NET](https://dotnet.microsoft.com/en-us/platform/community) | [Java vs .NET](https://youtu.be/2PUPH0wigsU) |
| **C++** | Game, trình duyệt, phần mềm cần tốc độ | 24,3% / 2,7% | [ISO C++](https://isocpp.org/) | [LLVM/Clang](https://github.com/llvm/llvm-project), [GCC](https://github.com/gcc-mirror/gcc) | [ISO C++](https://isocpp.org/std/forums) | [Xem](https://youtu.be/i76xPeDr8QA) |
| **C** | Hệ điều hành, thiết bị nhúng | 21,8% / – | [ISO C (WG14)](https://www.open-std.org/jtc1/sc22/wg14/) | [GCC](https://github.com/gcc-mirror/gcc), [LLVM/Clang](https://github.com/llvm/llvm-project) | [Stack Overflow](https://stackoverflow.com/questions/tagged/c) | – |
| **Rust** | Phần mềm hệ thống, CLI | 18,0% / 0,7% | [The Rust Book](https://doc.rust-lang.org/book/) | [rust](https://github.com/rust-lang/rust) | [Rust Users](https://users.rust-lang.org) | [Xem](https://youtu.be/LAy7EfGF_1w) |
| **PHP** | Website, WordPress | 17,7% / – | [PHP Docs](https://www.php.net/docs) | [php-src](https://github.com/php/php-src) | [Cộng đồng PHP](https://www.php.net/support.php) | [Xem](https://youtu.be/ozTMD4KxqPY) |
| **Go** | Cloud, backend (Docker, Kubernetes) | 16,5% / – | [Go Docs](https://go.dev/doc/) | [go](https://github.com/golang/go) | [Go Forum](https://forum.golangbridge.org/) | [Xem](https://youtu.be/iN69QnqCp4M) |
| **Pascal** | Dạy lập trình, ứng dụng desktop | 1,9% / – | [Free Pascal](https://www.freepascal.org/docs.html) | [Free Pascal](https://gitlab.com/freepascal.org/fpc/source) | [Lazarus](https://forum.lazarus.freepascal.org/) | [Xem](https://youtu.be/UI0PX0-M6wg) |

</div>

<p style="text-align: center"><em>12 ngôn ngữ, xếp từ nhiều người dùng đến ít người dùng. Dấu – là chưa có số liệu hoặc video.</em></p>

Hai con số trong bảng giúp chọn ngôn ngữ để học. **Dev dùng** là phần trăm developer đã làm nhiều với ngôn ngữ đó trong năm qua, theo [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/technology/data). Riêng Pascal lấy số của Delphi, một ngôn ngữ phát triển từ nó. **Tin tuyển** là phần trăm tin tuyển dụng có nhắc đến ngôn ngữ đó, theo [SeekerScore tháng 7/2026](https://www.seekerscore.com/blog/most-requested-programming-languages-2026). Số này nhỏ vì nó tính trên mọi ngành nghề.

JavaScript, SQL, C và C++ có nhiều bản do nhiều nhóm làm, nên bảng chọn những bản phổ biến. Các video đều của kênh Người Thành Công.

Có bảng này thì biết tra ở đâu, nhưng chưa biết nên học gì trước. Công thức dưới đây trả lời câu đó.

## Công thức học ngược

<p style="text-align: center"><strong>Code thật → Pattern → Tự làm → Vì sao</strong></p>

Công thức này dành cho người đã biết một ngôn ngữ và muốn học thêm ngôn ngữ khác. Tôi lấy Go làm ví dụ cho cả bốn bước.

### Chọn code thật để đọc

**Code thật** là code của những sản phẩm đang có người dùng. Không ai viết nó để dạy học, nên đọc nó mới thấy ngoài thực tế người ta dùng ngôn ngữ như thế nào. Nhiều sản phẩm để code công khai trên GitHub, mỗi dự án là một **repo**. Nên chọn vài repo gần với việc mình muốn làm, vì làm web và làm game dùng những thứ rất khác nhau.

Ví dụ này dùng sáu repo Go về CLI và backend: [GitHub CLI](https://github.com/cli/cli), [Docker CLI](https://github.com/docker/cli), [Prometheus](https://github.com/prometheus/prometheus), [Gin](https://github.com/gin-gonic/gin), [etcd](https://github.com/etcd-io/etcd) và [Hugo](https://github.com/gohugoio/hugo). Đây là [một đoạn trong GitHub CLI](https://github.com/cli/cli/blob/dfdeb21ac541c614fa420a4ebff074904793255e/internal/skills/installer/installer.go#L324-L327), tôi ngắt dòng cho dễ đọc:

```go
content, err := os.ReadFile(p)
if err != nil {
	return fmt.Errorf(
		"could not read %s: %w",
		p, err)
}
```

Đoạn này đọc một file. Hàm `os.ReadFile` trả về hai thứ: nội dung file và lỗi. Trong Go, `err` là lỗi, `nil` là không có gì, nên `if err != nil` nghĩa là "nếu có lỗi". Khi đó, `fmt.Errorf` tạo ra một lỗi mới, với `%s` là tên file và `%w` là lỗi gốc.

Riêng repo này có hơn 3.000 dòng `if err != nil`. Repo lớn như vậy thì không ai đọc hết, mà cũng không cần đọc hết. Chỉ cần tìm xem cái gì lặp lại nhiều.

### Đếm để tìm pattern

**Pattern** là những thứ lặp đi lặp lại trong code thật. Cái gì lặp lại nhiều thì học trước, cái gì hiếm thì lúc gặp hãy tra. [Bài của MDN về cách học](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Soft_skills/Research_and_learning) cũng nói học pattern quan trọng hơn học nhiều cú pháp, nhưng không nói nên học pattern nào trước.

Muốn biết thì phải đếm. Hỏi thẳng AI thì nó có thể đoán bừa, nên bảo nó viết script để đếm trên code thật, rồi tự đếm vài file để kiểm tra lại script:

```text
Viết script tải các repo này
về rồi đếm: hàm nào trong
standard library của Go được
gọi nhiều nhất. Bỏ qua file
test và generated code.
```

Standard library là những hàm có sẵn khi cài Go, tất cả hơn 1.600 hàm. Nhưng trong sáu repo trên, chỉ **12 hàm đã chiếm một nửa số lần gọi**. Ba hàm được gọi nhiều nhất là `fmt.Errorf`, `fmt.Sprintf` và `errors.New`, trong đó hai hàm dùng để tạo lỗi.

Kết quả này khớp với hơn 3.000 dòng `if err != nil` ở trên. Vậy với Go, nên học cách xử lý lỗi trước.

### Tự viết lại

Đọc đoạn code mẫu cho đến khi giải thích được từng dòng, chỗ nào không hiểu thì hỏi AI hoặc tra docs. Sau đó **tự làm**: viết lại mà không nhìn mẫu, không nhờ AI viết hộ. Với Go, bài tập là viết một hàm đọc file, nếu không đọc được thì trả lỗi về, rồi gọi hàm đó và in lỗi ra. Phần khung chương trình có trong [bài nhập môn của Go](https://go.dev/doc/tutorial/getting-started).

Viết xong mới đưa cho AI review, đừng để nó viết trước. Trong [một nghiên cứu với 52 developer](https://arxiv.org/abs/2601.20245v3) học một thư viện mới, nhóm dùng AI làm bài kiểm tra kém hơn nhóm tự làm, rõ nhất ở các câu về tìm lỗi. Tôi viết kỹ hơn về cách viết trước, sửa sau trong bài [How to learn?](/chlog/blog/how_to_learn/)

### Hỏi vì sao

Viết được rồi thì hỏi **vì sao** người ta làm ra nó như vậy. Chưa trả lời được thì mới chỉ là bắt chước. Với Go, có một câu hỏi rất tự nhiên: Python và Java gom lỗi lại xử lý bằng `try`, gọi là exception, còn Go thì bắt kiểm tra từng lần. Vì sao?

Lúc này mới mở official docs. Docs của Go có đúng câu này: [Why does Go not have exceptions?](https://go.dev/doc/faq#exceptions) Nhóm làm Go cho rằng exception làm code rối, và làm người viết coi những lỗi bình thường, như không mở được file, là chuyện bất thường. Vì vậy trong Go, lỗi chỉ là một giá trị bình thường. Hàm trả nó về, còn nơi gọi hàm phải tự kiểm tra.

Đây chính là phần fundamental mà cách cũ dạy ngay từ đầu. Chỉ khác là bây giờ mình học nó khi đã có câu hỏi. Xong một pattern thì lấy pattern tiếp theo trong danh sách và làm lại. Mỗi vòng có thêm một phần fundamental.

## Những lo lắng thường gặp

Tôi nghĩ ra công thức này từ những điều mình lo khi học một ngôn ngữ mới. Dưới đây là sáu lo lắng đó.

**Bắt đầu từ đâu?** Từ code thật. Riêng người chưa từng viết code thì nên học một khóa nhập môn trước, như [CS50](https://cs50.harvard.edu/x/) của Harvard, vì code thật lúc này còn quá khó.

**Nhiều thư viện quá, học sao hết?** Không cần học hết. Mỗi repo có một file ghi nó dùng những thư viện nào, như `go.mod` của Go hay `package.json` của JavaScript, nên cũng đếm được. Thư viện nào nhiều repo cùng dùng thì học trước. Trong sáu repo Go ở trên, bốn repo dùng `cobra`, một thư viện để làm CLI.

**Có còn phải nhớ cú pháp không?** Không cần học thuộc. Cú pháp hay gặp thì viết vài lần là nhớ, cú pháp hiếm thì tra.

**Dùng AI có mất kỹ năng không?** Có thể, nếu để nó viết hộ hết. Trong [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/ai), lý do phổ biến nhất khiến người ta tránh dùng AI là sợ mất kỹ năng, hoặc sợ đang dạy AI để nó thay mình. Vì vậy công thức mới có bước tự làm.

**AI nói sai thì sao?** So lại với official docs, như ở bước cuối. Với thư viện thì phải cẩn thận hơn. [Một nghiên cứu năm 2024](https://arxiv.org/abs/2406.10279) thử 16 model, và model nào cũng có lúc bịa ra thư viện không tồn tại. Kẻ xấu có thể lấy đúng tên đó đăng ký rồi đưa mã độc vào, nên phải kiểm tra trước khi cài.

**Không có thời gian thì sao?** Học ngay trong lúc làm. [Một developer mới đi làm](https://news.ycombinator.com/item?id=50210502) kể rằng deadline quá gấp nên phải dùng AI, và không có được kinh nghiệm thật. Nếu vậy thì mỗi task học một pattern: chọn một đoạn hay gặp mà mình chưa hiểu, tự viết lại, rồi hỏi vì sao.

Tóm lại, dùng AI nhiều hay ít không quan trọng bằng mình có hiểu hay không.

<div align="center">

| | Dùng AI ít | Dùng AI nhiều |
| --- | --- | --- |
| **Hiểu ít** | Người mới | Lệ thuộc AI |
| **Hiểu nhiều** | Cách học cũ | **Học ngược** |

</div>

<p style="text-align: center"><em>Tôi làm bảng này theo bảng bốn ô trong bài nói của Tao.</em></p>

Hiểu ít không có gì xấu, ai cũng bắt đầu từ đó. Chỉ nguy hiểm khi hiểu ít mà dùng AI nhiều: code ra rất nhanh, nhưng sai ở đâu thì không ai biết. Học ngược là để dùng AI nhiều mà vẫn hiểu.

Đây là cách của tôi, và tôi chưa thấy nghiên cứu nào kiểm chứng cả bốn bước. Nhưng thử thì dễ. Tuần này, chọn một ngôn ngữ trong bảng, học một pattern, rồi xem mình có trả lời được câu hỏi vì sao không.
