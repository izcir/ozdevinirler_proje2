stateDiagram-v2
    direction LR
    
    [*] --> q0 : Başla
    
    q0 --> q1 : Rakam
    q0 --> q_RED : Harf/Diğer
    
    q1 --> q2 : Rakam
    q1 --> q_RED : Harf/Diğer
    
    q2 --> q3 : Büyük Harf
    q2 --> q_RED : Rakam/Küçük/Diğer
    
    q3 --> q4 : Büyük Harf
    q3 --> q_RED : Rakam/Küçük/Diğer
    
    q4 --> q5 : Rakam
    q4 --> q_RED : Harf/Diğer
    
    q5 --> q6 : Rakam
    q5 --> q_RED : Harf/Diğer
    
    q6 --> q7 : Rakam
    q6 --> q_RED : Harf/Diğer
    
    q7 --> q_KABUL : Boşluk (B)
    q7 --> q_RED : Fazla Karakter
    
    q_KABUL --> [*] : KABUL
    q_RED --> [*] : RED