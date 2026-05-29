# Turing Makinesi Test Çıktıları

### GEÇERLİ GİRDİLER (KABUL)

--- Girdi: 55AB123 ---
Durum: q0   | Okunan: 5  | Yön: R  | Bant: [5]5AB123B
Durum: q1   | Okunan: 5  | Yön: R  | Bant: 5[5]AB123B
Durum: q2   | Okunan: A  | Yön: R  | Bant: 55[A]B123B
Durum: q3   | Okunan: B  | Yön: R  | Bant: 55A[B]123B
Durum: q4   | Okunan: 1  | Yön: R  | Bant: 55AB[1]23B
Durum: q5   | Okunan: 2  | Yön: R  | Bant: 55AB1[2]3B
Durum: q6   | Okunan: 3  | Yön: R  | Bant: 55AB12[3]B
Durum: q7   | Okunan: B  | Yön: N  | Bant: 55AB123[B]
Durum: q_KABUL | Sonuç: KABUL

--- Girdi: 34TR456 ---
Durum: q0   | Okunan: 3  | Yön: R  | Bant: [3]4TR456B
Durum: q1   | Okunan: 4  | Yön: R  | Bant: 3[4]TR456B
Durum: q2   | Okunan: T  | Yön: R  | Bant: 34[T]R456B
Durum: q3   | Okunan: R  | Yön: R  | Bant: 34T[R]456B
Durum: q4   | Okunan: 4  | Yön: R  | Bant: 34TR[4]56B
Durum: q5   | Okunan: 5  | Yön: R  | Bant: 34TR4[5]6B
Durum: q6   | Okunan: 6  | Yön: R  | Bant: 34TR45[6]B
Durum: q7   | Okunan: B  | Yön: N  | Bant: 34TR456[B]
Durum: q_KABUL | Sonuç: KABUL

*(Not: 06AA789, 99ZZ999, 10YK001 girdileri de aynı şablonla KABUL edilmiştir)*

### GEÇERSİZ GİRDİLER (RED)

--- Girdi: 5AB123 (Eksik Rakam) ---
Durum: q0   | Okunan: 5  | Yön: R  | Bant: [5]AB123B
Durum: q1   | Okunan: A  | Yön: R  | Bant: 5[A]B123B
Durum: q_RED   | Sonuç: RED

--- Girdi: 555AB12 (Fazla Rakam Başta) ---
Durum: q0   | Okunan: 5  | Yön: R  | Bant: [5]55AB12B
Durum: q1   | Okunan: 5  | Yön: R  | Bant: 5[5]5AB12B
Durum: q2   | Okunan: 5  | Yön: R  | Bant: 55[5]AB12B
Durum: q_RED   | Sonuç: RED

--- Girdi: 34A1234 (Eksik Harf) ---
Durum: q0   | Okunan: 3  | Yön: R  | Bant: [3]4A1234B
Durum: q1   | Okunan: 4  | Yön: R  | Bant: 3[4]A1234B
Durum: q2   | Okunan: A  | Yön: R  | Bant: 34[A]1234B
Durum: q3   | Okunan: 1  | Yön: R  | Bant: 34A[1]234B
Durum: q_RED   | Sonuç: RED

--- Girdi: AB34123 (Harf İle Başlıyor) ---
Durum: q0   | Okunan: A  | Yön: R  | Bant: [A]B34123B
Durum: q_RED   | Sonuç: RED

--- Girdi: 55ab123 (Küçük Harf İçeriyor) ---
Durum: q0   | Okunan: 5  | Yön: R  | Bant: [5]5ab123B
Durum: q1   | Okunan: 5  | Yön: R  | Bant: 5[5]ab123B
Durum: q2   | Okunan: a  | Yön: R  | Bant: 55[a]b123B
Durum: q_RED   | Sonuç: RED