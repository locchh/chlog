---
title: "Học ngôn ngữ lập trình thời AI"
description: "Bây giờ ai cũng nhờ AI viết code được, còn có hiểu hay không lại là chuyện khác. Bài này kể về cách học ngược: đọc code thật trước, fundamental học sau."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: false
dense: true
lang: vi
---

Xưa nay, học một ngôn ngữ lập trình cứ theo thứ tự này mà đi: khái niệm cơ bản, cú pháp, thư viện, sau cùng mới tới code của dự án thật.

Hồi chưa có AI, thứ tự đó hợp lý. Không hiểu ngôn ngữ thì không viết nổi chương trình, cho nên ai viết được code, thường cũng hiểu code.

Bây giờ hai chuyện đó tách làm đôi. Chưa học một ngôn ngữ ngày nào, người ta vẫn nhờ AI viết ra được chương trình, chạy đàng hoàng. Đến khi nó lỗi, lại phải đi tìm một người hiểu code.

Cho nên theo tôi, thứ đáng học nhất bây giờ là **fundamental**: hiểu vì sao code viết như vậy, vì sao người ta thiết kế ngôn ngữ như vậy. Ý này tôi học từ bài nói [Math 2.0](https://teorth.github.io/tao-web/slides/math-2-0-caltech-2026.pdf) của Terence Tao. Ông nói về toán: giải được bài chưa phải là đích cuối cùng, quan trọng hơn là con người có hiểu toán hay không. AI càng giải được nhiều bài, khoảng cách giữa hai chuyện đó càng lộ rõ.

Người học võ phải luyện gân cốt. Gân cốt chưa vững, động tác cơ bản còn sai mà đã học chiêu khó thì dễ chấn thương. Học code cũng vậy, mà thời nay ai cũng muốn làm cái khó cho thật nhanh, còn căn bản thì bỏ qua.

Cách cũ ấy không bỏ qua fundamental, chỉ có điều quá lâu. Học gần xong mới được đụng vào code thật, mà thư viện bây giờ nhiều đến mức không ai học hết. Làm sao để sớm làm được việc mà vẫn nắm được fundamental? Nếu đã biết ít nhất một ngôn ngữ, tức là đã có sẵn chút gân cốt, bạn thử đi ngược lại thứ tự ấy: học một chiêu, luyện luôn gân cốt của chiêu ấy cho vững. Cách này gọi là **học ngược**:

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

Học xuôi hay học ngược, trước tiên cũng phải trả lời những câu hỏi chung này.

## Các câu hỏi chung trước khi học

Ngôn ngữ lập trình thì nhiều, mỗi cái một kiểu. Vậy mà trước khi học, cái nào cũng phải hỏi đi hỏi lại chín câu này:

<div align="center">

| No | Câu hỏi | Ví dụ |
| --- | --- | --- |
| 1 | Nó sinh ra để làm gì, có hợp với thứ mình muốn làm không? | PHP để làm website, C để viết hệ điều hành |
| 2 | Có nhiều người dùng, nhiều việc làm không? | JavaScript nhiều người dùng, Python nhiều tin tuyển dụng |
| 3 | Cài đặt và chạy chương trình đầu tiên thế nào? | Python gõ `python hello.py`, Java gõ `java Hello.java` |
| 4 | Cài thư viện bằng gì, tìm thư viện ở đâu? | JavaScript dùng npm, Rust dùng Cargo |
| 5 | Project tổ chức ra sao, test và debug bằng gì? | Rust để code trong thư mục `src`, chạy test bằng `cargo test` |
| 6 | Kiểm tra type trước khi chạy hay trong lúc chạy? | TypeScript kiểm tra trước, Python kiểm tra trong lúc chạy |
| 7 | Bộ nhớ tự dọn hay phải tự quản lý? | Java tự dọn, C phải tự quản lý |
| 8 | Gặp lỗi thì xử lý thế nào? | C# dùng exception, Go trả về lỗi |
| 9 | Làm nhiều việc cùng lúc bằng cách nào? | JavaScript dùng `await`, Java dùng thread |

</div>

Riêng bốn câu cuối này, biết câu trả lời chưa đủ, còn phải hiểu vì sao người ta thiết kế như vậy.

## Một số loại ngôn ngữ phổ biến trong lập trình

Ngôn ngữ nào ra đời cũng vì có người chưa vừa lòng với những ngôn ngữ thời đó. Mười hai ngôn ngữ dưới đây, cái nào cũng có một câu chuyện như vậy:

<div align="center">

| No | Ngôn ngữ | Loại | Ai tạo ra, vì sao | Dùng để làm gì | Docs | Source code | Forum | Video giới thiệu |
|---|---|---|---|---|---|---|---|---|
| 1 | **[JavaScript](https://tc39.es/)** | Imperative, OOP, functional | [Brendan Eich](https://tc39.es/ecma262/#sec-intro) (Netscape), 1995. HTML chỉ hiển thị được nội dung. Có JavaScript thì trang web biết phản ứng với người dùng, mà người không chuyên cũng viết được | Trang web, backend (Node.js) | [Chuẩn ECMAScript](https://tc39.es/ecma262/) | [V8](https://github.com/v8/v8) | [TC39](https://es.discourse.group/) (bàn về chuẩn) | [Xem](https://youtu.be/TdJrj8Up9Hk) |
| 2 | **SQL** | **Declarative** | [Don Chamberlin và Raymond Boyce](https://www.ibm.com/history/relational-database) (IBM), những năm 1970. Trước đó, muốn lấy dữ liệu phải viết cả một chương trình chỉ cách tìm. Có SQL thì chỉ cần nói muốn lấy gì, database tự tìm | Truy vấn cơ sở dữ liệu | [PostgreSQL Docs](https://www.postgresql.org/docs/) | [PostgreSQL](https://github.com/postgres/postgres), [SQLite](https://github.com/sqlite/sqlite) | [PostgreSQL Lists](https://lists.postgresql.org/) | – |
| 3 | **[Python](https://www.python.org/)** | Imperative, procedural, OOP, functional | [Guido van Rossum](https://docs.python.org/3/faq/general.html#why-was-python-created-in-the-first-place), 1989. Viết C thì lâu, shell script thì không gọi được hết chức năng của hệ điều hành. Python dễ viết hơn C và làm được nhiều hơn shell script | AI, dữ liệu, tự động hóa | [Python Docs](https://docs.python.org) | [CPython](https://github.com/python/cpython) | [Python Discuss](https://discuss.python.org/) | [Xem](https://youtu.be/d81BcsZmAW4) |
| 4 | **[TypeScript](https://www.typescriptlang.org/)** | Imperative, OOP, functional | [Anders Hejlsberg và đồng nghiệp](https://learn.microsoft.com/en-us/archive/blogs/somasegar/typescript-javascript-development-at-application-scale) (Microsoft), 2012. JavaScript vốn để viết script nhỏ, code lớn lên thì rất khó sửa. TypeScript thêm type để bắt lỗi sớm, mà vẫn dùng được mọi thứ của JavaScript | Ứng dụng web lớn, JavaScript có type | [TypeScript Docs](https://www.typescriptlang.org/docs/) | [TypeScript](https://github.com/microsoft/TypeScript) | [Cộng đồng TypeScript](https://www.typescriptlang.org/community/) | – |
| 5 | **[Java](https://www.java.com/)** | Imperative, OOP | [James Gosling và đồng nghiệp](https://computerhistory.org/profile/james-gosling/) (Sun), 1991. C++ phải biên dịch lại cho từng loại máy. Java chạy trên virtual machine, nên viết một lần là chạy được trên nhiều loại máy | Phần mềm doanh nghiệp, Android | [Dev.java](https://dev.java/) | [OpenJDK](https://github.com/openjdk/jdk) | [Stack Overflow](https://stackoverflow.com/questions/tagged/java) | [Xem](https://youtu.be/8kEfqi5okKQ) |
| 6 | **[C#](https://dotnet.microsoft.com/en-us/languages/csharp)** | Imperative, OOP, functional | [Anders Hejlsberg và đồng nghiệp](https://learn.microsoft.com/en-us/archive/msdn-magazine/2000/september/sharp-new-language-csharp-offers-the-power-of-c-and-simplicity-of-visual-basic) (Microsoft), 2000. C++ mạnh nhưng khó viết, Visual Basic dễ viết nhưng làm được ít hơn. C# muốn vừa mạnh như C++, vừa dễ như Visual Basic | Ứng dụng Windows, web, game (Unity) | [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/) | [Roslyn](https://github.com/dotnet/roslyn) | [Cộng đồng .NET](https://dotnet.microsoft.com/en-us/platform/community) | [Java vs .NET](https://youtu.be/2PUPH0wigsU) |
| 7 | **[C++](https://isocpp.org/)** | Imperative, procedural, OOP | [Bjarne Stroustrup](https://www.stroustrup.com/bs_faq.html#invention) (Bell Labs), 1979. Simula có class nên dễ tổ chức code, C thì chạy nhanh. C++ đưa class vào C để có cả hai | Game, trình duyệt, phần mềm cần tốc độ | [ISO C++](https://isocpp.org/) | [LLVM/Clang](https://github.com/llvm/llvm-project), [GCC](https://github.com/gcc-mirror/gcc) | [ISO C++](https://isocpp.org/std/forums) | [Xem](https://youtu.be/i76xPeDr8QA) |
| 8 | **[C](https://www.open-std.org/jtc1/sc22/wg14/)** | Imperative, procedural | [Dennis Ritchie](https://csapp.cs.cmu.edu/2e/docs/chistory.html) (Bell Labs), khoảng 1972. Viết hệ điều hành bằng assembly thì quá cực, ngôn ngữ B lại chậm và không có type. C thêm type vào B, đủ nhanh để viết Unix | Hệ điều hành, thiết bị nhúng | [ISO C (WG14)](https://www.open-std.org/jtc1/sc22/wg14/) | [GCC](https://github.com/gcc-mirror/gcc), [LLVM/Clang](https://github.com/llvm/llvm-project) | [Stack Overflow](https://stackoverflow.com/questions/tagged/c) | – |
| 9 | **[Rust](https://rust-lang.org/)** | Imperative, functional | [Graydon Hoare](https://prev.rust-lang.org/en-US/faq.html), 2006. C và C++ chạy nhanh nhưng dễ mắc lỗi bộ nhớ. Rust cũng nhanh như vậy, nhưng bắt các lỗi đó ngay lúc biên dịch | Phần mềm hệ thống, CLI | [The Rust Book](https://doc.rust-lang.org/book/) | [rust](https://github.com/rust-lang/rust) | [Rust Users](https://users.rust-lang.org) | [Xem](https://youtu.be/LAy7EfGF_1w) |
| 10 | **[PHP](https://www.php.net/)** | Imperative, procedural, OOP | [Rasmus Lerdorf](https://www.pcworld.com/article/460012/php_creator_extolls_languages_modest_start.html), 1994. Viết web bằng C hay Perl thì phải viết rất nhiều code chỉ để in ra HTML. PHP cho viết thẳng HTML, chỗ nào cần xử lý thì chèn code vào | Website, WordPress | [PHP Docs](https://www.php.net/docs) | [php-src](https://github.com/php/php-src) | [Cộng đồng PHP](https://www.php.net/support.php) | [Xem](https://youtu.be/ozTMD4KxqPY) |
| 11 | **[Go](https://go.dev/)** | Imperative, procedural | [Robert Griesemer, Rob Pike và Ken Thompson](https://go.dev/doc/faq#history) (Google), 2007. Lúc đó phải chọn một trong ba: biên dịch nhanh, chạy nhanh hoặc dễ viết. Go muốn có cả ba | Cloud, backend (Docker, Kubernetes) | [Go Docs](https://go.dev/doc/) | [go](https://github.com/golang/go) | [Go Forum](https://forum.golangbridge.org/) | [Xem](https://youtu.be/iN69QnqCp4M) |
| 12 | **[Pascal](https://www.freepascal.org/)** | Imperative, procedural | [Niklaus Wirth](https://cacm.acm.org/magazines/2021/3/250705-50-years-of-pascal/fulltext) (ETH Zurich), 1970. Fortran và Algol chủ yếu để tính toán khoa học, Algol còn nhiều phần rắc rối. Pascal bỏ bớt phần rắc rối, nên dễ dạy và viết được nhiều loại chương trình | Dạy lập trình, ứng dụng desktop | [Free Pascal](https://www.freepascal.org/docs.html) | [Free Pascal](https://gitlab.com/freepascal.org/fpc/source) | [Lazarus](https://forum.lazarus.freepascal.org/) | [Xem](https://youtu.be/UI0PX0-M6wg) |

</div>

Đông người dùng nhất là JavaScript, còn tin tuyển dụng nhắc đến nhiều nhất lại là Python.

<div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: flex-start; gap: 1.5rem">

<svg viewBox="0 0 360 332" width="400" style="max-width: 100%; height: auto; font-family: inherit" role="img" aria-label="% developer đã dùng: JavaScript 62,0%, SQL 58,4%, Python 58,0%, TypeScript 43,8%, Java 27,6%, C# 27,1%, C++ 24,3%, C 21,8%, Rust 18,0%, PHP 17,7%, Go 16,5%, Pascal 1,9%">
<text x="180" y="22" text-anchor="middle" font-size="17" font-weight="700" fill="rgb(var(--black))">% developer đã dùng</text>
<text x="88" y="54" text-anchor="end" font-size="14" fill="rgb(var(--black))">JavaScript</text>
<path d="M96 42H293.0a3 3 0 0 1 3 3V53a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>JavaScript 62,0%</title></path>
<text x="303.0" y="54" font-size="14" fill="rgb(var(--gray))">62,0%</text>
<text x="88" y="78" text-anchor="end" font-size="14" fill="rgb(var(--black))">SQL</text>
<path d="M96 66H281.4a3 3 0 0 1 3 3V77a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>SQL 58,4%</title></path>
<text x="291.4" y="78" font-size="14" fill="rgb(var(--gray))">58,4%</text>
<text x="88" y="102" text-anchor="end" font-size="14" fill="rgb(var(--black))">Python</text>
<path d="M96 90H280.1a3 3 0 0 1 3 3V101a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>Python 58,0%</title></path>
<text x="290.1" y="102" font-size="14" fill="rgb(var(--gray))">58,0%</text>
<text x="88" y="126" text-anchor="end" font-size="14" fill="rgb(var(--black))">TypeScript</text>
<path d="M96 114H234.3a3 3 0 0 1 3 3V125a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>TypeScript 43,8%</title></path>
<text x="244.3" y="126" font-size="14" fill="rgb(var(--gray))">43,8%</text>
<text x="88" y="150" text-anchor="end" font-size="14" fill="rgb(var(--black))">Java</text>
<path d="M96 138H182.0a3 3 0 0 1 3 3V149a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>Java 27,6%</title></path>
<text x="192.0" y="150" font-size="14" fill="rgb(var(--gray))">27,6%</text>
<text x="88" y="174" text-anchor="end" font-size="14" fill="rgb(var(--black))">C#</text>
<path d="M96 162H180.4a3 3 0 0 1 3 3V173a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>C# 27,1%</title></path>
<text x="190.4" y="174" font-size="14" fill="rgb(var(--gray))">27,1%</text>
<text x="88" y="198" text-anchor="end" font-size="14" fill="rgb(var(--black))">C++</text>
<path d="M96 186H171.4a3 3 0 0 1 3 3V197a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>C++ 24,3%</title></path>
<text x="181.4" y="198" font-size="14" fill="rgb(var(--gray))">24,3%</text>
<text x="88" y="222" text-anchor="end" font-size="14" fill="rgb(var(--black))">C</text>
<path d="M96 210H163.3a3 3 0 0 1 3 3V221a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>C 21,8%</title></path>
<text x="173.3" y="222" font-size="14" fill="rgb(var(--gray))">21,8%</text>
<text x="88" y="246" text-anchor="end" font-size="14" fill="rgb(var(--black))">Rust</text>
<path d="M96 234H151.1a3 3 0 0 1 3 3V245a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>Rust 18,0%</title></path>
<text x="161.1" y="246" font-size="14" fill="rgb(var(--gray))">18,0%</text>
<text x="88" y="270" text-anchor="end" font-size="14" fill="rgb(var(--black))">PHP</text>
<path d="M96 258H150.1a3 3 0 0 1 3 3V269a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>PHP 17,7%</title></path>
<text x="160.1" y="270" font-size="14" fill="rgb(var(--gray))">17,7%</text>
<text x="88" y="294" text-anchor="end" font-size="14" fill="rgb(var(--black))">Go</text>
<path d="M96 282H146.2a3 3 0 0 1 3 3V293a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>Go 16,5%</title></path>
<text x="156.2" y="294" font-size="14" fill="rgb(var(--gray))">16,5%</text>
<text x="88" y="318" text-anchor="end" font-size="14" fill="rgb(var(--black))">Pascal</text>
<path d="M96 306H99.1a3 3 0 0 1 3 3V317a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>Pascal 1,9%</title></path>
<text x="109.1" y="318" font-size="14" fill="rgb(var(--gray))">1,9%</text>
</svg>

<svg viewBox="0 0 360 236" width="400" style="max-width: 100%; height: auto; font-family: inherit" role="img" aria-label="% tin tuyển dụng nhắc đến: Python 10,7%, SQL 7,7%, Java 4,4%, JavaScript 3,1%, C++ 2,7%, TypeScript 2,6%, C# 1,5%, Rust 0,7%">
<text x="180" y="22" text-anchor="middle" font-size="17" font-weight="700" fill="rgb(var(--black))">% tin tuyển dụng nhắc đến</text>
<text x="88" y="54" text-anchor="end" font-size="14" fill="rgb(var(--black))">Python</text>
<path d="M96 42H293.0a3 3 0 0 1 3 3V53a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>Python 10,7%</title></path>
<text x="303.0" y="54" font-size="14" fill="rgb(var(--gray))">10,7%</text>
<text x="88" y="78" text-anchor="end" font-size="14" fill="rgb(var(--black))">SQL</text>
<path d="M96 66H236.9a3 3 0 0 1 3 3V77a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>SQL 7,7%</title></path>
<text x="246.9" y="78" font-size="14" fill="rgb(var(--gray))">7,7%</text>
<text x="88" y="102" text-anchor="end" font-size="14" fill="rgb(var(--black))">Java</text>
<path d="M96 90H175.2a3 3 0 0 1 3 3V101a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>Java 4,4%</title></path>
<text x="185.2" y="102" font-size="14" fill="rgb(var(--gray))">4,4%</text>
<text x="88" y="126" text-anchor="end" font-size="14" fill="rgb(var(--black))">JavaScript</text>
<path d="M96 114H150.9a3 3 0 0 1 3 3V125a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>JavaScript 3,1%</title></path>
<text x="160.9" y="126" font-size="14" fill="rgb(var(--gray))">3,1%</text>
<text x="88" y="150" text-anchor="end" font-size="14" fill="rgb(var(--black))">C++</text>
<path d="M96 138H143.5a3 3 0 0 1 3 3V149a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>C++ 2,7%</title></path>
<text x="153.5" y="150" font-size="14" fill="rgb(var(--gray))">2,7%</text>
<text x="88" y="174" text-anchor="end" font-size="14" fill="rgb(var(--black))">TypeScript</text>
<path d="M96 162H141.6a3 3 0 0 1 3 3V173a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>TypeScript 2,6%</title></path>
<text x="151.6" y="174" font-size="14" fill="rgb(var(--gray))">2,6%</text>
<text x="88" y="198" text-anchor="end" font-size="14" fill="rgb(var(--black))">C#</text>
<path d="M96 186H121.0a3 3 0 0 1 3 3V197a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>C# 1,5%</title></path>
<text x="131.0" y="198" font-size="14" fill="rgb(var(--gray))">1,5%</text>
<text x="88" y="222" text-anchor="end" font-size="14" fill="rgb(var(--black))">Rust</text>
<path d="M96 210H106.1a3 3 0 0 1 3 3V221a3 3 0 0 1 -3 3H96Z" fill="rgb(var(--black))" fill-opacity="0.75"><title>Rust 0,7%</title></path>
<text x="116.1" y="222" font-size="14" fill="rgb(var(--gray))">0,7%</text>
</svg>

</div>

<p style="text-align: center"><em>Nguồn: <a href="https://survey.stackoverflow.co/2026/technology/data">Stack Overflow 2026</a> (Pascal tính theo Delphi), <a href="https://www.seekerscore.com/blog/most-requested-programming-languages-2026">SeekerScore 7/2026</a> (mọi ngành nghề, chưa có số của C, PHP, Go và Pascal)</em></p>

Chọn xong ngôn ngữ thì chạy thử một chương trình nhỏ, rồi làm quen với những công cụ này.

<div align="center">

| No | Ngôn ngữ | Chạy thử | Thư viện | Project, test, debug |
| --- | --- | --- | --- | --- |
| 1 | **JavaScript** | <span style="white-space: nowrap">`node hello.js`</span> hoặc <span style="white-space: nowrap">`bun hello.js`</span> | npm, pnpm, Bun | `package.json`, <span style="white-space: nowrap">`node --test`</span> hoặc <span style="white-space: nowrap">`bun test`</span>, DevTools |
| 2 | **SQL** | <span style="white-space: nowrap">`psql -f hello.sql`</span> (PostgreSQL) | – | – |
| 3 | **Python** | <span style="white-space: nowrap">`python hello.py`</span> hoặc <span style="white-space: nowrap">`uv run hello.py`</span> | pip, uv | `pyproject.toml`, pytest, `pdb` |
| 4 | **TypeScript** | <span style="white-space: nowrap">`node hello.ts`</span> hoặc <span style="white-space: nowrap">`bun hello.ts`</span> | npm, pnpm, Bun | `tsconfig.json`, `tsc` để kiểm tra type, còn lại như JavaScript |
| 5 | **Java** | <span style="white-space: nowrap">`java Hello.java`</span> | Maven, Gradle | `pom.xml`, JUnit, `jdb` |
| 6 | **C#** | <span style="white-space: nowrap">`dotnet run`</span> | NuGet | `.csproj`, <span style="white-space: nowrap">`dotnet test`</span>, Visual Studio |
| 7 | **C++** | <span style="white-space: nowrap">`g++ hello.cpp`</span> rồi <span style="white-space: nowrap">`./a.out`</span> | vcpkg, Conan | `CMakeLists.txt`, GoogleTest, `gdb` |
| 8 | **C** | <span style="white-space: nowrap">`gcc hello.c`</span> rồi <span style="white-space: nowrap">`./a.out`</span> | vcpkg, Conan | `CMakeLists.txt`, CTest, `gdb` |
| 9 | **Rust** | <span style="white-space: nowrap">`cargo run`</span> | Cargo | `Cargo.toml`, <span style="white-space: nowrap">`cargo test`</span>, <span style="white-space: nowrap">`rust-gdb`</span> |
| 10 | **PHP** | <span style="white-space: nowrap">`php hello.php`</span> | Composer | `composer.json`, PHPUnit, Xdebug |
| 11 | **Go** | <span style="white-space: nowrap">`go run hello.go`</span> | <span style="white-space: nowrap">`go get`</span> | `go.mod`, <span style="white-space: nowrap">`go test`</span>, Delve |
| 12 | **Pascal** | <span style="white-space: nowrap">`fpc hello.pas`</span> rồi <span style="white-space: nowrap">`./hello`</span> | fppkg | `.lpi` (Lazarus), FPCUnit, `gdb` |

</div>

Chạy được rồi mới tới fundamental. Phần này có gặp trong code thật thì mới thấm.

## Công thức học ngược

<p style="text-align: center"><strong>Code thật → Pattern → Tự làm → Vì sao</strong></p>

Công thức này không kén ngôn ngữ, cái nào cũng đi đủ bốn bước ấy. Ví dụ:

<div align="center">

| Ngôn ngữ | Code thật | Pattern | Tự làm | Vì sao |
| --- | --- | --- | --- | --- |
| **JavaScript** | [Uptime Kuma](https://github.com/louislam/uptime-kuma), để theo dõi website | Kiểm tra đăng nhập, làm việc, trả kết quả, có lỗi thì `catch` (64 chỗ) | Viết hàm tải dữ liệu từ một API, tải được hay không cũng trả kết quả | Vì sao phải có `catch`? |
| **Python** | [Django](https://github.com/django/django), để làm web | Kế thừa một class, viết lại một hàm, trong đó gọi `super()` (hơn 1.100 hàm) | Viết một class kế thừa `list`, mỗi lần thêm phần tử thì in ra | Vì sao phải gọi `super()`? |
| **Rust** | [ripgrep](https://github.com/BurntSushi/ripgrep), để tìm chữ trong file | Builder: tạo ra, chỉnh từng lựa chọn, rồi `build()` (15 builder) | Viết builder tạo một lời chào, chỉnh được tên và ngôn ngữ | Vì sao phải dùng builder? |
| **Go** | [GitHub CLI](https://github.com/cli/cli), để dùng GitHub bằng lệnh | Mỗi lệnh chia ba phần: struct giữ lựa chọn, hàm đọc flag, hàm chạy (hơn 150 lệnh) | Viết một lệnh in lời chào, tách đủ ba phần | Vì sao phải tách hàm chạy riêng? |

</div>

### Chọn code thật để đọc

**Code thật** là code của những sản phẩm đang có người dùng. Đọc nó mới biết người trong nghề dùng ngôn ngữ mình đang học ra sao. Chọn vài repo gần với thứ mình định làm: làm web thì đọc repo web, làm game thì đọc repo game.

Repo lớn thì không ai đọc hết. Django hay GitHub CLI đều hơn 110.000 dòng code. Mà đọc hết để làm gì, chỉ cần tìm những cách viết lặp đi lặp lại trong đó.

### Tìm pattern

Cách viết lặp lại như vậy gọi là **pattern**. Như đoạn này trong Uptime Kuma, tôi đã viết gọn lại:

```js
socket.on("shrinkDatabase", async (callback) => {
    try {
        checkLogin(socket);
        await Database.shrink();
        callback({ ok: true });
    } catch (error) {
        callback({ ok: false, msg: error.message });
    }
});
```

Uptime Kuma có 64 chỗ viết theo khung này. Mỗi chỗ một việc, nhưng chỗ nào cũng kiểm tra đăng nhập, làm việc, trả kết quả, có lỗi thì báo. Hiểu được chỗ này là đọc được 63 chỗ kia.

Pattern nào gặp nhiều thì học trước, pattern nào hiếm thì gặp rồi hãy tra. [Bài của MDN về cách học](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Soft_skills/Research_and_learning) cũng nói học web chủ yếu là học giải quyết vấn đề và học pattern, không phải học thật nhiều cú pháp.

Muốn biết pattern nào gặp nhiều thì phải đếm. Hỏi chung chung thì có khi AI chỉ đoán, cho nên phải bắt nó tìm thẳng trong code:

> Tìm trong repo này những đoạn code viết theo cùng một khung, lặp lại ở nhiều file. Với mỗi khung, cho tôi ba ví dụ kèm tên file, rồi viết script đếm xem có bao nhiêu chỗ như vậy. Bỏ qua file test và generated code.

Có kết quả rồi cũng khoan tin. Mở vài file ra xem những đoạn đó có giống nhau thật không, script có đếm sót chỗ nào không.

### Tự viết lại

Trước hết, đọc kỹ một đoạn code có pattern vừa tìm được, chỗ nào không hiểu thì hỏi AI hoặc tra docs. Hiểu từng dòng rồi thì đóng file lại và **tự làm**: viết một chương trình nhỏ dùng pattern đó, không nhìn code mẫu, cũng không nhờ AI.

[Một nghiên cứu](https://arxiv.org/abs/2601.20245v3) cho 52 developer học một thư viện mới. Đến khi kiểm tra về thư viện đó, nhóm dùng AI lúc học có điểm thấp hơn nhóm tự làm, thua nhiều nhất ở phần debug. Cho nên viết xong mới đưa cho AI review. Cách "viết trước, sửa sau" này tôi có bàn kỹ hơn trong bài [How to learn?](/chlog/blog/how_to_learn/).

### Hỏi vì sao

Viết được rồi thì hỏi tiếp: **vì sao** lại viết như vậy? Chưa trả lời được thì mới chỉ là bắt chước. Như bốn câu trong bảng trên, tra docs sẽ thấy:

- **JavaScript:** Chương trình JavaScript [mỗi lúc chỉ làm được một việc](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Introducing), nên việc nào lâu thì chạy riêng, còn `await` chờ kết quả. Việc đó hỏng thì `await` [ném lỗi ra](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await). Không có `catch` thì người dùng không biết là hỏng, mà Node.js mặc định [còn dừng luôn cả chương trình](https://nodejs.org/api/cli.html#--unhandled-rejectionsmode).
- **Python:** Class con viết lại một hàm thì Python chỉ chạy hàm mới, bỏ qua hàm của class cha. Muốn [làm thêm chứ không thay hẳn](https://docs.python.org/3/tutorial/classes.html#inheritance) thì phải tự gọi hàm cũ ấy bằng `super()`.
- **Rust:** Tham số của hàm trong Rust [không có giá trị mặc định](https://rust-unofficial.github.io/patterns/patterns/creational/builder.html). Hàm có mười lựa chọn thì lần nào gọi cũng phải truyền đủ mười. Builder đặt sẵn giá trị cho từng lựa chọn, cần đổi cái nào thì chỉnh cái đó.
- **Go:** Trong Go, [hàm cũng là một giá trị](https://go.dev/tour/moretypes/24), nên cất được vào struct. Hàm chạy lấy mọi thứ từ struct đó, kể cả hàm tạo kết nối đến GitHub. Tách riêng hàm chạy thì lúc test chỉ cần đưa [một kết nối giả](https://github.com/cli/cli/blob/trunk/docs/testing.md) vào, không phải gọi GitHub thật.

Trả lời được những câu đó tức là đã nắm được một phần fundamental của ngôn ngữ.

Cách cũ dạy phần này trước, khi người học còn chưa kịp hỏi. Học ngược thì có câu hỏi rồi mới học, như học chiêu nào thì luyện gân cốt cho chiêu đó. Vững rồi mới sang chiêu khác.

## Các concern thực tế khi học ngôn ngữ

Công thức nghe thì gọn, nhưng bắt tay vào học vẫn hay vướng những câu này.

**Nên bắt đầu từ đâu?** Mở một repo lớn ra, thấy hàng trăm file, không biết đọc file nào. Đừng đọc lần lượt. Tìm pattern trước, rồi chỉ đọc những đoạn có pattern đó. Còn nếu chưa từng viết code, bạn nên học một khóa nhập môn trước, như [CS50](https://cs50.harvard.edu/x/) của Harvard.

**Thư viện quá nhiều, nên học cái nào?** Không ai đọc hết docs của ngần ấy thư viện, nên phải chọn. Repo nào cũng có một file ghi các thư viện nó dùng, như `package.json` của JavaScript hay `Cargo.toml` của Rust. Thư viện nào nhiều repo dùng nhất thì học trước. Muốn biết cách dùng thì tìm chỗ repo gọi nó, rồi học như một pattern.

**Học cú pháp xong lại quên thì sao?** Phải hiểu cú pháp mới đọc được code, nhưng hiểu chứ không cần thuộc. Cái nào hay gặp, viết vài lần là nhớ. Cái nào hiếm thì tra.

**AI trả lời sai mà mình không biết thì sao?** Người mới học rất khó nhận ra, vì AI sai mà nghe vẫn có lý. Cho nên phải so lại với docs, như ở bước cuối. Còn thư viện thì kiểm tra kỹ rồi hãy cài. [Một nghiên cứu năm 2024](https://arxiv.org/abs/2406.10279) thử 16 model, model nào cũng có lúc bịa ra thư viện không có thật. Kẻ xấu có thể đăng ký đúng cái tên đó rồi để sẵn mã độc bên trong.

**Dùng AI nhiều có mất kỹ năng không?** Nhiều developer cũng sợ như vậy. Theo [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/ai), lý do nhiều người nêu nhất khi tránh dùng AI là sợ mất kỹ năng, hoặc sợ mình đang dạy AI để nó thay mình. Cái gì cũng để AI viết thì dễ mất thật. Bởi vậy công thức này mới có bước tự làm.

**Đi làm rồi, không có thời gian học thì sao?** [Một developer mới đi làm](https://news.ycombinator.com/item?id=50210502) kể deadline gấp quá nên phải dùng AI, rốt cuộc không tích lũy được kinh nghiệm gì. Nếu bạn cũng vậy thì học ngay trong lúc làm, mỗi task một pattern: chọn một đoạn code hay gặp mà mình chưa hiểu, tự viết lại, rồi hỏi vì sao.

Tóm lại, dùng AI nhiều hay ít không quan trọng bằng có hiểu hay không.

<div align="center">

| | Dùng AI ít | Dùng AI nhiều |
| --- | --- | --- |
| **Hiểu ít** | Người mới | Phụ thuộc AI |
| **Hiểu nhiều** | Cách học cũ | **Học ngược** |

</div>

<p style="text-align: center"><em>Phỏng theo bảng bốn ô trong bài nói của Tao</em></p>

Mới học thì ai cũng hiểu ít, không có gì đáng ngại. Đáng ngại là hiểu ít mà dùng AI nhiều: code ra rất nhanh, còn sai ở đâu thì chịu. Học ngược là để sớm làm được việc: lúc học thì tự làm, lúc đi làm dùng AI nhiều mà vẫn hiểu.

Tôi chưa thấy nghiên cứu nào kiểm chứng cả bốn bước này, nên không dám nói chắc cách này tốt hơn. Được cái thử thì dễ. Tuần này bạn chọn một ngôn ngữ, học một pattern, rồi trả lời câu hỏi "vì sao" xem.

## Tương lai của ngôn ngữ lập trình

Ngày trước, muốn lập trình thì phải biết mã máy, có bài toán phải viết tay cả nghìn lệnh. Sang Fortran, [bài đó chỉ còn 47 lệnh](https://www.ibm.com/history/fortran). Từ đó về sau, phần lớn người lập trình không cần biết mã máy nữa.

Tôi nghĩ chuyện này có thể lặp lại thời AI. Hồi đó compiler viết mã máy thay mình, bây giờ AI viết code thay mình, nên có thể rồi cũng không cần biết cú pháp cụ thể nữa.

Nhưng nói với AI bằng tiếng người thì nó dễ hiểu sai, nên người ta đang tìm một loại ngôn ngữ bậc cao mới. Andrey Breslav, người tạo ra Kotlin, thử làm CodeSpeak: mình viết spec, AI viết code. Được vài tháng thì phải làm lại, vì [không mấy ai muốn viết spec](https://codespeak.dev/blog/spindle-20260713).

Lần trước là Fortran, lần này là gì thì chưa ai biết. Nhưng cú pháp có thay đổi thế nào thì vẫn cần người hiểu vì sao code viết như vậy.

Phần appendix có [một ví dụ với Blood](#học-ngược-với-blood), ngôn ngữ mới ra cuối năm 2026, và liệt kê [cái chung](#cái-chung-của-các-ngôn-ngữ), [cái riêng](#cái-riêng-của-từng-ngôn-ngữ) của 12 ngôn ngữ trong bài. Cuối cùng là [sự phát triển của tính toán](#sự-phát-triển-của-tính-toán), từ tính nhẩm đến AI.

## Appendix

### Học ngược với Blood

[Blood](https://github.com/anomalyco/blood) do nhóm làm OpenCode tạo ra. Ngôn ngữ này còn mới, AI rất dễ đoán mò, cho nên muốn học thì phải đọc code thật và docs.

Compiler đầu tiên của Blood viết bằng Rust. AI agent viết code thì nhanh, nhưng sửa xong phải ngồi chờ mới biết đúng hay sai, càng về sau càng lâu. [Kit Langton](https://www.theneuron.ai/explainer-articles/opencodes-creators-just-launched-blood-a-programming-language-built-for-the-ai-era/), người tạo ra Blood, phải viết lại compiler ấy bằng chính Blood. Với Blood, sửa chỗ nào thì chỉ kiểm tra lại phần liên quan đến chỗ đó. Mục tiêu là [sửa code xong, vài giây sau biết ngay đúng hay sai](https://github.com/anomalyco/blood/blob/HEAD/AGENTS.md).

**Code thật.** [bgrep](https://github.com/anomalyco/blood/tree/HEAD/apps/bgrep) là công cụ tìm chữ trong file, giống ripgrep, do chính nhóm Blood viết, dài hơn 26.000 dòng.

**Pattern.** Hàm nào cần đến thứ bên ngoài, như file hay hệ điều hành, thì ghi ra bằng `needs`. Test dùng `provide` để đưa thứ đó vào, thật hay giả đều được. Trong bgrep có hơn 230 hàm và hơn 240 test viết như vậy. Ví dụ trong README của Blood:

```rust
fn page_size() -> u64 needs { std.sys.Fs } {
    let text = std.sys.Fs.read_text("page_size.txt") ?? ""
    std.num.parse_u64(text.trim()) ?? 25
}

test "read the page size from a file" {
    provide { std.sys.MemFs } {
        std.sys.write_text("page_size.txt", "50\n")?
        assert page_size() == 50
    }
}
```

Hàm `page_size` phải đọc file nên ghi `needs { std.sys.Fs }`. Lúc test, `provide` đưa cho nó `MemFs`, tức là file giả nằm trong bộ nhớ. Còn sau `??` là giá trị dùng thay khi có lỗi.

**Tự làm.** Viết hàm đọc tên từ một file rồi trả về lời chào, không có file thì trả về "Chào bạn". Sau đó test hàm này mà không dùng file thật.

**Vì sao phải ghi `needs`?** Để lúc test [thay được file thật bằng file giả](https://github.com/anomalyco/blood#readme). Test như vậy chạy máy nào, lần nào cũng ra kết quả như nhau. AI agent sửa code liên tục, nên test phải nhanh và tin được.

Hiện Blood mới nhanh ở phần kiểm tra lỗi, còn biên dịch lại sau khi sửa code thì vẫn chưa bằng Rust. [Benchmark của chính nhóm](https://github.com/anomalyco/blood-benchmarks/blob/HEAD/benches/compile-scale/BUILD.md) dùng một project khoảng một triệu dòng, chia thành 50 package nối tiếp nhau. Sửa một dòng ở package nằm giữa rồi kiểm tra lỗi thì Blood mất 0,08 giây, Rust mất 7,57 giây. Còn biên dịch lại thì Blood mất 11,26 giây, Rust mất 7,37 giây.

Blood còn pre-alpha, học cho biết thì được, chưa nên đem vào sản phẩm thật.

### Cái chung của các ngôn ngữ

Phần phụ lục về các thành phần của ngôn ngữ được tổng hợp từ các nguồn như [MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript), [PostgreSQL Docs](https://www.postgresql.org/docs/current/), [Python Docs](https://docs.python.org/3/), [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html), [Java Tutorials](https://docs.oracle.com/javase/tutorial/), [C# Docs](https://learn.microsoft.com/en-us/dotnet/csharp/), [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), [chuẩn C](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf), [The Rust Book](https://doc.rust-lang.org/book/), [PHP Manual](https://www.php.net/manual/en/), [A Tour of Go](https://go.dev/tour/) và [Free Pascal Reference](https://www.freepascal.org/docs-html/current/ref/ref.html).

<div align="center">

| No | Cái chung | Các loại | Ví dụ cách viết |
| --- | --- | --- | --- |
| 1 | **Comment** | một dòng, nhiều dòng | `//`, `#`, `--`, `/* */` |
| 2 | **Biến** | đổi được, hoặc cố định (hằng số) | <span style="white-space: nowrap">`x = 1`</span>, <span style="white-space: nowrap">`let x = 1`</span>, <span style="white-space: nowrap">`int x = 1`</span>, <span style="white-space: nowrap">`x := 1`</span> |
| 3 | **Kiểu dữ liệu** | int, float, boolean, char, string | int: `int`, `i32`, `integer`, `number`<br>boolean: `bool`, `boolean` |
| 4 | **Null** | không có giá trị | `null`, `None`, `nil`, `nullptr` |
| 5 | **Toán tử** | cộng trừ nhân chia, chia lấy dư, so sánh, and, or, not | `&&` và `and`, `!` và `not` |
| 6 | **Điều kiện** | if, else if, else, switch case | `else if`, `elif`, `elseif`<br>`switch`, `match`, `case` |
| 7 | **Loop** | for, for each, while, do while, repeat until, break, continue | `for x in items`, `for (const x of items)`, `foreach ($items as $x)` |
| 8 | **Hàm** | tham số, return, đệ quy, hàm ẩn danh | `def`, `function`, `fn`, `func`<br>ẩn danh: `lambda`, `=>` |
| 9 | **Scope** | global, local, trong một block | `{ }`, thụt đầu dòng, `begin` và `end` |
| 10 | **Nhóm dữ liệu** | array, map, struct, class | map: `dict`, `Map`, `HashMap`, `map` |
| 11 | **Chia file, thư viện** | module, package | `import`, `use`, `using`, `#include`, `require`, `uses` |
| 12 | **Xử lý lỗi** | exception, hoặc trả lỗi về như một kết quả | `try` và `catch`, `try` và `except`, `Result`, <span style="white-space: nowrap">`err != nil`</span> |
| 13 | **Bộ nhớ** | stack, heap, tự dọn hoặc phải tự quản lý | garbage collector, `free`, ownership |
| 14 | **Làm nhiều việc cùng lúc** | thread, async | `async` và `await`, `new Thread`, `go` |

</div>

Không phải ngôn ngữ nào cũng có đủ những thứ này. Python, Rust và Go không có `do while`, còn JavaScript gộp int và float thành một kiểu `number`.

SQL thì đứng riêng một mình: câu truy vấn không có biến hay loop.

Thư viện chuẩn của các ngôn ngữ cũng có nhiều phần giống nhau:

<div align="center">

| No | Thư viện chuẩn | Ví dụ |
| --- | --- | --- |
| 1 | **Nhập, xuất** | `print`, `console.log`, `printf`, `System.out.println` |
| 2 | **Chuỗi** | `split`, `explode`, `strings.Split`, `strtok` |
| 3 | **Toán** | `Math.sqrt`, `math.sqrt`, `sqrt` |
| 4 | **Ngày giờ** | `Date`, `datetime`, `java.time`, `std::chrono` |
| 5 | **Đọc, ghi file** | `open`, `fopen`, `Files.readString`, `std::fs` |
| 6 | **Cấu trúc dữ liệu** | `list`, `ArrayList`, `Vec`, `std::vector` |
| 7 | **JSON** | `JSON.parse`, `json.loads`, `json_decode`, `System.Text.Json` |
| 8 | **Network** | `urllib.request`, `net/http`, `HttpClient` |

</div>

Những thứ này có sẵn nhiều hay ít thì tùy ngôn ngữ. Python cài xong là có gần đủ thứ để dùng, docs gọi là ["batteries included"](https://docs.python.org/3/tutorial/stdlib.html#batteries-included). C và Rust thì kiệm hơn, muốn đọc JSON cũng phải cài thêm thư viện.

### Cái riêng của từng ngôn ngữ

Cái riêng phần lớn do tư duy thiết kế: người tạo ra ngôn ngữ coi trọng điều gì thì ngôn ngữ có sẵn thứ để làm điều đó.

<div align="center">

| No | Ngôn ngữ | Khái niệm riêng | Vì sao có |
| --- | --- | --- | --- |
| 1 | **JavaScript** | [event loop](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model), [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises), [prototype](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain), [hoisting](https://developer.mozilla.org/en-US/docs/Glossary/Hoisting), [`this`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this) | Trang web mà phải chờ thì bị đơ, nên [việc lâu phải chạy riêng](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model#never_blocking), có event loop và Promise lo. Object lấy được tính năng của object khác qua prototype, không cần class. Hàm không gắn chặt với object nào, nên `this` tùy vào cách gọi |
| 2 | **SQL** | [join](https://www.postgresql.org/docs/current/tutorial-join.html), [group by](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-GROUP), [transaction](https://www.postgresql.org/docs/current/tutorial-transactions.html), [index](https://www.postgresql.org/docs/current/indexes.html), [view](https://www.postgresql.org/docs/current/tutorial-views.html), [window function](https://www.postgresql.org/docs/current/tutorial-window.html) | Người viết chỉ nói muốn lấy gì, [database tự chọn cách tìm](https://www.postgresql.org/docs/current/planner-optimizer.html). Dữ liệu chia ra nhiều bảng nên phải join. Nhiều người sửa cùng lúc nên cần transaction. Có index thì tìm nhanh hơn |
| 3 | **Python** | [list comprehension](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions), [decorator](https://docs.python.org/3/glossary.html#term-decorator), [generator](https://docs.python.org/3/glossary.html#term-generator), [context manager](https://docs.python.org/3/glossary.html#term-context-manager), [GIL](https://docs.python.org/3/glossary.html#term-global-interpreter-lock) | [Code phải dễ đọc](https://peps.python.org/pep-0020/). List comprehension viết loop gọn trong một dòng, decorator nằm ngay trên đầu hàm, context manager thì khỏi phải viết đi viết lại `try` và `finally` |
| 4 | **TypeScript** | [union type](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types), [narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html), [structural typing](https://www.typescriptlang.org/docs/handbook/type-compatibility.html), [utility type](https://www.typescriptlang.org/docs/handbook/utility-types.html), [erased type](https://www.typescriptlang.org/docs/handbook/2/basic-types.html#erased-types) | [Thêm type mà không đổi cách JavaScript chạy](https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals), nên kiểm tra xong là bỏ type đi. JavaScript hay tạo object mà không cần class, nên type chỉ so cấu trúc. Một biến có lúc là số, có lúc là chuỗi, nên có union type và narrowing |
| 5 | **Java** | [checked exception](https://docs.oracle.com/javase/tutorial/essential/exceptions/catchOrDeclare.html), [annotation](https://docs.oracle.com/javase/tutorial/java/annotations/index.html), [type erasure](https://docs.oracle.com/javase/tutorial/java/generics/erasure.html), [record](https://docs.oracle.com/en/java/javase/25/language/records.html), [virtual thread](https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html) | Hạn chế lỗi bất ngờ: hàm có thể gặp lỗi gì thì [phải ghi ra cho người gọi biết](https://docs.oracle.com/javase/tutorial/essential/exceptions/runtime.html), đó là checked exception. Record để khỏi viết code lặp lại. Virtual thread rất nhẹ, nên mở được rất nhiều cùng lúc |
| 6 | **C#** | [LINQ](https://learn.microsoft.com/en-us/dotnet/csharp/linq/), [property](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/properties), [delegate](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates/), [event](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/events/), [extension method](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/extension-methods), [nullable reference type](https://learn.microsoft.com/en-us/dotnet/csharp/nullable-references) | C# coi phần mềm là [nhiều component ghép lại](https://www.artima.com/articles/delegates-components-and-simplexity), nên có sẵn property, delegate và event để các component làm việc với nhau. LINQ cho viết truy vấn ngay trong C#, sai type là compiler báo |
| 7 | **C++** | [RAII](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-raii), [smart pointer](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ss-smart), [template](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#s-templates), [reference](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-ptr-ref), [move](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-move-semantic), [operator overloading](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ss-overload) | [Thêm tính năng nhưng vẫn phải chạy nhanh](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ss-aims). Không dùng garbage collector, nên có RAII và smart pointer để bộ nhớ tự dọn khi hết scope. Có move thì khỏi phải copy dữ liệu |
| 8 | **C** | pointer, `malloc` và `free`, macro, header file, undefined behavior ([chuẩn C](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf)) | [Tin người viết code, giữ ngôn ngữ nhỏ và nhanh](https://www.open-std.org/jtc1/sc22/wg14/www/C99RationaleV5.10.pdf). Pointer và `malloc` cho làm việc thẳng với bộ nhớ. Lỡ viết sai thì có lỗi compiler không bắt buộc phải báo, gọi là undefined behavior |
| 9 | **Rust** | [ownership](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html), [borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html), [lifetime](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html), [shadowing](https://doc.rust-lang.org/book/ch03-01-variables-and-mutability.html#shadowing), [trait](https://doc.rust-lang.org/book/ch10-02-traits.html), [macro](https://doc.rust-lang.org/book/ch20-05-macros.html) | [An toàn bộ nhớ mà không cần garbage collector](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html). Compiler phải biết ai giữ giá trị (ownership), ai chỉ mượn (borrowing), mượn được bao lâu (lifetime). Biến mặc định không đổi được, nên có shadowing để dùng lại tên cũ |
| 10 | **PHP** | [superglobal](https://www.php.net/manual/en/language.variables.superglobals.php), [session](https://www.php.net/manual/en/intro.session.php), [associative array](https://www.php.net/manual/en/language.types.array.php), [trait](https://www.php.net/manual/en/language.oop5.traits.php), [magic method](https://www.php.net/manual/en/language.oop5.magic.php) | [Sinh ra để làm web](https://www.php.net/manual/en/intro-whatis.php). Dữ liệu người dùng gửi lên có sẵn trong superglobal. Mỗi request chạy riêng, nên cần session để nhớ người dùng. Class chỉ kế thừa được một class, nên có trait để dùng lại code |
| 11 | **Go** | [goroutine](https://go.dev/tour/concurrency/1), [channel](https://go.dev/tour/concurrency/2), [`select`](https://go.dev/tour/concurrency/5), [`defer`](https://go.dev/tour/flowcontrol/12), [slice](https://go.dev/tour/moretypes/7), [implicit interface](https://go.dev/tour/methods/10) | [Code phải gọn](https://go.dev/doc/faq#principles), nên type có đủ hàm là tự khớp interface, không cần khai báo. Go ra đời lúc máy nhiều nhân bắt đầu phổ biến, nên có goroutine và channel để [làm nhiều việc cùng lúc cho dễ](https://go.dev/doc/faq#goroutines) |
| 12 | **Pascal** | [unit](https://www.freepascal.org/docs-html/current/ref/refse116.html), [block](https://www.freepascal.org/docs-html/current/ref/refse119.html), [set](https://www.freepascal.org/docs-html/current/ref/refsu16.html), [record](https://www.freepascal.org/docs-html/current/ref/refsu15.html), [`with`](https://www.freepascal.org/docs-html/current/ref/refsu65.html) | Giữ ít khái niệm để [vừa dễ dạy, vừa viết được chương trình lớn](https://link.springer.com/article/10.1007/BF00264291). Dữ liệu thì gom bằng record và set, code thì chia theo block và unit |

</div>

Cũng có cái do hoàn cảnh mà ra. Nhờ có GIL mà [code của CPython đơn giản hơn](https://docs.python.org/3/glossary.html#term-global-interpreter-lock), đổi lại thread không tận dụng được hết máy nhiều nhân. Java có type erasure là [để code cũ vẫn chạy được](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.7).

Lại có cái trùng tên mà khác ruột, như trait của Rust và trait của PHP, nên rất dễ nhầm. [Một nghiên cứu](https://www.microsoft.com/en-us/research/publication/here-we-go-again/) đọc 450 câu hỏi trên Stack Overflow của người đang học thêm ngôn ngữ mới, thấy 276 câu hiểu sai vì mang cách nghĩ của ngôn ngữ cũ sang.

Còn những cái chung kia thì hiểu một lần, sang ngôn ngữ khác chỉ cần xem cách viết, rồi chạy thử để biết có giống không. Thời gian còn lại dành cho cái riêng.

### Sự phát triển của tính toán

Nghĩ cho cùng, ngôn ngữ lập trình sinh ra là để tính toán, vì không ai tính nhẩm được mãi. Mà chuyện tính toán thì có trước máy tính rất lâu. Khoảng 4.000 năm trước, người Babylon đã khắc [bảng bình phương của các số đến 59](https://mathshistory.st-andrews.ac.uk/HistTopics/Babylonian_mathematics/) lên đất sét để tra cho nhanh. Họ còn ghi lại cách giải từng bước một, sau này Donald Knuth gọi đó là [thuật toán](https://www.historyofinformation.com/detail.php?id=3920). Ở Trung Quốc, từ thế kỷ 4 trước Công nguyên, người ta [xếp que tre lên bàn chia ô](https://mathshistory.st-andrews.ac.uk/HistTopics/Chinese_numerals/) để tính.

Từ những cách tính đó, lý thuyết toán cứ phát triển dần. Thế kỷ 9, al-Khwarizmi viết cuốn sách [được xem là đầu tiên về đại số](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/), chữ "algorithm" cũng từ tên ông mà ra. Năm 1679, Leibniz hoàn thiện [hệ nhị phân](https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/), số nào cũng viết được bằng 0 và 1. Năm 1847, George Boole biến cả chuyện suy luận đúng sai thành phép tính, [chỉ cần AND, OR và NOT](https://www.computerhistory.org/revolution/digital-logic/12/269).

Đến năm 1936, Alan Turing chứng minh [chỉ cần một chiếc máy](https://mathshistory.st-andrews.ac.uk/Biographies/Turing/) là làm được việc của mọi chiếc máy tính toán khác, miễn là đưa đúng bản hướng dẫn. Bản hướng dẫn đó, bây giờ mình gọi là chương trình. Bảy năm sau, McCulloch và Pitts dùng logic để mô tả [mạng nơ-ron](https://www.computerhistory.org/timeline/1943/), nền móng của AI ngày nay.

Lý thuyết thì đã có, còn tính thì phần lớn vẫn nhờ người. Thời Turing, "computer" là [những người ngồi tính tay](https://www.computerhistory.org/revolution/calculators/1/65), bài nào dài quá thì chia ra cho cả nhóm cùng tính.

Rồi máy làm thay người. Năm 1946, ENIAC ra mắt, [nhanh hơn mọi máy trước đó hơn 1.000 lần](https://www.computerhistory.org/timeline/1946/). Nhanh, nhưng cỗ máy ấy không nhớ được các bước, như chiếc Casio một dòng. Muốn tính bài khác thì phải nối lại dây, gạt lại công tắc.

Tính xong rồi bỏ thì một chiếc Casio như vậy cũng đủ. Nhưng người ta còn muốn viết ra cách tính, lưu lại để dùng tiếp. Năm 1948, một chiếc máy ở Manchester tên Baby [lần đầu chạy được chương trình lưu trong bộ nhớ](https://www.computerhistory.org/revolution/story/87), dài đúng 17 lệnh. Chín năm sau có [Fortran](https://www.ibm.com/history/fortran), nhà khoa học tự viết được công thức của mình, không cần biết mã máy.

Máy cũng nhỏ dần. Năm 1971, Intel gói [cả CPU vào một con chip](https://www.computerhistory.org/siliconengine/microprocessor-integrates-cpu-function-onto-a-single-chip/), tên là 4004. Ban đầu con chip ấy chỉ làm cho [một hãng calculator của Nhật](https://www.computerhistory.org/timeline/1971/), vậy mà bây giờ gần như máy tính nào cũng có CPU nằm gọn trong một con chip.

Máy tính làm được càng nhiều việc, ngôn ngữ mới ra đời càng nhiều. Khoảng năm 1972 có C để viết hệ điều hành Unix. Cũng trong những năm 1970 có SQL để lấy dữ liệu. Năm 1989, Guido van Rossum bắt đầu làm Python, vì viết bằng C lâu quá. Đến năm 1995 có JavaScript để trang web phản ứng được với người dùng. [Mười hai ngôn ngữ trong bài](#một-số-loại-ngôn-ngữ-phổ-biến-trong-lập-trình) đều ra đời như vậy: có việc mà ngôn ngữ cũ làm chưa tốt thì người ta làm ra ngôn ngữ mới.

Đến đây, máy không chỉ tính công thức nữa, tính toán đã thành phần mềm. Người viết phần mềm phải nghĩ trước từng trường hợp: bấm nút này thì làm gì, nhập sai thì báo gì. Đến AI thì không ai viết từng quy tắc nữa. Hỏi gì nó cũng trả lời, có vẻ đáp ứng được cả những yêu cầu không ai lường trước.

Nhìn lại thì lý thuyết, phần cứng, phần mềm, ngôn ngữ và thư viện phải có nhau mới đi lên được. Logic của Boole phải chờ 90 năm mới có [Claude Shannon đem vào mạch điện](https://www.computerhistory.org/revolution/digital-logic/12/269). Máy Baby có bộ nhớ mới lưu được chương trình. C ra đời là để viết Unix. AI cũng vậy: [Llama 3.1](https://arxiv.org/pdf/2407.21783) là mạng nơ-ron, train bằng thư viện PyTorch trên 16.000 GPU, loại chip [ban đầu làm ra để xử lý đồ họa](https://www.computerhistory.org/timeline/1999/).

<style>
.tt-ngang, .tt-doc { --tt-1: #257de0; --tt-2: #f2a600; --tt-3: #00b894; --tt-4: #ec4647; width: 100%; height: auto; margin: 1.5em auto; font-family: inherit; }
[data-theme='dark'] .tt-ngang, [data-theme='dark'] .tt-doc { --tt-1: #338ced; --tt-2: #d28e05; --tt-3: #00a888; --tt-4: #e03e52; }
.tt-ngang { display: block; }
.tt-doc { display: none; max-width: 340px; }
@media (max-width: 800px) { .tt-ngang { display: none; } .tt-doc { display: block; } }
</style>
<svg class="tt-ngang" viewBox="0 0 1040 150" role="img" aria-label="Các mốc của tính toán theo thời gian. Babylon, 2000 TCN: lý thuyết. Que tính, Thế kỷ 4 TCN: phần cứng. Đại số, Thế kỷ 9: lý thuyết. Nhị phân, 1679: lý thuyết. Boole, 1847: lý thuyết. Turing, 1936: lý thuyết. Mạch logic, 1937: lý thuyết và phần cứng. Mạng nơ-ron, 1943: lý thuyết. ENIAC, 1946: phần cứng. Baby, 1948: phần cứng và phần mềm. Fortran, 1957: ngôn ngữ, thư viện. Chip CPU, 1971: phần cứng. C, 1972: ngôn ngữ, thư viện. Unix, Viết bằng C: phần mềm và ngôn ngữ, thư viện. Python, 1989: ngôn ngữ, thư viện. JavaScript, 1995: ngôn ngữ, thư viện. GPU, 1999: phần cứng. PyTorch, 2017: ngôn ngữ, thư viện. Llama 3.1, 2024: lý thuyết và phần cứng và phần mềm và ngôn ngữ, thư viện.">
<path d="M30 100H1036M1029 95L1037 100L1029 105" fill="none" stroke="rgb(var(--gray))" stroke-width="2"/>
<circle cx="262" cy="14" r="6" fill="var(--tt-1)"/>
<text x="274" y="19" text-anchor="start" font-size="14.5" fill="rgb(var(--gray))">Lý thuyết</text>
<circle cx="380.8" cy="14" r="6" fill="var(--tt-2)"/>
<text x="392.8" y="19" text-anchor="start" font-size="14.5" fill="rgb(var(--gray))">Phần cứng</text>
<circle cx="499.6" cy="14" r="6" fill="var(--tt-3)"/>
<text x="511.6" y="19" text-anchor="start" font-size="14.5" fill="rgb(var(--gray))">Phần mềm</text>
<circle cx="611.2" cy="14" r="6" fill="var(--tt-4)"/>
<text x="623.2" y="19" text-anchor="start" font-size="14.5" fill="rgb(var(--gray))">Ngôn ngữ, thư viện</text>
<circle cx="32" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="32" cy="100" r="7" fill="var(--tt-1)"/>
<text x="32" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">2000 TCN</text>
<text x="32" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Babylon</text>
<circle cx="86" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="86" cy="100" r="7" fill="var(--tt-2)"/>
<text x="86" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">Thế kỷ 4 TCN</text>
<text x="86" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Que tính</text>
<circle cx="140" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="140" cy="100" r="7" fill="var(--tt-1)"/>
<text x="140" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">Thế kỷ 9</text>
<text x="140" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Đại số</text>
<circle cx="194" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="194" cy="100" r="7" fill="var(--tt-1)"/>
<text x="194" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1679</text>
<text x="194" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Nhị phân</text>
<circle cx="248" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="248" cy="100" r="7" fill="var(--tt-1)"/>
<text x="248" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1847</text>
<text x="248" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Boole</text>
<circle cx="302" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="302" cy="100" r="7" fill="var(--tt-1)"/>
<text x="302" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1936</text>
<text x="302" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Turing</text>
<circle cx="356" cy="100" r="11" fill="rgb(var(--surface))"/><path d="M356 100L356.0 109.0A9 9 0 0 1 356.0 91.0Z" fill="var(--tt-1)"/><path d="M356 100L356.0 91.0A9 9 0 0 1 356.0 109.0Z" fill="var(--tt-2)"/>
<text x="356" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1937</text>
<text x="356" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Mạch logic</text>
<circle cx="410" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="410" cy="100" r="7" fill="var(--tt-1)"/>
<text x="410" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1943</text>
<text x="410" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Mạng nơ-ron</text>
<circle cx="464" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="464" cy="100" r="7" fill="var(--tt-2)"/>
<text x="464" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1946</text>
<text x="464" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">ENIAC</text>
<circle cx="518" cy="100" r="11" fill="rgb(var(--surface))"/><path d="M518 100L518.0 109.0A9 9 0 0 1 518.0 91.0Z" fill="var(--tt-2)"/><path d="M518 100L518.0 91.0A9 9 0 0 1 518.0 109.0Z" fill="var(--tt-3)"/>
<text x="518" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1948</text>
<text x="518" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Baby</text>
<circle cx="572" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="572" cy="100" r="7" fill="var(--tt-4)"/>
<text x="572" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1957</text>
<text x="572" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Fortran</text>
<circle cx="626" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="626" cy="100" r="7" fill="var(--tt-2)"/>
<text x="626" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1971</text>
<text x="626" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Chip CPU</text>
<circle cx="680" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="680" cy="100" r="7" fill="var(--tt-4)"/>
<text x="680" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1972</text>
<text x="680" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">C</text>
<circle cx="734" cy="100" r="11" fill="rgb(var(--surface))"/><path d="M734 100L734.0 109.0A9 9 0 0 1 734.0 91.0Z" fill="var(--tt-3)"/><path d="M734 100L734.0 91.0A9 9 0 0 1 734.0 109.0Z" fill="var(--tt-4)"/>
<text x="734" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">Viết bằng C</text>
<text x="734" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Unix</text>
<circle cx="788" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="788" cy="100" r="7" fill="var(--tt-4)"/>
<text x="788" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1989</text>
<text x="788" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Python</text>
<circle cx="842" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="842" cy="100" r="7" fill="var(--tt-4)"/>
<text x="842" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1995</text>
<text x="842" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">JavaScript</text>
<circle cx="896" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="896" cy="100" r="7" fill="var(--tt-2)"/>
<text x="896" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">1999</text>
<text x="896" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">GPU</text>
<circle cx="950" cy="100" r="9" fill="rgb(var(--surface))"/><circle cx="950" cy="100" r="7" fill="var(--tt-4)"/>
<text x="950" y="64" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">2017</text>
<text x="950" y="81" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">PyTorch</text>
<circle cx="1004" cy="100" r="11" fill="rgb(var(--surface))"/><path d="M1004 100L1004.0 91.0A9 9 0 0 1 1013.0 100.0Z" fill="var(--tt-1)"/><path d="M1004 100L1013.0 100.0A9 9 0 0 1 1004.0 109.0Z" fill="var(--tt-2)"/><path d="M1004 100L1004.0 109.0A9 9 0 0 1 995.0 100.0Z" fill="var(--tt-3)"/><path d="M1004 100L995.0 100.0A9 9 0 0 1 1004.0 91.0Z" fill="var(--tt-4)"/>
<text x="1004" y="143" text-anchor="middle" font-size="13.5" fill="rgb(var(--gray))">2024</text>
<text x="1004" y="126" text-anchor="middle" font-size="15" font-weight="700" fill="rgb(var(--black))">Llama 3.1</text>
</svg>
<svg class="tt-doc" viewBox="0 0 313 696" role="img" aria-label="Các mốc của tính toán theo thời gian. Babylon, 2000 TCN: lý thuyết. Que tính, Thế kỷ 4 TCN: phần cứng. Đại số, Thế kỷ 9: lý thuyết. Nhị phân, 1679: lý thuyết. Boole, 1847: lý thuyết. Turing, 1936: lý thuyết. Mạch logic, 1937: lý thuyết và phần cứng. Mạng nơ-ron, 1943: lý thuyết. ENIAC, 1946: phần cứng. Baby, 1948: phần cứng và phần mềm. Fortran, 1957: ngôn ngữ, thư viện. Chip CPU, 1971: phần cứng. C, 1972: ngôn ngữ, thư viện. Unix, Viết bằng C: phần mềm và ngôn ngữ, thư viện. Python, 1989: ngôn ngữ, thư viện. JavaScript, 1995: ngôn ngữ, thư viện. GPU, 1999: phần cứng. PyTorch, 2017: ngôn ngữ, thư viện. Llama 3.1, 2024: lý thuyết và phần cứng và phần mềm và ngôn ngữ, thư viện.">
<path d="M126 72V692M121 685L126 693L131 685" fill="none" stroke="rgb(var(--gray))" stroke-width="2"/>
<circle cx="38" cy="12" r="6" fill="var(--tt-1)"/>
<text x="50" y="17" text-anchor="start" font-size="14" fill="rgb(var(--gray))">Lý thuyết</text>
<circle cx="172" cy="12" r="6" fill="var(--tt-2)"/>
<text x="184" y="17" text-anchor="start" font-size="14" fill="rgb(var(--gray))">Phần cứng</text>
<circle cx="38" cy="34" r="6" fill="var(--tt-3)"/>
<text x="50" y="39" text-anchor="start" font-size="14" fill="rgb(var(--gray))">Phần mềm</text>
<circle cx="172" cy="34" r="6" fill="var(--tt-4)"/>
<text x="184" y="39" text-anchor="start" font-size="14" fill="rgb(var(--gray))">Ngôn ngữ, thư viện</text>
<circle cx="126" cy="72" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="72" r="7" fill="var(--tt-1)"/>
<text x="106" y="77" text-anchor="end" font-size="14" fill="rgb(var(--gray))">2000 TCN</text>
<text x="146" y="77" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Babylon</text>
<circle cx="126" cy="105" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="105" r="7" fill="var(--tt-2)"/>
<text x="106" y="110" text-anchor="end" font-size="14" fill="rgb(var(--gray))">Thế kỷ 4 TCN</text>
<text x="146" y="110" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Que tính</text>
<circle cx="126" cy="138" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="138" r="7" fill="var(--tt-1)"/>
<text x="106" y="143" text-anchor="end" font-size="14" fill="rgb(var(--gray))">Thế kỷ 9</text>
<text x="146" y="143" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Đại số</text>
<circle cx="126" cy="171" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="171" r="7" fill="var(--tt-1)"/>
<text x="106" y="176" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1679</text>
<text x="146" y="176" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Nhị phân</text>
<circle cx="126" cy="204" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="204" r="7" fill="var(--tt-1)"/>
<text x="106" y="209" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1847</text>
<text x="146" y="209" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Boole</text>
<circle cx="126" cy="237" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="237" r="7" fill="var(--tt-1)"/>
<text x="106" y="242" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1936</text>
<text x="146" y="242" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Turing</text>
<circle cx="126" cy="270" r="11" fill="rgb(var(--surface))"/><path d="M126 270L126.0 279.0A9 9 0 0 1 126.0 261.0Z" fill="var(--tt-1)"/><path d="M126 270L126.0 261.0A9 9 0 0 1 126.0 279.0Z" fill="var(--tt-2)"/>
<text x="106" y="275" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1937</text>
<text x="146" y="275" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Mạch logic</text>
<circle cx="126" cy="303" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="303" r="7" fill="var(--tt-1)"/>
<text x="106" y="308" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1943</text>
<text x="146" y="308" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Mạng nơ-ron</text>
<circle cx="126" cy="336" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="336" r="7" fill="var(--tt-2)"/>
<text x="106" y="341" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1946</text>
<text x="146" y="341" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">ENIAC</text>
<circle cx="126" cy="369" r="11" fill="rgb(var(--surface))"/><path d="M126 369L126.0 378.0A9 9 0 0 1 126.0 360.0Z" fill="var(--tt-2)"/><path d="M126 369L126.0 360.0A9 9 0 0 1 126.0 378.0Z" fill="var(--tt-3)"/>
<text x="106" y="374" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1948</text>
<text x="146" y="374" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Baby</text>
<circle cx="126" cy="402" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="402" r="7" fill="var(--tt-4)"/>
<text x="106" y="407" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1957</text>
<text x="146" y="407" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Fortran</text>
<circle cx="126" cy="435" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="435" r="7" fill="var(--tt-2)"/>
<text x="106" y="440" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1971</text>
<text x="146" y="440" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Chip CPU</text>
<circle cx="126" cy="468" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="468" r="7" fill="var(--tt-4)"/>
<text x="106" y="473" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1972</text>
<text x="146" y="473" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">C</text>
<circle cx="126" cy="501" r="11" fill="rgb(var(--surface))"/><path d="M126 501L126.0 510.0A9 9 0 0 1 126.0 492.0Z" fill="var(--tt-3)"/><path d="M126 501L126.0 492.0A9 9 0 0 1 126.0 510.0Z" fill="var(--tt-4)"/>
<text x="106" y="506" text-anchor="end" font-size="14" fill="rgb(var(--gray))">Viết bằng C</text>
<text x="146" y="506" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Unix</text>
<circle cx="126" cy="534" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="534" r="7" fill="var(--tt-4)"/>
<text x="106" y="539" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1989</text>
<text x="146" y="539" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Python</text>
<circle cx="126" cy="567" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="567" r="7" fill="var(--tt-4)"/>
<text x="106" y="572" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1995</text>
<text x="146" y="572" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">JavaScript</text>
<circle cx="126" cy="600" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="600" r="7" fill="var(--tt-2)"/>
<text x="106" y="605" text-anchor="end" font-size="14" fill="rgb(var(--gray))">1999</text>
<text x="146" y="605" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">GPU</text>
<circle cx="126" cy="633" r="9" fill="rgb(var(--surface))"/><circle cx="126" cy="633" r="7" fill="var(--tt-4)"/>
<text x="106" y="638" text-anchor="end" font-size="14" fill="rgb(var(--gray))">2017</text>
<text x="146" y="638" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">PyTorch</text>
<circle cx="126" cy="666" r="11" fill="rgb(var(--surface))"/><path d="M126 666L126.0 657.0A9 9 0 0 1 135.0 666.0Z" fill="var(--tt-1)"/><path d="M126 666L135.0 666.0A9 9 0 0 1 126.0 675.0Z" fill="var(--tt-2)"/><path d="M126 666L126.0 675.0A9 9 0 0 1 117.0 666.0Z" fill="var(--tt-3)"/><path d="M126 666L117.0 666.0A9 9 0 0 1 126.0 657.0Z" fill="var(--tt-4)"/>
<text x="106" y="671" text-anchor="end" font-size="14" fill="rgb(var(--gray))">2024</text>
<text x="146" y="671" text-anchor="start" font-size="15" font-weight="700" fill="rgb(var(--black))">Llama 3.1</text>
</svg>

Vậy là AI cũng do người lập trình ra, và nó còn cần data để train. GPT-3 học từ [300 tỷ token](https://arxiv.org/pdf/2005.14165), Llama 3.1 học từ [15.600 tỷ token](https://arxiv.org/pdf/2407.21783). Data nhiều đến mức mình có cảm giác AI biết tất cả mọi thứ. Thực ra, mình đang so trí tuệ của bản thân với một model khổng lồ:

<div align="center">
<svg viewBox="0 0 360 330" width="460" style="max-width: 100%; height: auto; font-family: inherit" role="img" aria-label="Llama 3.1 học 15.600 tỷ token, GPT-3 học 300 tỷ token, một người đọc 60 năm được khoảng 0,44 tỷ token. Vẽ đúng tỷ lệ thì một người chỉ là một chấm nhỏ.">
<rect x="30" y="10" width="300" height="300" fill="rgb(var(--black))" fill-opacity="0.1" stroke="rgb(var(--gray))"/>
<text x="180" y="120" text-anchor="middle" font-size="20" font-weight="700" fill="rgb(var(--black))">Llama 3.1</text>
<text x="180" y="144" text-anchor="middle" font-size="15" fill="rgb(var(--gray))">15.600 tỷ token</text>
<rect x="30" y="268.4" width="41.6" height="41.6" fill="rgb(var(--black))" fill-opacity="0.45"/>
<text x="80" y="288" font-size="15" font-weight="700" fill="rgb(var(--black))">GPT-3</text>
<text x="80" y="305" font-size="13" fill="rgb(var(--gray))">300 tỷ token</text>
<rect x="289.2" y="300" width="1.6" height="1.6" fill="rgb(var(--black))"/>
<path d="M290 274V294M286 289L290 294L294 289" fill="none" stroke="rgb(var(--black))" stroke-width="1.5"/>
<text x="320" y="250" text-anchor="end" font-size="15" font-weight="700" fill="rgb(var(--black))">Bạn</text>
<text x="320" y="267" text-anchor="end" font-size="13" fill="rgb(var(--gray))">đọc sách suốt 60 năm</text>
</svg>
</div>

<p style="text-align: center"><em>Tính theo mỗi ngày đọc một tiếng, mỗi phút 250 từ</em></p>

So với mình thì nó quá lớn, nên mình thấy nó thông minh, biết tất cả và đáp ứng được mọi yêu cầu không lường trước. Nhưng đó chỉ là **ảo giác**.

Mà cũng không cần lớn đến vậy, máy vẫn làm người ta tưởng nó giỏi hơn thật. Năm 1966, Joseph Weizenbaum làm ra ELIZA, một chương trình chỉ có những câu viết sẵn, rồi lấy từ khóa của người dùng ghép vào. Vậy mà [có người tưởng đang nói chuyện với người thật](https://www.computerhistory.org/timeline/1966/). Bạn thử nói chuyện với bản rút gọn này, chỉ có năm quy tắc:

<div id="eliza" style="max-width: 460px; margin: 1.5em auto; border: 1px solid rgb(var(--border-color)); border-radius: 6px; padding: 1em">
<div id="eliza-log" aria-live="polite" style="height: 210px; overflow-y: auto"><p style="margin: 0 0 0.5em"><strong>ELIZA:</strong> Chào bạn. Hôm nay bạn thấy thế nào?</p></div>
<form id="eliza-form" style="display: flex; gap: 0.5em; margin-top: 0.8em"><input id="eliza-in" aria-label="Nói với ELIZA" placeholder="Tôi không hiểu code" autocomplete="off" style="flex: 1; min-width: 0; font: inherit; padding: 0.4em 0.6em; color: rgb(var(--black)); background: transparent; border: 1px solid rgb(var(--gray)); border-radius: 4px"><button style="font: inherit; padding: 0.4em 1em; color: rgb(var(--surface)); background: rgb(var(--black)); border: 0; border-radius: 4px; cursor: pointer">Gửi</button></form>
</div>
<script>
(() => {
  const log = document.getElementById('eliza-log'), box = document.getElementById('eliza-in'), next = ['Bạn kể tiếp đi.', 'Tôi hiểu rồi. Rồi sao nữa?', 'Chuyện đó làm bạn thấy thế nào?'];
  let n = 0;
  const reply = (t) => {
    const s = ' ' + t.replace(/[.!,]+/g, ' ').replace(/\s+/g, ' ').trim() + ' ';
    if (s.includes('?')) return 'Sao bạn lại hỏi vậy?';
    if (/ (mẹ|bố|cha|vợ|chồng|gia đình) /i.test(s)) return 'Kể thêm về gia đình bạn đi.';
    if ((/ AI /.test(s) || / (máy|máy tính|chatgpt|claude) /i.test(s))) return 'Máy móc làm bạn lo à?';
    const m = s.match(/ (?:tôi|tao|mình|em|anh|tớ) (.+) $/i);
    if (m) return 'Vì sao bạn ' + m[1].replace(/(^| )(tôi|tao|mình|em|anh|tớ)(?= |$)/gi, '$1bạn') + '?';
    return next[n++ % next.length];
  };
  const say = (who, t) => { const p = document.createElement('p'), b = document.createElement('strong'); p.style.margin = '0 0 0.5em'; b.textContent = who + ': '; p.append(b, t); log.append(p); log.scrollTop = log.scrollHeight; };
  document.getElementById('eliza-form').addEventListener('submit', (e) => { e.preventDefault(); const t = box.value.trim(); if (!t) return; say('Bạn', t); box.value = ''; say('ELIZA', reply(t)); });
})();
</script>

Mới năm quy tắc mà đã tưởng có ai ngồi nghe mình nói. Bây giờ phía sau là hàng nghìn tỷ token, AI như biết tất cả, ảo giác càng khó nhận ra.
