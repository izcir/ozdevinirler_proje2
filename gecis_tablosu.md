# Turing Makinesi Geçiş Tablosu (Plaka Tanıyıcı)

Format: NNLLNNN (N: 0-9 Arası Rakam, L: A-Z Arası Büyük Harf)

| Mevcut Durum | Okunan Sembol Tipi | Sonraki Durum | Yazılan Sembol | Kafa Hareketi | Açıklama |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **q0** | Rakam (0-9) | q1 | Değişmez | R | [cite_start]İlk rakam okundu[cite: 167]. |
| **q0** | Harf / Diğer | q_RED | Değişmez | N | [cite_start]Hatalı format, reddet[cite: 160]. |
| **q1** | Rakam (0-9) | q2 | Değişmez | R | [cite_start]İkinci rakam okundu[cite: 168]. |
| **q1** | Harf / Diğer | q_RED | Değişmez | N | Hatalı format, reddet. |
| **q2** | Büyük Harf (A-Z) | q3 | Değişmez | R | [cite_start]İlk harf okundu[cite: 169]. [cite_start]Küçük harf ise reddedilir. |
| **q2** | Rakam / Diğer | q_RED | Değişmez | N | [cite_start]Hatalı format, reddet[cite: 159]. |
| **q3** | Büyük Harf (A-Z) | q4 | Değişmez | R | [cite_start]İkinci harf okundu[cite: 170]. |
| **q3** | Rakam / Diğer | q_RED | Değişmez | N | Hatalı format, reddet. |
| **q4** | Rakam (0-9) | q5 | Değişmez | R | [cite_start]Üçüncü rakam (son grubun ilki) okundu[cite: 171]. |
| **q4** | Harf / Diğer | q_RED | Değişmez | N | Hatalı format, reddet. |
| **q5** | Rakam (0-9) | q6 | Değişmez | R | [cite_start]Dördüncü rakam okundu[cite: 172]. |
| **q5** | Harf / Diğer | q_RED | Değişmez | N | Hatalı format, reddet. |
| **q6** | Rakam (0-9) | q7 | Değişmez | R | [cite_start]Beşinci rakam okundu[cite: 174]. |
| **q6** | Harf / Diğer | q_RED | Değişmez | N | Hatalı format, reddet. |
| **q7** | B (Boşluk) | q_KABUL | Değişmez | N | [cite_start]7 karakter sınırı doğrulandı, kabul et[cite: 155, 175]. |
| **q7** | Herhangi bir char | q_RED | Değişmez | N | [cite_start]Plaka 7 karakterden uzun, reddet. |