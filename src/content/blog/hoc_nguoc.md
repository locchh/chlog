---
title: "Học ngôn ngữ lập trình thời AI"
description: "Bây giờ ai cũng nhờ AI viết code được, nhưng có hiểu code hay không lại là chuyện khác. Bài này nói về cách học ngược: đọc code thật trước, rồi mới học đến fundamental."
pubDate: "2027-01-02"
author: "locchh"
tags: ["learning", "programming", "ai"]
draft: true
dense: true
lang: vi
---

Từ trước đến nay, mọi người thường học một ngôn ngữ lập trình theo thứ tự: khái niệm cơ bản, cú pháp, thư viện, rồi mới đến code của dự án thật.

Hồi chưa có AI, học như vậy là hợp lý. Muốn viết được chương trình thì phải hiểu ngôn ngữ trước, nên ai viết được code thì thường cũng hiểu code.

Bây giờ thì khác. Một người chưa biết gì về một ngôn ngữ cũng có thể nhờ AI viết ra chương trình chạy được bằng ngôn ngữ đó. Nhưng khi chương trình bị lỗi, vẫn phải có người hiểu code để sửa.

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

Dù học theo cách nào thì cũng có vài câu hỏi phải trả lời.

## Các câu hỏi chung trước khi học

Học ngôn ngữ nào cũng có chín câu hỏi giống nhau:

<div align="center">

| No | Câu hỏi | Ví dụ |
| --- | --- | --- |
| 1 | Nó sinh ra để làm gì, có hợp với thứ mình muốn làm không? | PHP để làm website, C để viết hệ điều hành |
| 2 | Có nhiều người dùng, nhiều việc làm không? | JavaScript nhiều người dùng, Python nhiều tin tuyển dụng |
| 3 | Cài đặt và chạy chương trình đầu tiên thế nào? | Python gõ `python hello.py`, Java gõ `java Hello.java` |
| 4 | Cài thư viện bằng gì, tìm thư viện ở đâu? | JavaScript dùng npm, Rust dùng Cargo |
| 5 | Một project được tổ chức ra sao, test và debug bằng gì? | Rust để code trong thư mục `src`, chạy test bằng `cargo test` |
| 6 | Type được kiểm tra trước khi chạy hay trong lúc chạy? | TypeScript kiểm tra trước, Python kiểm tra trong lúc chạy |
| 7 | Bộ nhớ tự dọn hay phải tự quản lý? | Java tự dọn, C phải tự quản lý |
| 8 | Gặp lỗi thì xử lý thế nào? | C# dùng exception, Go trả về lỗi |
| 9 | Làm nhiều việc cùng lúc bằng cách nào? | JavaScript dùng `await`, Java dùng thread |

</div>

Bốn câu cuối thuộc phần **fundamental**. Với bốn câu này, biết câu trả lời chưa đủ, còn phải hiểu vì sao ngôn ngữ được thiết kế như vậy.

## Một số loại ngôn ngữ phổ biến trong lập trình

Ngôn ngữ nào ra đời cũng vì những ngôn ngữ có trước còn thiếu một thứ gì đó.

<div align="center">

| No | Ngôn ngữ | Ai tạo ra, vì sao | Dùng để làm gì | Docs | Source code | Forum | Video giới thiệu |
|---|---|---|---|---|---|---|---|
| 1 | **[JavaScript](https://tc39.es/)** | [Brendan Eich](https://tc39.es/ecma262/#sec-intro) (Netscape), 1995. HTML chỉ hiển thị được nội dung. JavaScript giúp trang web phản ứng với người dùng, và đủ dễ để người không chuyên cũng viết được | Trang web, backend (Node.js) | [Chuẩn ECMAScript](https://tc39.es/ecma262/) | [V8](https://github.com/v8/v8) | [TC39](https://es.discourse.group/) (bàn về chuẩn) | [Xem](https://youtu.be/TdJrj8Up9Hk) |
| 2 | **SQL** | [Don Chamberlin và Raymond Boyce](https://www.ibm.com/history/relational-database) (IBM), những năm 1970. Trước đó, muốn lấy dữ liệu phải viết cả một chương trình chỉ cách tìm. Với SQL, chỉ cần nói muốn lấy gì, database tự tìm | Truy vấn cơ sở dữ liệu | [PostgreSQL Docs](https://www.postgresql.org/docs/) | [PostgreSQL](https://github.com/postgres/postgres), [SQLite](https://github.com/sqlite/sqlite) | [PostgreSQL Lists](https://lists.postgresql.org/) | – |
| 3 | **[Python](https://www.python.org/)** | [Guido van Rossum](https://docs.python.org/3/faq/general.html#why-was-python-created-in-the-first-place), 1989. Viết C thì lâu, shell script thì không gọi được hết chức năng của hệ điều hành. Python dễ viết hơn C và làm được nhiều hơn shell script | AI, dữ liệu, tự động hóa | [Python Docs](https://docs.python.org) | [CPython](https://github.com/python/cpython) | [Python Discuss](https://discuss.python.org/) | [Xem](https://youtu.be/d81BcsZmAW4) |
| 4 | **[TypeScript](https://www.typescriptlang.org/)** | [Anders Hejlsberg và đồng nghiệp](https://learn.microsoft.com/en-us/archive/blogs/somasegar/typescript-javascript-development-at-application-scale) (Microsoft), 2012. JavaScript vốn để viết script nhỏ, code lớn lên thì rất khó sửa. TypeScript thêm type để bắt lỗi sớm, mà vẫn dùng được mọi thứ của JavaScript | Ứng dụng web lớn, JavaScript có type | [TypeScript Docs](https://www.typescriptlang.org/docs/) | [TypeScript](https://github.com/microsoft/TypeScript) | [Cộng đồng TypeScript](https://www.typescriptlang.org/community/) | – |
| 5 | **[Java](https://www.java.com/)** | [James Gosling và đồng nghiệp](https://computerhistory.org/profile/james-gosling/) (Sun), 1991. C++ phải biên dịch lại cho từng loại máy. Java chạy trên virtual machine, nên viết một lần là chạy được trên nhiều loại máy | Phần mềm doanh nghiệp, Android | [Dev.java](https://dev.java/) | [OpenJDK](https://github.com/openjdk/jdk) | [Stack Overflow](https://stackoverflow.com/questions/tagged/java) | [Xem](https://youtu.be/8kEfqi5okKQ) |
| 6 | **[C#](https://dotnet.microsoft.com/en-us/languages/csharp)** | [Anders Hejlsberg và đồng nghiệp](https://learn.microsoft.com/en-us/archive/msdn-magazine/2000/september/sharp-new-language-csharp-offers-the-power-of-c-and-simplicity-of-visual-basic) (Microsoft), 2000. C++ mạnh nhưng khó viết, Visual Basic dễ viết nhưng làm được ít hơn. C# muốn vừa mạnh như C++, vừa dễ như Visual Basic | Ứng dụng Windows, web, game (Unity) | [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/) | [Roslyn](https://github.com/dotnet/roslyn) | [Cộng đồng .NET](https://dotnet.microsoft.com/en-us/platform/community) | [Java vs .NET](https://youtu.be/2PUPH0wigsU) |
| 7 | **[C++](https://isocpp.org/)** | [Bjarne Stroustrup](https://www.stroustrup.com/bs_faq.html#invention) (Bell Labs), 1979. Simula có class nên dễ tổ chức code, C thì chạy nhanh. C++ đưa class vào C để có cả hai | Game, trình duyệt, phần mềm cần tốc độ | [ISO C++](https://isocpp.org/) | [LLVM/Clang](https://github.com/llvm/llvm-project), [GCC](https://github.com/gcc-mirror/gcc) | [ISO C++](https://isocpp.org/std/forums) | [Xem](https://youtu.be/i76xPeDr8QA) |
| 8 | **[C](https://www.open-std.org/jtc1/sc22/wg14/)** | [Dennis Ritchie](https://csapp.cs.cmu.edu/2e/docs/chistory.html) (Bell Labs), khoảng 1972. Viết hệ điều hành bằng assembly thì quá cực, ngôn ngữ B lại chậm và không có type. C thêm type vào B, đủ nhanh để viết Unix | Hệ điều hành, thiết bị nhúng | [ISO C (WG14)](https://www.open-std.org/jtc1/sc22/wg14/) | [GCC](https://github.com/gcc-mirror/gcc), [LLVM/Clang](https://github.com/llvm/llvm-project) | [Stack Overflow](https://stackoverflow.com/questions/tagged/c) | – |
| 9 | **[Rust](https://rust-lang.org/)** | [Graydon Hoare](https://prev.rust-lang.org/en-US/faq.html), 2006. C và C++ chạy nhanh nhưng dễ mắc lỗi bộ nhớ. Rust cũng nhanh như vậy, nhưng bắt các lỗi đó ngay lúc biên dịch | Phần mềm hệ thống, CLI | [The Rust Book](https://doc.rust-lang.org/book/) | [rust](https://github.com/rust-lang/rust) | [Rust Users](https://users.rust-lang.org) | [Xem](https://youtu.be/LAy7EfGF_1w) |
| 10 | **[PHP](https://www.php.net/)** | [Rasmus Lerdorf](https://www.pcworld.com/article/460012/php_creator_extolls_languages_modest_start.html), 1994. Viết web bằng C hay Perl thì phải viết rất nhiều code chỉ để in ra HTML. PHP cho viết thẳng HTML, chỗ nào cần xử lý thì chèn code vào | Website, WordPress | [PHP Docs](https://www.php.net/docs) | [php-src](https://github.com/php/php-src) | [Cộng đồng PHP](https://www.php.net/support.php) | [Xem](https://youtu.be/ozTMD4KxqPY) |
| 11 | **[Go](https://go.dev/)** | [Robert Griesemer, Rob Pike và Ken Thompson](https://go.dev/doc/faq#history) (Google), 2007. Lúc đó phải chọn một trong ba: biên dịch nhanh, chạy nhanh hoặc dễ viết. Go muốn có cả ba | Cloud, backend (Docker, Kubernetes) | [Go Docs](https://go.dev/doc/) | [go](https://github.com/golang/go) | [Go Forum](https://forum.golangbridge.org/) | [Xem](https://youtu.be/iN69QnqCp4M) |
| 12 | **[Pascal](https://www.freepascal.org/)** | [Niklaus Wirth](https://cacm.acm.org/magazines/2021/3/250705-50-years-of-pascal/fulltext) (ETH Zurich), 1970. Fortran và Algol chủ yếu để tính toán khoa học, Algol còn nhiều phần rắc rối. Pascal bỏ bớt phần rắc rối, nên dễ dạy và viết được nhiều loại chương trình | Dạy lập trình, ứng dụng desktop | [Free Pascal](https://www.freepascal.org/docs.html) | [Free Pascal](https://gitlab.com/freepascal.org/fpc/source) | [Lazarus](https://forum.lazarus.freepascal.org/) | [Xem](https://youtu.be/UI0PX0-M6wg) |

</div>

JavaScript có nhiều người dùng nhất, còn tin tuyển dụng nhắc đến Python nhiều nhất.

<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 1.5rem">

<svg viewBox="0 0 360 320" width="400" style="overflow: visible; max-width: 100%; height: auto; font-family: inherit" role="img" aria-label="Developer đã dùng: JavaScript 62,0%, SQL 58,4%, Python 58,0%, TypeScript 43,8%, Java 27,6%, C# 27,1%, C++ 24,3%, C 21,8%, Rust 18,0%, PHP 17,7%, Go 16,5%, Pascal 1,9%">
<text x="180" y="22" text-anchor="middle" font-size="17" font-weight="700" fill="rgb(var(--black))">Developer đã dùng</text>
<path d="M180 170L107.5 113.4A92 92 0 0 1 191.5 78.7Z" fill="rgb(var(--black))" fill-opacity="0.95" stroke="rgb(var(--surface))" stroke-width="2"><title>JavaScript 62,0%</title></path>
<text x="154.8" y="113.3" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">1</text>
<text text-anchor="end" font-size="14" fill="rgb(var(--black))"><tspan x="141.1" y="66.3">JavaScript</tspan><tspan x="141.1" y="81.3" fill="rgb(var(--gray))">62,0%</tspan></text>
<path d="M180 170L191.5 78.7A92 92 0 0 1 261.9 128.1Z" fill="rgb(var(--black))" fill-opacity="0.86" stroke="rgb(var(--surface))" stroke-width="2"><title>SQL 58,4%</title></path>
<text x="218.1" y="120.3" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">2</text>
<text text-anchor="start" font-size="14" fill="rgb(var(--black))"><tspan x="238.6" y="78.0">SQL</tspan><tspan x="238.6" y="93.0" fill="rgb(var(--gray))">58,4%</tspan></text>
<path d="M180 170L261.9 128.1A92 92 0 0 1 261.0 213.6Z" fill="rgb(var(--black))" fill-opacity="0.78" stroke="rgb(var(--surface))" stroke-width="2"><title>Python 58,0%</title></path>
<text x="246.2" y="175.2" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">3</text>
<text text-anchor="start" font-size="14" fill="rgb(var(--black))"><tspan x="282.0" y="169.2">Python</tspan><tspan x="282.0" y="184.2" fill="rgb(var(--gray))">58,0%</tspan></text>
<path d="M180 170L261.0 213.6A92 92 0 0 1 211.3 256.5Z" fill="rgb(var(--black))" fill-opacity="0.7" stroke="rgb(var(--surface))" stroke-width="2"><title>TypeScript 43,8%</title></path>
<text x="223.3" y="224.7" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">4</text>
<text text-anchor="start" font-size="14" fill="rgb(var(--black))"><tspan x="246.6" y="251.3">TypeScript</tspan><tspan x="246.6" y="266.3" fill="rgb(var(--gray))">43,8%</tspan></text>
<path d="M180 170L211.3 256.5A92 92 0 0 1 169.6 261.4Z" fill="rgb(var(--black))" fill-opacity="0.62" stroke="rgb(var(--surface))" stroke-width="2"><title>Java 27,6%</title></path>
<text x="187.7" y="240.3" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">5</text>
<text x="191.9" y="284.2" text-anchor="middle" font-size="14" fill="rgb(var(--black))">Java <tspan fill="rgb(var(--gray))">27,6%</tspan></text>
<path d="M180 170L169.6 261.4A92 92 0 0 1 130.8 247.7Z" fill="rgb(var(--black))" fill-opacity="0.56" stroke="rgb(var(--surface))" stroke-width="2"><title>C# 27,1%</title></path>
<text x="158.0" y="237.0" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">6</text>
<text x="146.1" y="278.7" text-anchor="end" font-size="14" fill="rgb(var(--black))">C# <tspan fill="rgb(var(--gray))">27,1%</tspan></text>
<path d="M180 170L130.8 247.7A92 92 0 0 1 104.1 222.1Z" fill="rgb(var(--black))" fill-opacity="0.42" stroke="rgb(var(--surface))" stroke-width="2"><title>C++ 24,3%</title></path>
<text x="134.0" y="222.2" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--black))">7</text>
<text x="109.2" y="254.2" text-anchor="end" font-size="14" fill="rgb(var(--black))">C++ <tspan fill="rgb(var(--gray))">24,3%</tspan></text>
<path d="M180 170L104.1 222.1A92 92 0 0 1 90.6 191.7Z" fill="rgb(var(--black))" fill-opacity="0.36" stroke="rgb(var(--surface))" stroke-width="2"><title>C 21,8%</title></path>
<text x="119.5" y="201.5" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--black))">8</text>
<text x="86.9" y="219.8" text-anchor="end" font-size="14" fill="rgb(var(--black))">C <tspan fill="rgb(var(--gray))">21,8%</tspan></text>
<path d="M180 170L90.6 191.7A92 92 0 0 1 88.2 164.3Z" fill="rgb(var(--black))" fill-opacity="0.3" stroke="rgb(var(--surface))" stroke-width="2"><title>Rust 18,0%</title></path>
<text x="114.0" y="180.3" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--black))">9</text>
<text x="78.4" y="184.7" text-anchor="end" font-size="14" fill="rgb(var(--black))">Rust <tspan fill="rgb(var(--gray))">18,0%</tspan></text>
<path d="M180 170L88.2 164.3A92 92 0 0 1 93.8 137.9Z" fill="rgb(var(--black))" fill-opacity="0.24" stroke="rgb(var(--surface))" stroke-width="2"><title>PHP 17,7%</title></path>
<text x="115.2" y="160.7" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--black))">10</text>
<text x="80.2" y="152.2" text-anchor="end" font-size="14" fill="rgb(var(--black))">PHP <tspan fill="rgb(var(--gray))">17,7%</tspan></text>
<path d="M180 170L93.8 137.9A92 92 0 0 1 105.7 115.7Z" fill="rgb(var(--black))" fill-opacity="0.18" stroke="rgb(var(--surface))" stroke-width="2"><title>Go 16,5%</title></path>
<text x="121.7" y="143.1" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--black))">11</text>
<text x="90.2" y="122.8" text-anchor="end" font-size="14" fill="rgb(var(--black))">Go <tspan fill="rgb(var(--gray))">16,5%</tspan></text>
<path d="M180 170L105.7 115.7A92 92 0 0 1 107.5 113.4Z" fill="rgb(var(--black))" fill-opacity="0.12" stroke="rgb(var(--surface))" stroke-width="2"><title>Pascal 1,9%</title></path>
<path d="M105.0 113.3L89.6 93.5" stroke="rgb(var(--gray))" stroke-width="1" fill="none"/>
<text x="86.6" y="94.7" text-anchor="end" font-size="14" fill="rgb(var(--black))">12 Pascal <tspan fill="rgb(var(--gray))">1,9%</tspan></text>
</svg>

<svg viewBox="0 0 360 320" width="400" style="max-width: 100%; height: auto; font-family: inherit" role="img" aria-label="Tin tuyển dụng: JavaScript 3,1%, SQL 7,7%, Python 10,7%, TypeScript 2,6%, Java 4,4%, C# 1,5%, C++ 2,7%, Rust 0,7%">
<text x="180" y="22" text-anchor="middle" font-size="17" font-weight="700" fill="rgb(var(--black))">Tin tuyển dụng</text>
<path d="M180 170L100.3 124.0A92 92 0 0 1 138.8 87.7Z" fill="rgb(var(--black))" fill-opacity="0.95" stroke="rgb(var(--surface))" stroke-width="2"><title>JavaScript 3,1%</title></path>
<text x="134.6" y="126.3" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">1</text>
<text text-anchor="end" font-size="14" fill="rgb(var(--black))"><tspan x="110.1" y="87.9">JavaScript</tspan><tspan x="110.1" y="102.9" fill="rgb(var(--gray))">3,1%</tspan></text>
<path d="M180 170L138.8 87.7A92 92 0 0 1 256.6 119.1Z" fill="rgb(var(--black))" fill-opacity="0.86" stroke="rgb(var(--surface))" stroke-width="2"><title>SQL 7,7%</title></path>
<text x="197.0" y="110.5" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">2</text>
<text text-anchor="start" font-size="14" fill="rgb(var(--black))"><tspan x="206.2" y="61.7">SQL</tspan><tspan x="206.2" y="76.7" fill="rgb(var(--gray))">7,7%</tspan></text>
<path d="M180 170L256.6 119.1A92 92 0 0 1 193.2 261.0Z" fill="rgb(var(--black))" fill-opacity="0.78" stroke="rgb(var(--surface))" stroke-width="2"><title>Python 10,7%</title></path>
<text x="240.5" y="201.5" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">3</text>
<text text-anchor="start" font-size="14" fill="rgb(var(--black))"><tspan x="273.1" y="212.9">Python</tspan><tspan x="273.1" y="227.9" fill="rgb(var(--gray))">10,7%</tspan></text>
<path d="M180 170L193.2 261.0A92 92 0 0 1 148.9 256.6Z" fill="rgb(var(--black))" fill-opacity="0.7" stroke="rgb(var(--surface))" stroke-width="2"><title>TypeScript 2,6%</title></path>
<text x="173.4" y="240.4" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">4</text>
<text x="169.8" y="284.4" text-anchor="middle" font-size="14" fill="rgb(var(--black))">TypeScript <tspan fill="rgb(var(--gray))">2,6%</tspan></text>
<path d="M180 170L148.9 256.6A92 92 0 0 1 95.2 205.7Z" fill="rgb(var(--black))" fill-opacity="0.62" stroke="rgb(var(--surface))" stroke-width="2"><title>Java 4,4%</title></path>
<text x="134.4" y="222.6" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">5</text>
<text text-anchor="end" font-size="14" fill="rgb(var(--black))"><tspan x="109.8" y="247.8">Java</tspan><tspan x="109.8" y="262.8" fill="rgb(var(--gray))">4,4%</tspan></text>
<path d="M180 170L95.2 205.7A92 92 0 0 1 88.6 180.6Z" fill="rgb(var(--black))" fill-opacity="0.56" stroke="rgb(var(--surface))" stroke-width="2"><title>C# 1,5%</title></path>
<text x="115.9" y="191.3" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--surface))">6</text>
<text x="81.4" y="203.0" text-anchor="end" font-size="14" fill="rgb(var(--black))">C# <tspan fill="rgb(var(--gray))">1,5%</tspan></text>
<path d="M180 170L88.6 180.6A92 92 0 0 1 95.0 134.9Z" fill="rgb(var(--black))" fill-opacity="0.42" stroke="rgb(var(--surface))" stroke-width="2"><title>C++ 2,7%</title></path>
<text x="114.4" y="165.4" text-anchor="middle" font-size="13" font-weight="700" fill="rgb(var(--black))">7</text>
<text x="79.0" y="159.9" text-anchor="end" font-size="14" fill="rgb(var(--black))">C++ <tspan fill="rgb(var(--gray))">2,7%</tspan></text>
<path d="M180 170L95.0 134.9A92 92 0 0 1 100.3 124.0Z" fill="rgb(var(--black))" fill-opacity="0.3" stroke="rgb(var(--surface))" stroke-width="2"><title>Rust 0,7%</title></path>
<text x="88.5" y="126.4" text-anchor="end" font-size="14" fill="rgb(var(--black))">9 Rust <tspan fill="rgb(var(--gray))">0,7%</tspan></text>
</svg>

</div>

<p style="text-align: center"><em>Nguồn: <a href="https://survey.stackoverflow.co/2026/technology/data">Stack Overflow 2026</a> (Pascal tính theo Delphi), <a href="https://www.seekerscore.com/blog/most-requested-programming-languages-2026">SeekerScore 7/2026</a> (mọi ngành nghề, chưa có số của C, PHP, Go và Pascal)</em></p>

Chọn được ngôn ngữ rồi thì chạy thử một chương trình nhỏ, sau đó làm quen với công cụ của nó.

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

Chạy được rồi thì còn bốn câu cuối, thuộc phần fundamental. Phần này phải gặp trong code thật rồi mới dễ hiểu.

## Công thức học ngược

<p style="text-align: center"><strong>Code thật → Pattern → Tự làm → Vì sao</strong></p>

Công thức này dành cho người đã biết ít nhất một ngôn ngữ, vì [phần chung](#cái-chung-và-cái-riêng-của-các-ngôn-ngữ) của các ngôn ngữ thì đã biết rồi. Học ngôn ngữ nào cũng làm như nhau, ví dụ:

<div align="center">

| Ngôn ngữ | Code thật | Pattern | Tự làm | Vì sao |
| --- | --- | --- | --- | --- |
| **JavaScript** | [Uptime Kuma](https://github.com/louislam/uptime-kuma), để theo dõi website | Kiểm tra đăng nhập, làm việc, trả kết quả, có lỗi thì `catch` (64 chỗ) | Viết hàm tải dữ liệu từ một API, tải được hay không cũng trả kết quả | Vì sao phải có `catch`? |
| **Python** | [Django](https://github.com/django/django), để làm web | Kế thừa một class, viết lại một hàm, trong đó gọi `super()` (hơn 1.100 hàm) | Viết một `list` riêng, mỗi lần thêm phần tử thì in ra | Vì sao phải gọi `super()`? |
| **Rust** | [ripgrep](https://github.com/BurntSushi/ripgrep), để tìm chữ trong file | Builder: tạo ra, chỉnh từng lựa chọn, rồi `build()` (15 builder) | Viết builder tạo một lời chào, chỉnh được tên và ngôn ngữ | Vì sao phải dùng builder? |
| **Go** | [GitHub CLI](https://github.com/cli/cli), để dùng GitHub bằng lệnh | Mỗi lệnh chia ba phần: struct giữ lựa chọn, hàm đọc flag, hàm chạy (hơn 150 lệnh) | Viết một lệnh in lời chào, tách đủ ba phần | Vì sao phải tách hàm chạy riêng? |

</div>

### Chọn code thật để đọc

**Code thật** là code của những sản phẩm đang có người dùng. Đọc code thật mới biết khi đi làm người ta dùng ngôn ngữ đó như thế nào. Trên GitHub có rất nhiều dự án open source, mỗi dự án là một **repo**. Bạn nên chọn vài repo giống với thứ mình muốn làm: muốn làm web thì đọc repo về web, muốn làm game thì đọc repo về game.

Repo lớn thì không ai đọc hết được. Django và GitHub CLI mỗi repo đều có hơn 110.000 dòng code. Nhưng cũng không cần đọc hết, chỉ cần tìm những cách viết lặp lại nhiều.

### Tìm pattern

Cách viết lặp lại như vậy gọi là **pattern**. `await` hay `if` chưa phải là pattern, đó mới là cú pháp. Pattern là cách ghép chúng lại với nhau để làm một loại việc. Ví dụ, đây là một đoạn trong Uptime Kuma, đã viết gọn lại:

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

Uptime Kuma có 64 chỗ viết theo khung này. Mỗi chỗ làm một việc khác nhau, nhưng chỗ nào cũng kiểm tra đăng nhập, làm việc, rồi trả kết quả, có lỗi thì báo lỗi. Hiểu một chỗ là đọc được những chỗ còn lại.

Pattern nào gặp nhiều thì học trước, pattern nào hiếm thì khi gặp mới tra. [Bài của MDN về cách học](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Soft_skills/Research_and_learning) cũng nói học web chủ yếu là học giải quyết vấn đề và học pattern, không phải học thật nhiều cú pháp. Nhưng bài đó không nói nên học pattern nào trước.

Muốn biết thì phải đếm. Nếu hỏi chung chung, có khi AI chỉ đoán. Vì vậy nên bảo nó tìm trong code thật:

> Tìm trong repo này những đoạn code viết theo cùng một khung, lặp lại ở nhiều file. Với mỗi khung, cho tôi ba ví dụ kèm tên file, rồi viết script đếm xem có bao nhiêu chỗ như vậy. Bỏ qua file test và generated code.

Có kết quả rồi thì mở vài file ra xem các đoạn đó có giống nhau thật không, và script có đếm sót chỗ nào không.

### Tự viết lại

Trước tiên, đọc kỹ một đoạn code có pattern đó, chỗ nào không hiểu thì hỏi AI hoặc tra docs. Hiểu từng dòng rồi thì **tự làm**: viết một chương trình nhỏ có dùng pattern đó, không nhìn code mẫu, cũng không nhờ AI viết.

Viết xong mới đưa cho AI review. [Một nghiên cứu](https://arxiv.org/abs/2601.20245v3) cho 52 developer học một thư viện mới. Khi làm bài kiểm tra, nhóm dùng AI có điểm thấp hơn nhóm tự làm, chênh nhau nhiều nhất ở phần debug. Cách "viết trước, sửa sau" tôi có nói kỹ hơn trong bài [How to learn?](/chlog/blog/how_to_learn/).

### Hỏi vì sao

Viết được rồi thì hỏi tiếp: **vì sao** lại viết như vậy? Không trả lời được thì mới chỉ là bắt chước. Những câu hỏi như vậy thì nên tra docs:

- **JavaScript:** Chương trình JavaScript [chỉ làm một việc tại một thời điểm](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Introducing), nên việc lâu được chạy riêng, còn `await` chờ kết quả. Việc đó hỏng thì `await` [ném lỗi ra](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await). Không có `catch` thì người dùng không biết là hỏng, mà mặc định [Node.js còn dừng cả chương trình](https://nodejs.org/api/cli.html#--unhandled-rejectionsmode).
- **Python:** Khi class con viết lại một hàm, Python chỉ chạy hàm mới, không chạy hàm của class cha nữa. Muốn [làm thêm chứ không thay hẳn](https://docs.python.org/3/tutorial/classes.html#inheritance) thì phải tự gọi hàm cũ bằng `super()`.
- **Rust:** Tham số của hàm trong Rust [không có giá trị mặc định](https://rust-unofficial.github.io/patterns/patterns/creational/builder.html). Hàm có mười lựa chọn thì lần nào gọi cũng phải truyền đủ mười. Builder đặt sẵn giá trị cho từng lựa chọn, cần đổi cái nào thì chỉnh cái đó.
- **Go:** Trong Go, [hàm cũng là một giá trị](https://go.dev/tour/moretypes/24), nên cất được vào struct. Hàm chạy lấy mọi thứ từ struct đó, kể cả hàm tạo kết nối đến GitHub. Lúc test chỉ cần [đưa vào một kết nối giả](https://github.com/cli/cli/blob/trunk/docs/testing.md), không phải gọi GitHub thật.

Trả lời được câu hỏi này là bạn đã nắm được một phần fundamental của ngôn ngữ đó.

Cách cũ dạy phần này trước, khi người học chưa gặp vấn đề. Học ngược thì gặp vấn đề rồi mới học. Xong pattern này thì chuyển sang pattern tiếp theo và làm lại như vậy.

## Các concern thực tế khi học ngôn ngữ

Dưới đây là một số câu hỏi thực tế hay gặp khi học một ngôn ngữ mới.

**Nên bắt đầu từ đâu?** Mở một repo lớn ra là thấy hàng trăm file, không biết nên đọc file nào. Đừng đọc lần lượt từng file. Cứ tìm pattern trước, rồi chỉ đọc những đoạn có pattern đó. Còn nếu bạn chưa từng viết code, hãy học một khóa nhập môn trước, ví dụ [CS50](https://cs50.harvard.edu/x/) của Harvard.

**Thư viện quá nhiều, nên học cái nào?** Không ai đọc hết docs của mọi thư viện được, nên phải chọn. Mỗi repo có một file ghi những thư viện nó dùng, ví dụ `package.json` của JavaScript hay `Cargo.toml` của Rust. Thư viện nào được nhiều repo dùng nhất thì học trước. Muốn biết cách dùng, tìm chỗ repo gọi nó rồi học như một pattern.

**Học cú pháp xong lại quên thì sao?** Cú pháp vẫn phải hiểu thì mới đọc được code, nhưng không cần học thuộc. Cú pháp nào hay gặp thì viết vài lần sẽ nhớ, cú pháp nào hiếm thì tra.

**AI trả lời sai mà mình không biết thì sao?** Người mới học rất khó nhận ra, vì câu nào nghe cũng hợp lý. Vì vậy phải so lại với docs, như ở bước cuối. Riêng thư viện thì phải kiểm tra trước khi cài. [Một nghiên cứu năm 2024](https://arxiv.org/abs/2406.10279) thử 16 model, model nào cũng có lúc bịa ra thư viện không có thật. Kẻ xấu có thể đăng ký đúng tên đó rồi đưa mã độc vào.

**Dùng AI nhiều có mất kỹ năng không?** Nhiều developer cũng sợ điều này. Theo [khảo sát Stack Overflow 2026](https://survey.stackoverflow.co/2026/ai), lý do phổ biến nhất khiến họ tránh dùng AI là sợ mất kỹ năng, hoặc sợ đang dạy AI để nó thay thế mình. Nếu cái gì cũng để AI viết thì chuyện này dễ xảy ra thật. Vì vậy công thức có bước tự làm.

**Đi làm rồi, không có thời gian học thì sao?** [Một developer mới đi làm](https://news.ycombinator.com/item?id=50210502) kể rằng deadline gấp quá nên phải dùng AI, cuối cùng không tích lũy được kinh nghiệm gì. Nếu bạn cũng vậy, hãy học ngay trong lúc làm, mỗi task một pattern: chọn một đoạn code hay gặp mà bạn chưa hiểu, tự viết lại, rồi hỏi vì sao.

Tóm lại, dùng AI nhiều hay ít không quan trọng bằng việc bạn có hiểu hay không.

<div align="center">

| | Dùng AI ít | Dùng AI nhiều |
| --- | --- | --- |
| **Hiểu ít** | Người mới | Phụ thuộc AI |
| **Hiểu nhiều** | Cách học cũ | **Học ngược** |

</div>

<p style="text-align: center"><em>Phỏng theo bảng bốn ô trong bài nói của Tao</em></p>

Mới học thì ai cũng hiểu ít, chuyện đó bình thường. Nguy hiểm là khi hiểu ít mà lại dùng AI nhiều: code ra rất nhanh, nhưng sai ở đâu thì không biết. Học ngược là để sớm làm được việc: lúc học thì tự làm, lúc đi làm dùng AI nhiều mà vẫn hiểu.

Tôi chưa thấy nghiên cứu nào kiểm chứng cả bốn bước này, nên chưa thể nói chắc cách này tốt hơn. Nhưng thử thì rất dễ. Tuần này, bạn chọn một ngôn ngữ, học một pattern, rồi thử trả lời câu hỏi "vì sao".

Phần appendix có [một ví dụ với Blood](#học-ngược-với-blood), ngôn ngữ mới ra cuối năm 2026, và nói thêm về [cái chung và cái riêng của các ngôn ngữ](#cái-chung-và-cái-riêng-của-các-ngôn-ngữ).

## Appendix

### Học ngược với Blood

[Blood](https://github.com/anomalyco/blood) là ngôn ngữ do nhóm làm OpenCode tạo ra. Nó còn mới nên AI rất dễ đoán mò. Muốn học thì phải đọc code thật và docs.

Bản compiler đầu tiên của Blood viết bằng Rust. AI agent viết code rất nhanh, nhưng sửa xong lại phải chờ biên dịch và test, càng về sau càng lâu. [Kit Langton](https://www.theneuron.ai/explainer-articles/opencodes-creators-just-launched-blood-a-programming-language-built-for-the-ai-era/), người tạo ra Blood, phải viết lại compiler bằng chính Blood. Với Blood, sửa chỗ nào thì chỉ kiểm tra lại phần liên quan đến chỗ đó. Mục tiêu là [sửa code xong, vài giây sau biết ngay đúng hay sai](https://github.com/anomalyco/blood/blob/HEAD/AGENTS.md).

**Code thật.** [bgrep](https://github.com/anomalyco/blood/tree/HEAD/apps/bgrep) là công cụ tìm chữ trong file, giống ripgrep, do chính nhóm Blood viết, dài hơn 26.000 dòng.

**Pattern.** Hàm nào cần đến thứ bên ngoài, như file hay hệ điều hành, thì ghi ra bằng `needs`. Test dùng `provide` để đưa thứ đó vào, thật hay giả đều được. Trong bgrep có hơn 230 hàm và hơn 240 test viết như vậy. Ví dụ trong README:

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

Hàm `page_size` phải đọc file nên ghi `needs { std.sys.Fs }`. Lúc test, `provide` đưa cho nó `MemFs`, tức là file giả nằm trong bộ nhớ. Còn `??` là giá trị dùng thay khi có lỗi.

**Tự làm.** Viết hàm đọc tên từ một file rồi trả về lời chào, không có file thì trả về "Chào bạn". Sau đó test hàm này mà không dùng file thật.

**Vì sao phải ghi `needs`?** Để lúc test [thay được file thật bằng file giả](https://github.com/anomalyco/blood#readme). Test như vậy không phụ thuộc vào máy, lần nào chạy cũng ra cùng một kết quả. AI agent sửa code liên tục, nên test phải nhanh và tin được.

Blood cũng có chỗ chưa bằng Rust. Trong [benchmark của chính nhóm](https://github.com/anomalyco/blood-benchmarks/blob/HEAD/benches/compile-scale/BUILD.md) với project khoảng một triệu dòng, sửa một dòng rồi kiểm tra lỗi thì Blood mất 0,08 giây, Rust mất 0,54 giây. Nhưng cũng sửa một dòng mà biên dịch lại để chạy thì Blood mất 9,48 giây, Rust chỉ mất 0,74 giây.

Blood còn là pre-alpha, học để biết thì được, chưa nên dùng cho sản phẩm thật.

### Cái chung và cái riêng của các ngôn ngữ

Docs của Rust có hẳn một chương về [những khái niệm gần như ngôn ngữ nào cũng có](https://doc.rust-lang.org/book/ch03-00-common-programming-concepts.html): biến, kiểu dữ liệu, hàm, điều kiện và loop. Đó là **cái chung**. Còn **cái riêng** là mỗi ngôn ngữ làm những thứ đó theo cách của nó. Ví dụ với Python, TypeScript, Rust và Go:

**Biến** là tên đặt cho một giá trị để dùng lại.

<div align="center">

| Ngôn ngữ | Cách viết | Cái riêng |
| --- | --- | --- |
| **Python** | <span style="white-space: nowrap">`x = 1`</span> | [Không cần khai báo](https://docs.python.org/3/faq/design.html#why-must-self-be-used-explicitly-in-method-definitions-and-calls), gán giá trị là có biến |
| **TypeScript** | <span style="white-space: nowrap">`let x = 1;`</span> | Dùng [`const`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const) thì không gán lại được |
| **Rust** | <span style="white-space: nowrap">`let x = 1;`</span> | [Mặc định không đổi được](https://doc.rust-lang.org/book/ch03-01-variables-and-mutability.html), muốn đổi phải thêm `mut` |
| **Go** | <span style="white-space: nowrap">`x := 1`</span> | Khai báo trong hàm mà không dùng thì [không biên dịch được](https://go.dev/doc/faq#unused_variables_and_imports) |

</div>

**Kiểu dữ liệu** cơ bản thì ở đâu cũng có số, chuỗi và boolean (đúng hoặc sai).

<div align="center">

| Ngôn ngữ | Cách viết | Cái riêng |
| --- | --- | --- |
| **Python** | `age = 20` | Số nguyên [lớn bao nhiêu cũng được](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex). Một biến đang là số, gán sang chuỗi cũng được |
| **TypeScript** | `let age: number = 20;` | [Số nguyên và số thực đều là `number`](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#the-primitives-string-number-and-boolean) |
| **Rust** | `let age: i32 = 20;` | Số nguyên [có nhiều cỡ](https://doc.rust-lang.org/book/ch03-02-data-types.html), ví dụ `u8` chỉ chứa được từ 0 đến 255 |
| **Go** | `var age int = 20` | Cũng có nhiều cỡ. Không gán giá trị thì tự có [zero value](https://go.dev/tour/basics/12): số là 0, chuỗi là chuỗi rỗng |

</div>

**Điều kiện** gồm `if`, `else`, và một cách để chọn một trong nhiều trường hợp.

<div align="center">

| Ngôn ngữ | Cách viết | Cái riêng |
| --- | --- | --- |
| **Python** | <span style="white-space: nowrap">`if x > 0:`</span> | Số 0, chuỗi rỗng và list rỗng [đều tính là sai](https://docs.python.org/3/library/stdtypes.html#truth-value-testing) |
| **TypeScript** | <span style="white-space: nowrap">`if (x > 0) { }`</span> | Số 0 và chuỗi rỗng tính là sai, nhưng [mảng rỗng lại tính là đúng](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling#falsy_values) |
| **Rust** | <span style="white-space: nowrap">`if x > 0 { }`</span> | Điều kiện [phải là `bool`](https://doc.rust-lang.org/book/ch03-05-control-flow.html). Dùng `match` thì [phải xét đủ mọi trường hợp](https://doc.rust-lang.org/book/ch06-02-match.html#matches-are-exhaustive) |
| **Go** | <span style="white-space: nowrap">`if x > 0 { }`</span> | Điều kiện [phải là boolean](https://go.dev/ref/spec#If_statements). `switch` [chỉ chạy đúng một case](https://go.dev/tour/flowcontrol/9), không cần `break` |

</div>

**Loop** dùng để đi qua từng phần tử, hoặc lặp cho đến khi điều kiện không còn đúng.

<div align="center">

| Ngôn ngữ | Cách viết | Cái riêng |
| --- | --- | --- |
| **Python** | `for x in items:` | `for` [chỉ đi qua từng phần tử](https://docs.python.org/3/tutorial/controlflow.html#for-statements), muốn đếm số thì dùng `range(3)` |
| **TypeScript** | `for (const x of items) { }` | `for...of` lấy giá trị, còn [`for...in` lấy tên key](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration#for...of_statement), rất dễ nhầm |
| **Rust** | `for x in items { }` | Có thêm [`loop`](https://doc.rust-lang.org/book/ch03-05-control-flow.html#returning-values-from-loops), lặp mãi đến khi `break`, và trả về được giá trị |
| **Go** | `for _, x := range items { }` | [Chỉ có `for`](https://go.dev/tour/flowcontrol/1), không có `while` |

</div>

**Hàm** nhận tham số và trả về kết quả.

<div align="center">

| Ngôn ngữ | Cách viết | Cái riêng |
| --- | --- | --- |
| **Python** | `def add(a, b):` | Ghi type cũng được, nhưng [lúc chạy không kiểm tra](https://docs.python.org/3/library/typing.html) |
| **TypeScript** | `function add(a: number, b: number) { }` | Thêm `?` vào tham số thì [có thể bỏ trống](https://www.typescriptlang.org/docs/handbook/2/functions.html#optional-parameters) |
| **Rust** | `fn add(a: i32, b: i32) -> i32 { }` | [Bắt buộc ghi type](https://doc.rust-lang.org/book/ch03-03-how-functions-work.html#parameters) cho mọi tham số |
| **Go** | `func add(a int, b int) int { }` | [Trả về nhiều kết quả](https://go.dev/tour/basics/6) cùng lúc được |

</div>

Bốn câu hỏi fundamental ở đầu bài cũng là cái chung. Kiểu dữ liệu đã có ở trên, còn lại là ba câu sau.

**Xử lý lỗi** là báo cho chỗ gọi hàm biết có chuyện không ổn.

<div align="center">

| Ngôn ngữ | Cách viết | Cái riêng |
| --- | --- | --- |
| **Python** | `try: … except ValueError: …` | [Exception](https://docs.python.org/3/tutorial/errors.html#handling-exceptions), bắt theo từng loại lỗi |
| **TypeScript** | `try { } catch (e) { }` | Cũng là exception, nhưng [gần như thứ gì cũng `throw` được](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling#exception_types), kể cả một con số |
| **Rust** | `match f() { Ok(v) => …, Err(e) => … }` | [Không có exception](https://doc.rust-lang.org/book/ch09-00-error-handling.html), hàm trả về `Result` |
| **Go** | `if err != nil { }` | [Không có exception](https://go.dev/doc/faq#exceptions), lỗi là một trong các kết quả trả về |

</div>

**Bộ nhớ** dùng xong thì phải trả lại.

<div align="center">

| Ngôn ngữ | Cái riêng |
| --- | --- |
| **Python** | Tự dọn. CPython [đếm số chỗ còn dùng](https://docs.python.org/3/faq/design.html#how-does-python-manage-memory), không còn chỗ nào thì dọn |
| **TypeScript** | Tự dọn bằng [garbage collector](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management) |
| **Rust** | Không có garbage collector. Biến giữ giá trị [hết scope thì dọn](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html) |
| **Go** | Tự dọn bằng [garbage collector](https://go.dev/doc/faq#garbage_collection) |

</div>

**Làm nhiều việc cùng lúc** để không phải đứng chờ một việc lâu.

<div align="center">

| Ngôn ngữ | Cách viết | Cái riêng |
| --- | --- | --- |
| **Python** | <span style="white-space: nowrap">`await load()`</span> | Có cả thread, nhưng mặc định [mỗi lúc chỉ một thread chạy code Python](https://docs.python.org/3/glossary.html#term-global-interpreter-lock) |
| **TypeScript** | <span style="white-space: nowrap">`await load()`</span> | Việc lâu được chạy riêng, còn code thì [xong việc này mới đến việc khác](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model#run-to-completion) |
| **Rust** | <span style="white-space: nowrap">`thread::spawn(load)`</span> | Nhiều lỗi khi các thread dùng chung dữ liệu [bị bắt ngay lúc biên dịch](https://doc.rust-lang.org/book/ch16-00-concurrency.html) |
| **Go** | <span style="white-space: nowrap">`go load()`</span> | Thêm chữ `go` là hàm chạy trong một [goroutine](https://go.dev/tour/concurrency/1), nhẹ hơn thread |

</div>

Cái chung thì học một lần, sang ngôn ngữ khác vẫn dùng được. Cái riêng thì phải học lại, và đó cũng là chỗ dễ nhầm: list rỗng ở Python tính là sai, sang TypeScript lại tính là đúng. [Một nghiên cứu](https://www.microsoft.com/en-us/research/publication/here-we-go-again/) đọc 450 câu hỏi trên Stack Overflow của những người đang học thêm ngôn ngữ mới. Có 276 câu hiểu sai vì mang cách nghĩ của ngôn ngữ cũ sang.

Vì vậy khi sang ngôn ngữ mới, mở docs ra so từng mục như trên với ngôn ngữ mình đã biết. Chỗ nào giống thì lướt qua, chỗ nào khác thì học kỹ.
