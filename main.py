# -*- coding: utf-8 -*-
"""
Turing Makinesi ile Araç Plaka Formatı Tanıyıcı
Format: NNLLNNN (N: Rakam, L: Büyük Harf)
"""

class PlateRecognizerTM:
    def __init__(self, input_str):
        self.input_str = input_str
        # Turing bandı: Girdinin sonuna boşluk (B) eklenir
        self.tape = list(input_str) + ['B'] 
        self.head = 0
        self.state = "q0"
        self.history = []
        
    def record_step(self, read_sym, direction):
        left = "".join(self.tape[:self.head])
        curr = self.tape[self.head] if self.head < len(self.tape) else 'B'
        right = "".join(self.tape[self.head+1:])
        tape_visual = f"{left}[{curr}]{right}"
        
        step_info = (
            f"Durum: {self.state:<4} | "
            f"Okunan: {read_sym:<2} | "
            f"Yön: {direction:<2} | "
            f"Bant: {tape_visual}"
        )
        self.history.append(step_info)

    def run(self):
        while self.state not in ["q_KABUL", "q_RED"]:
            char = self.tape[self.head]
            
            # Adımı kaydet
            self.record_step(char, 'R' if self.state != "q7" else 'N')
            
            # Durum Geçiş (Transition) Mantığı
            if self.state == "q0": # İlk Rakam Bekleniyor
                if char.isdigit():
                    self.state = "q1"
                else:
                    self.state = "q_RED"
                    
            elif self.state == "q1": # İkinci Rakam Bekleniyor
                if char.isdigit():
                    self.state = "q2"
                else:
                    self.state = "q_RED"
                    
            elif self.state == "q2": # İlk Büyük Harf Bekleniyor
                if char.isupper() and char.isalpha():
                    self.state = "q3"
                else:
                    self.state = "q_RED"
                    
            elif self.state == "q3": # İkinci Büyük Harf Bekleniyor
                if char.isupper() and char.isalpha():
                    self.state = "q4"
                else:
                    self.state = "q_RED"
                    
            elif self.state == "q4": # Üçüncü Rakam Bekleniyor
                if char.isdigit():
                    self.state = "q5"
                else:
                    self.state = "q_RED"
                    
            elif self.state == "q5": # Dördüncü Rakam Bekleniyor
                if char.isdigit():
                    self.state = "q6"
                else:
                    self.state = "q_RED"
                    
            elif self.state == "q6": # Beşinci Rakam Bekleniyor
                if char.isdigit():
                    self.state = "q7"
                else:
                    self.state = "q_RED"
                    
            elif self.state == "q7": # Boşluk (Bant Sonu) Bekleniyor - 7 Karakter Kontrolü
                if char == 'B':
                    self.state = "q_KABUL"
                else:
                    self.state = "q_RED" # 7'den fazla karakter varsa reddet
            
            # Kafayı sağa kaydır (Kabul veya Red durumunda hareket etmez)
            if self.state not in ["q_KABUL", "q_RED"]:
                self.head += 1

        return self.state

    def display_results(self):
        print(f"\n--- Girdi: {self.input_str} ---")
        for step in self.history:
            print(step)
            
        if self.state == "q_KABUL":
            print(f"Durum: q_KABUL | Sonuç: KABUL")
        else:
            print(f"Durum: q_RED   | Sonuç: RED")
        print("-" * 30)

if __name__ == "__main__":
    # 5 Geçerli, 5 Geçersiz Test Örneği
    test_cases = [
        # GEÇERLİLER
        "55AB123", "34TR456", "06AA789", "99ZZ999", "10YK001",
        # GEÇERSİZLER
        "5AB123",    # Eksik rakam
        "555AB12",   # Fazla rakam başta
        "34A1234",   # Eksik harf
        "AB34123",   # Harf ile başlıyor
        "55ab123"    # Küçük harf içeriyor
    ]
    
    for tc in test_cases:
        tm = PlateRecognizerTM(tc)
        tm.run()
        tm.display_results()