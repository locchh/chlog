---
title: "Học ngôn ngữ lập trình thời AI"
description: "Bây giờ ai cũng nhờ AI viết code được, nhưng có hiểu code hay không lại là chuyện khác. Bài này nói về cách học ngược: đọc code thật trước, rồi mới học đến fundamental."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: true
dense: true
---

Từ trước đến nay, mọi người thường học một ngôn ngữ lập trình theo thứ tự: khái niệm cơ bản, cú pháp, thư viện, rồi mới đến code của dự án thật.

Hồi chưa có AI, học như vậy là hợp lý. Muốn viết được chương trình thì phải hiểu ngôn ngữ trước, nên ai viết được code thì thường cũng hiểu code.

Bây giờ thì khác. Một người chưa học Go ngày nào cũng có thể nhờ AI viết ra một chương trình Go chạy được. Nhưng khi chương trình bị lỗi, vẫn phải có người hiểu code để sửa.

Vì vậy, theo tôi, thứ quan trọng nhất cần học bây giờ là **fundamental**: hiểu vì sao ngôn ngữ được thiết kế như vậy. Ý này tôi học từ bài nói [Math 2.0](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf) của Terence Tao. Ông nói về toán: giải được bài không phải là mục tiêu cuối cùng, quan trọng hơn là con người có hiểu toán hay không. Khi AI giải được ngày càng nhiều bài, sự khác nhau này càng rõ.

Cách học cũ vẫn dạy fundamental, nhưng quá lâu. Học gần xong mới được đụng vào code thật, mà thư viện bây giờ nhiều đến mức không ai học hết được. Vậy làm sao để sớm làm được việc mà vẫn nắm được fundamental? Có thể thử học theo thứ tự ngược lại, gọi là **học ngược**:

<div align="center">

<svg viewBox="0 0 360 330" width="460" style="max-width: 100%; height: auto; font-family: inherit" role="img" aria-label="Cách cũ đi từ dưới lên: khái niệm, cú pháp, thư viện, rồi code thật ở bước 4. Học ngược đi từ trên xuống: code thật ở bước 1, rồi pattern, tự làm, vì sao.">
<text x="85" y="32" text-anchor="middle" font-size="18" font-weight="700" fill="rgb(var(--gray))">Cách cũ</text>
<rect x="18" y="58" width="134" height="44" rx="6" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.5"/>
<text x="32" y="86" font-size="16" font-weight="700" fill="rgb(var(--paper))">4</text><text x="52" y="86" font-size="16" fill="rgb(var(--paper))">Code thật</text>
<path d="M85 124V106M80 112L85 106L90 112" fill="none" stroke="rgb(var(--gray))" stroke-width="2"/>
<rect x="18" y="128" width="134" height="44" rx="6" fill="none" stroke="rgb(var(--gray))" stroke-width="1.5"/>
<text x="32" y="156" font-size="16" font-weight="700" fill="rgb(var(--gray))">3</text><text x="52" y="156" font-size="16" fill="rgb(var(--gray))">Thư viện</text>
<path d="M85 194V176M80 182L85 176L90 182" fill="none" stroke="rgb(var(--gray))" stroke-width="2"/>
<rect x="18" y="198" width="134" height="44" rx="6" fill="none" stroke="rgb(var(--gray))" stroke-width="1.5"/>
<text x="32" y="226" font-size="16" font-weight="700" fill="rgb(var(--gray))">2</text><text x="52" y="226" font-size="16" fill="rgb(var(--gray))">Cú pháp</text>
<path d="M85 264V246M80 252L85 246L90 252" fill="none" stroke="rgb(var(--gray))" stroke-width="2"/>
<rect x="18" y="268" width="134" height="44" rx="6" fill="none" stroke="rgb(var(--gray))" stroke-width="1.5"/>
<text x="32" y="296" font-size="16" font-weight="700" fill="rgb(var(--gray))">1</text><text x="52" y="296" font-size="16" fill="rgb(var(--gray))">Khái niệm</text>
<text x="275" y="32" text-anchor="middle" font-size="18" font-weight="700" fill="rgb(var(--black))">Học ngược</text>
<rect x="208" y="58" width="134" height="44" rx="6" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.5"/>
<text x="222" y="86" font-size="16" font-weight="700" fill="rgb(var(--paper))">1</text><text x="242" y="86" font-size="16" fill="rgb(var(--paper))">Code thật</text>
<path d="M275 106V124M270 118L275 124L280 118" fill="none" stroke="rgb(var(--black))" stroke-width="2"/>
<rect x="208" y="128" width="134" height="44" rx="6" fill="none" stroke="rgb(var(--black))" stroke-width="1.5"/>
<text x="222" y="156" font-size="16" font-weight="700" fill="rgb(var(--black))">2</text><text x="242" y="156" font-size="16" fill="rgb(var(--black))">Pattern</text>
<path d="M275 176V194M270 188L275 194L280 188" fill="none" stroke="rgb(var(--black))" stroke-width="2"/>
<rect x="208" y="198" width="134" height="44" rx="6" fill="none" stroke="rgb(var(--black))" stroke-width="1.5"/>
<text x="222" y="226" font-size="16" font-weight="700" fill="rgb(var(--black))">3</text><text x="242" y="226" font-size="16" fill="rgb(var(--black))">Tự làm</text>
<path d="M275 246V264M270 258L275 264L280 258" fill="none" stroke="rgb(var(--black))" stroke-width="2"/>
<rect x="208" y="268" width="134" height="44" rx="6" fill="none" stroke="rgb(var(--black))" stroke-width="1.5"/>
<text x="222" y="296" font-size="16" font-weight="700" fill="rgb(var(--black))">4</text><text x="242" y="296" font-size="16" fill="rgb(var(--black))">Vì sao</text>
</svg>

</div>

<p style="text-align: center"><em>Cách cũ đi từ dưới lên, code thật là bước 4. Học ngược đi từ trên xuống, code thật là bước 1.</em></p>

Trước khi học, phải biết mình học ngôn ngữ nào và tra thông tin đúng ở đâu.

## Một số loại ngôn ngữ phổ biến trong lập trình

Bảng dưới đây có 12 ngôn ngữ phổ biến, mỗi ngôn ngữ dùng để làm gì, có nhiều người dùng không và tra ở đâu. Hai cột quan trọng nhất là **Docs** và **Source code**. Đây là official source, phần lớn do chính nhóm làm ra ngôn ngữ đó viết. AI trả lời nghe rất hợp lý nhưng vẫn có thể sai, nên phải có chỗ để kiểm tra lại.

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

<p style="text-align: center"><em>Xếp theo số người dùng, từ nhiều đến ít. Dấu – nghĩa là tôi chưa có số liệu hoặc video.</em></p>

Nếu chưa biết nên học ngôn ngữ nào, hãy xem cột **Dev dùng / Tin tuyển**. Số đầu là phần trăm developer đã dùng ngôn ngữ đó nhiều trong năm qua, lấy từ [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/technology/data). Số sau là phần trăm tin tuyển dụng có nhắc đến ngôn ngữ đó, lấy từ [SeekerScore tháng 7/2026](https://www.seekerscore.com/blog/most-requested-programming-languages-2026). Số sau thấp hơn nhiều vì tính trên tất cả các ngành nghề, không riêng ngành IT.

Riêng Pascal, tôi lấy số của Delphi, một ngôn ngữ phát triển từ Pascal. JavaScript, SQL, C và C++ mỗi ngôn ngữ có nhiều bản do các nhóm khác nhau làm, nên tôi chọn những bản phổ biến. Video trong bảng đều của kênh Người Thành Công, kể về lịch sử của từng ngôn ngữ.

Chọn được ngôn ngữ rồi thì đừng vội đọc hết docs. Docs rất dài, đọc từ đầu đến cuối thì lại quay về cách học cũ. Công thức dưới đây giúp bạn biết nên học cái gì trước.

## Công thức học ngược

<p style="text-align: center"><strong>Code thật → Pattern → Tự làm → Vì sao</strong></p>

Công thức có bốn bước, dành cho người đã biết ít nhất một ngôn ngữ. Tôi lấy Go làm ví dụ.

### Chọn code thật để đọc

**Code thật** là code của những sản phẩm đang có người dùng. Đọc code thật mới biết khi đi làm người ta dùng ngôn ngữ đó như thế nào. Trên GitHub có rất nhiều dự án open source, mỗi dự án là một **repo**. Bạn nên chọn vài repo giống với thứ mình muốn làm: muốn làm web thì đọc repo về web, muốn làm game thì đọc repo về game.

Với Go, tôi chọn sáu repo về CLI và backend: [GitHub CLI](https://github.com/cli/cli), [Docker CLI](https://github.com/docker/cli), [Prometheus](https://github.com/prometheus/prometheus), [Gin](https://github.com/gin-gonic/gin), [etcd](https://github.com/etcd-io/etcd) và [Hugo](https://github.com/gohugoio/hugo). Đây là [một đoạn code trong GitHub CLI](https://github.com/cli/cli/blob/dfdeb21ac541c614fa420a4ebff074904793255e/internal/skills/installer/installer.go#L324-L327), tôi xuống dòng lại cho dễ đọc:

```go
content, err := os.ReadFile(p)
if err != nil {
	return fmt.Errorf(
		"could not read %s: %w",
		p, err)
}
```

Đoạn này đọc file `p`. Hàm `os.ReadFile` trả về hai thứ: nội dung file (`content`) và lỗi (`err`). `nil` nghĩa là không có gì, nên `if err != nil` nghĩa là "nếu có lỗi". Khi có lỗi, `fmt.Errorf` tạo ra một lỗi mới, trong đó có tên file (`%s`) và lỗi ban đầu (`%w`).

Chỉ riêng repo này đã có hơn 3.000 dòng `if err != nil`. Repo lớn như vậy thì không ai đọc hết được, mà cũng không cần đọc hết. Chỉ cần tìm những thứ lặp lại nhiều.

### Đếm để tìm pattern

Những thứ lặp lại nhiều như vậy gọi là **pattern**. Pattern nào gặp nhiều thì học trước, pattern nào hiếm thì khi gặp mới tra. [Bài của MDN về cách học](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Soft_skills/Research_and_learning) cũng nói học web chủ yếu là học giải quyết vấn đề và học pattern, không phải học thật nhiều cú pháp. Nhưng bài đó không nói nên học pattern nào trước.

Muốn biết thì phải đếm. Nếu hỏi AI, có khi nó chỉ đoán. Vì vậy nên bảo AI viết một script để đếm trên code thật:

```text
Viết script tải các repo này
về rồi đếm: câu if nào và hàm
nào trong standard library được
dùng nhiều nhất. Bỏ qua file
test và generated code.
```

Có kết quả rồi thì tự đếm lại vài file, xem script đếm có đúng không.

Standard library là những hàm có sẵn khi cài Go, có hơn 1.600 hàm. Nhưng trong sáu repo trên, chỉ **12 hàm đã chiếm một nửa số lần gọi**. Ba hàm được gọi nhiều nhất là `fmt.Errorf`, `fmt.Sprintf` và `errors.New`. Hai trong ba hàm này dùng để tạo lỗi.

Còn trong các câu `if`, hơn một phần tư là `if err != nil`. Cả hai kết quả đều cho thấy code Go xử lý lỗi rất nhiều. Vậy nếu học Go, nên học cách xử lý lỗi trước.

### Tự viết lại

Trước tiên, đọc kỹ một đoạn code có pattern đó, chỗ nào không hiểu thì hỏi AI hoặc tra docs. Hiểu từng dòng rồi thì **tự làm**: viết lại mà không nhìn đoạn code đó, cũng không nhờ AI viết. Với ví dụ trên, bạn viết một hàm đọc file, nếu không đọc được thì trả về lỗi, sau đó gọi hàm này và in lỗi ra. Nếu chưa biết một chương trình Go trông như thế nào, xem [bài nhập môn của Go](https://go.dev/doc/tutorial/getting-started).

Viết xong mới đưa cho AI review. [Một nghiên cứu](https://arxiv.org/abs/2601.20245v3) cho 52 developer học một thư viện mới. Khi làm bài kiểm tra, nhóm dùng AI có điểm thấp hơn nhóm tự làm, chênh nhau nhiều nhất ở phần debug. Cách "viết trước, sửa sau" tôi có nói kỹ hơn trong bài [How to learn?](/chlog/blog/how_to_learn/).

### Hỏi vì sao

Viết được rồi thì hỏi tiếp: **vì sao** lại viết như vậy? Không trả lời được thì mới chỉ là bắt chước. Ví dụ, Python và Java báo lỗi bằng exception và bắt lỗi bằng `try`. Go không có exception, nên gọi hàm xong phải kiểm tra lỗi bằng `if`. Vì sao Go lại làm vậy?

Những câu hỏi như vậy thì nên tra docs. Docs của Go có đúng câu này: [Why does Go not have exceptions?](https://go.dev/doc/faq#exceptions) Nhóm làm Go cho rằng exception làm code rối. Nó cũng khiến developer coi những lỗi bình thường, ví dụ không mở được file, là chuyện bất thường. Vì vậy trong Go, lỗi chỉ là một giá trị hàm trả về, bạn phải tự kiểm tra.

Hiểu được lý do này là bạn đã nắm được một phần fundamental của Go. Cách cũ dạy phần này trước, khi người học chưa gặp vấn đề. Học ngược thì gặp vấn đề rồi mới học. Xong pattern này thì chuyển sang pattern tiếp theo và làm lại như vậy.

## Các concern thực tế khi học ngôn ngữ

Công thức chỉ có bốn bước, nhưng lúc học thật sẽ gặp những chuyện dưới đây.

**Không biết bắt đầu từ đâu.** Mở một repo lớn ra là thấy hàng trăm file, không biết nên đọc file nào. Đừng đọc lần lượt từng file. Cứ đếm pattern trước, rồi chỉ đọc những đoạn có pattern đó. Còn nếu bạn chưa từng viết code, hãy học một khóa nhập môn trước, ví dụ [CS50](https://cs50.harvard.edu/x/) của Harvard.

**Thư viện quá nhiều, không biết học cái nào.** Không ai đọc hết docs của mọi thư viện được, nên phải chọn. Mỗi repo có một file ghi những thư viện nó dùng, ví dụ Go có `go.mod`, JavaScript có `package.json`. Thư viện nào được nhiều repo dùng nhất thì học trước. Ví dụ, bốn trong sáu repo Go ở trên dùng `cobra`, thư viện để làm CLI. Muốn biết cách dùng, tìm chỗ repo gọi nó rồi học như một pattern.

**Học cú pháp xong lại quên.** Cú pháp vẫn phải hiểu thì mới đọc được code, nhưng không cần học thuộc. Cú pháp nào hay gặp thì viết vài lần sẽ nhớ, cú pháp nào hiếm thì tra.

**AI trả lời sai mà mình không biết.** Người mới học rất khó nhận ra, vì câu nào nghe cũng hợp lý. Vì vậy phải so lại với docs, như ở bước cuối. Riêng thư viện thì phải kiểm tra trước khi cài. [Một nghiên cứu năm 2024](https://arxiv.org/abs/2406.10279) thử 16 model, model nào cũng có lúc bịa ra thư viện không có thật. Kẻ xấu có thể đăng ký đúng tên đó rồi đưa mã độc vào.

**Dùng AI nhiều rồi mất kỹ năng.** Nhiều developer cũng sợ điều này. Theo [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/ai), lý do phổ biến nhất khiến họ tránh dùng AI là sợ mất kỹ năng, hoặc sợ đang dạy AI để nó thay thế mình. Nếu cái gì cũng để AI viết thì chuyện này dễ xảy ra thật. Vì vậy công thức có bước tự làm.

**Đi làm rồi, không có thời gian học.** [Một developer mới đi làm](https://news.ycombinator.com/item?id=50210502) kể rằng deadline gấp quá nên phải dùng AI, cuối cùng không tích lũy được kinh nghiệm gì. Nếu bạn cũng vậy, hãy học ngay trong lúc làm, mỗi task một pattern: chọn một đoạn code hay gặp mà bạn chưa hiểu, tự viết lại, rồi hỏi vì sao.

Tóm lại, dùng AI nhiều hay ít không quan trọng bằng việc bạn có hiểu hay không.

<div align="center">

| | Dùng AI ít | Dùng AI nhiều |
| --- | --- | --- |
| **Hiểu ít** | Người mới | Phụ thuộc AI |
| **Hiểu nhiều** | Cách học cũ | **Học ngược** |

</div>

<p style="text-align: center"><em>Bảng này tôi làm theo bảng bốn ô trong bài nói của Tao.</em></p>

Mới học thì ai cũng hiểu ít, chuyện đó bình thường. Nguy hiểm là khi hiểu ít mà lại dùng AI nhiều: code ra rất nhanh, nhưng sai ở đâu thì không biết. Học ngược là để sau này dùng AI nhiều mà vẫn hiểu.

Tôi chưa thấy nghiên cứu nào kiểm chứng cả bốn bước này, nên chưa thể nói chắc cách này tốt hơn. Nhưng thử thì rất dễ. Tuần này, bạn chọn một ngôn ngữ trong bảng, học một pattern, rồi thử trả lời câu hỏi "vì sao".
