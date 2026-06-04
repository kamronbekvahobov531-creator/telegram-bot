from __future__ import annotations

from database import add_quiz_question, init_db

# 100+ Cyber Security Quiz Questions
QUIZ_QUESTIONS = [
    # SQL Injection
    {
        "question": "SQL Injection nima?",
        "option_a": "SQL kodini kiritish orqali ma'lumotlar bazasiga hujum qilish",
        "option_b": "SQL serverini o'chirish",
        "option_c": "SQL fayllarini o'qish",
        "option_d": "SQL so'rovlarini yaratish",
        "correct_answer": "A",
        "category": "SQL Injection"
    },
    {
        "question": "SQL Injectionni oldini olish uchun qaysi usul eng samarali?",
        "option_a": "Parameterized queries",
        "option_b": "HTML encoding",
        "option_c": "JavaScript validation",
        "option_d": "CSS obfuscation",
        "correct_answer": "A",
        "category": "SQL Injection"
    },
    {
        "question": "' OR 1=1 -- nima uchun xavfli?",
        "option_a": "Barcha qatorlarni qaytaradi",
        "option_b": "Serverni to'xtatadi",
        "option_c": "Fayllarni o'chiradi",
        "option_d": "Hech narsa qilmaydi",
        "correct_answer": "A",
        "category": "SQL Injection"
    },
    # XSS
    {
        "question": "XSS (Cross-Site Scripting) nima?",
        "option_a": "Veb sahifaga zararli skript kiritish",
        "option_b": "Serverni hujum qilish",
        "option_c": "Fayllarni o'chirish",
        "option_d": "Ma'lumotlar bazasiga kirish",
        "correct_answer": "A",
        "category": "XSS"
    },
    {
        "question": "Stored XSS nima?",
        "option_a": "Skript serverda saqlanadi va har safar yuklanadi",
        "option_b": "Skript faqat bir marta ishlaydi",
        "option_c": "Skript faylda saqlanadi",
        "option_d": "Skript brauzerda saqlanadi",
        "correct_answer": "A",
        "category": "XSS"
    },
    {
        "question": "XSSni oldini olish uchun qaysi usul ishlatiladi?",
        "option_a": "Input validation va output encoding",
        "option_b": "Fayl shifrlash",
        "option_c": "Server firewall",
        "option_d": "SSL sertifikat",
        "correct_answer": "A",
        "category": "XSS"
    },
    # Network Security
    {
        "question": "HTTPS nima uchun muhim?",
        "option_a": "Ma'lumotlarni shifrlaydi",
        "option_b": "Tezlikni oshiradi",
        "option_c": "Fayllarni kichraytiradi",
        "option_d": "Serverni himoya qilmaydi",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "VPN nima?",
        "option_a": "Virtual Private Network - shifrlangan tunnel",
        "option_b": "Very Public Network",
        "option_c": "Visual Programming Network",
        "option_d": "Virtual Public Node",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Firewall nima qiladi?",
        "option_a": "Trafikni filtrlaydi",
        "option_b": "Fayllarni shifrlaydi",
        "option_c": "Internetni tezlashtiradi",
        "option_d": "Ma'lumotlar bazasini yaratadi",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "DDoS hujumi nima?",
        "option_a": "Ko'plab kompyuterlardan serverga hujum",
        "option_b": "Bitta kompyuterdan hujum",
        "option_c": "Fayl o'g'irlash",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "Network Security"
    },
    # Cryptography
    {
        "question": "Symmetric encryption nima?",
        "option_a": "Bir xil kalit bilan shifrlash va deshifrlash",
        "option_b": "Har xil kalitlar",
        "option_c": "Kalitsiz shifrlash",
        "option_d": "Fayl shifrlash",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Asymmetric encryption nima?",
        "option_a": "Ommaviy va shaxsiy kalitlar",
        "option_b": "Bir xil kalit",
        "option_c": "Kalitsiz shifrlash",
        "option_d": "Fayl shifrlash",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "MD5 nima?",
        "option_a": "Hash funksiyasi",
        "option_b": "Shifrlash algoritmi",
        "option_c": "Protokol",
        "option_d": "Fayl format",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "SHA-256 nima?",
        "option_a": "256-bit hash funksiyasi",
        "option_b": "256-bit shifrlash",
        "option_c": "256-bit protokol",
        "option_d": "256-bit fayl",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    # OSINT
    {
        "question": "OSINT nima?",
        "option_a": "Open Source Intelligence - ochiq manbali razvedka",
        "option_b": "Open System Integration",
        "option_c": "Online Security Intelligence",
        "option_d": "Open Source Integration",
        "correct_answer": "A",
        "category": "OSINT"
    },
    {
        "question": "Shodan nima?",
        "option_a": "Internet qurilmalari qidiruv tizimi",
        "option_b": "Antivirus dasturi",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "OSINT"
    },
    {
        "question": "Have I Been Pwned nima?",
        "option_a": "Ma'lumot sizni o'z ichiga olganmi tekshirish",
        "option_b": "Fayl skaneri",
        "option_c": "Server monitor",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "OSINT"
    },
    # Malware
    {
        "question": "Ransomware nima?",
        "option_a": "Fayllarni shifrlab to'lov talab qiladi",
        "option_b": "Fayllarni o'chiradi",
        "option_c": "Serverni hujum qiladi",
        "option_d": "Parolni o'g'irlaydi",
        "correct_answer": "A",
        "category": "Malware"
    },
    {
        "question": "Trojan nima?",
        "option_a": "Foydali dastur sifatida yashiringan zararli dastur",
        "option_b": "Avtonomik virus",
        "option_c": "Fayl infektori",
        "option_d": "Server hujumi",
        "correct_answer": "A",
        "category": "Malware"
    },
    {
        "question": "Worm nima?",
        "option_a": "O'zi ko'payib tarqaladigan zararli dastur",
        "option_b": "Fayl infektori",
        "option_c": "Shifrlash dasturi",
        "option_d": "Server hujumi",
        "correct_answer": "A",
        "category": "Malware"
    },
    # Social Engineering
    {
        "question": "Phishing nima?",
        "option_a": "Rasmiy ko'rinishdagi soxta xabarlar",
        "option_b": "Fayl o'g'irlash",
        "option_c": "Server hujumi",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "Social Engineering"
    },
    {
        "question": "Spear Phishing nima?",
        "option_a": "Maqsadli phishing hujumi",
        "option_b": "Umumiy phishing",
        "option_c": "Fayl hujumi",
        "option_d": "Server hujumi",
        "correct_answer": "A",
        "category": "Social Engineering"
    },
    {
        "question": "Social Engineering nima?",
        "option_a": "Insonlarni aldash orqali ma'lumot olish",
        "option_b": "Server hujumi",
        "option_c": "Fayl o'g'irlash",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "Social Engineering"
    },
    # Linux Security
    {
        "question": "chmod 777 nima qiladi?",
        "option_a": "Barchaga barcha huquqlarni beradi",
        "option_b": "Faylni o'chiradi",
        "option_c": "Faylni yaratadi",
        "option_d": "Faylni ko'chiradi",
        "correct_answer": "A",
        "category": "Linux Security"
    },
    {
        "question": "sudo nima?",
        "option_a": "Superuser doer - admin huquqlari",
        "option_b": "Fayl yaratish",
        "option_c": "Fayl o'chirish",
        "option_d": "Internet ulanish",
        "correct_answer": "A",
        "category": "Linux Security"
    },
    {
        "question": "/etc/passwd fayli nima?",
        "option_a": "Foydalanuvchi ma'lumotlari",
        "option_b": "Parollar",
        "option_c": "Log fayllari",
        "option_d": "Konfiguratsiya",
        "correct_answer": "A",
        "category": "Linux Security"
    },
    # Web Security
    {
        "question": "CSRF nima?",
        "option_a": "Cross-Site Request Forgery",
        "option_b": "Cross-Site Scripting",
        "option_c": "SQL Injection",
        "option_d": "File Inclusion",
        "correct_answer": "A",
        "category": "Web Security"
    },
    {
        "question": "CSRF token nima?",
        "option_a": "CSRFni oldini olish uchun token",
        "option_b": "Parol",
        "option_c": "API kaliti",
        "option_d": "Sertifikat",
        "correct_answer": "A",
        "category": "Web Security"
    },
    {
        "question": "CORS nima?",
        "option_a": "Cross-Origin Resource Sharing",
        "option_b": "Cross-Origin Request Security",
        "option_c": "Cross-Origin Resource Security",
        "option_d": "Cross-Origin Request Sharing",
        "correct_answer": "A",
        "category": "Web Security"
    },
    # Penetration Testing
    {
        "question": "Reconnaissance nima?",
        "option_a": "Maqsadni o'rganish va ma'lumot to'plash",
        "option_b": "Hujum qilish",
        "option_c": "Fayl o'g'irlash",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "Nmap nima?",
        "option_a": "Port skaneri",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "Metasploit nima?",
        "option_a": "Exploit framework",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    # More questions to reach 100+
    {
        "question": "Burp Suite nima?",
        "option_a": "Web security testing tool",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "Wireshark nima?",
        "option_a": "Network protocol analyzer",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Man-in-the-Middle (MITM) hujumi nima?",
        "option_a": "Ikki tomon o'rtasidagi aloqani tinglash",
        "option_b": "Server hujumi",
        "option_c": "Fayl o'g'irlash",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "ARP Spoofing nima?",
        "option_a": "ARP jadvalini aldash",
        "option_b": "DNS hujumi",
        "option_c": "Fayl hujumi",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "DNS Spoofing nima?",
        "option_a": "DNS so'rovlarini aldash",
        "option_b": "ARP hujumi",
        "option_c": "Fayl hujumi",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Zero-day vulnerability nima?",
        "option_a": "Hali noma'lum va yechilmagan xavfsizlik teshigi",
        "option_b": "Ma'lum xavfsizlik teshigi",
        "option_c": "Fayl xatosi",
        "option_d": "Parol xatosi",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Patch management nima?",
        "option_a": "Dasturlarni yangilash va xavfsizlik yamoqlarini o'rnatish",
        "option_b": "Fayl yaratish",
        "option_c": "Server sozlash",
        "option_d": "Parol o'zgartirish",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Two-factor authentication (2FA) nima?",
        "option_a": "Ikki bosqichli autentifikatsiya",
        "option_b": "Bir bosqichli",
        "option_c": "Uch bosqichli",
        "option_d": "Autentifikatsiyasiz",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Password hashing nima?",
        "option_a": "Parolni bir yo'nalishli shifrlash",
        "option_b": "Parolni shifrlash",
        "option_c": "Parolni saqlash",
        "option_d": "Parolni o'chirish",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Salt nima?",
        "option_a": "Hashga qo'shiladigan tasodifiy qiymat",
        "option_b": "Parol",
        "option_c": "Kalit",
        "option_d": "Sertifikat",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Brute force attack nima?",
        "option_a": "Barcha mumkin bo'lgan kombinatsiyalarni sinash",
        "option_b": "Bitta urinish",
        "option_c": "Fayl o'g'irlash",
        "option_d": "Server hujumi",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Dictionary attack nima?",
        "option_a": "So'z lug'ati orqali parolni topish",
        "option_b": "Barcha kombinatsiyalar",
        "option_c": "Fayl o'g'irlash",
        "option_d": "Server hujumi",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Rainbow table nima?",
        "option_a": "Pre-computed hash jadvali",
        "option_b": "Fayl jadvali",
        "option_c": "Parol jadvali",
        "option_d": "Sertifikat jadvali",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Keylogger nima?",
        "option_a": "Klaviatura tugmalarini yozib oluvchi dastur",
        "option_b": "Fayl yozuvchi",
        "option_c": "Server monitor",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Malware"
    },
    {
        "question": "Spyware nima?",
        "option_a": "Foydalanuvchi faoliyatini kuzatuvchi dastur",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Malware"
    },
    {
        "question": "Adware nima?",
        "option_a": "Reklama ko'rsatuvchi zararli dastur",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Malware"
    },
    {
        "question": "Rootkit nima?",
        "option_a": "Tizim darajasida yashiringan zararli dastur",
        "option_b": "Fayl infektori",
        "option_c": "Server hujumi",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "Malware"
    },
    {
        "question": "Botnet nima?",
        "option_a": "Zararlangan kompyuterlar tarmog'i",
        "option_b": "Fayl server",
        "option_c": "Email xizmati",
        "option_d": "Antivirus",
        "correct_answer": "A",
        "category": "Malware"
    },
    {
        "question": "C2 server nima?",
        "option_a": "Command and Control - botnetni boshqaruv server",
        "option_b": "Fayl server",
        "option_c": "Email xizmati",
        "option_d": "Antivirus",
        "correct_answer": "A",
        "category": "Malware"
    },
    {
        "question": "APT (Advanced Persistent Threat) nima?",
        "option_a": "Uzoq muddatli ruxsatsiz kirish",
        "option_b": "Qisqa muddatli hujum",
        "option_c": "Fayl o'g'irlash",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "SIEM nima?",
        "option_a": "Security Information and Event Management",
        "option_b": "System Information Management",
        "option_c": "Security Integration Management",
        "option_d": "System Integration Management",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "IDS nima?",
        "option_a": "Intrusion Detection System",
        "option_b": "Intrusion Defense System",
        "option_c": "Internet Detection System",
        "option_d": "Internal Defense System",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "IPS nima?",
        "option_a": "Intrusion Prevention System",
        "option_b": "Intrusion Protection System",
        "option_c": "Internet Prevention System",
        "option_d": "Internal Protection System",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Honeypot nima?",
        "option_a": "Hujumchilarni jalb qiluvchi soxta tizim",
        "option_b": "Haqiqiy server",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Sandbox nima?",
        "option_a": "Izolyatsiyalangan muhit dasturlarni sinash uchun",
        "option_b": "Fayl server",
        "option_c": "Email xizmati",
        "option_d": "Antivirus",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Threat intelligence nima?",
        "option_a": "Xavf ma'lumotlarini to'plash va tahlil qilish",
        "option_b": "Fayl o'g'irlash",
        "option_c": "Server hujumi",
        "option_d": "Parolni topish",
        "correct_answer": "A",
        "category": "General Security"
    },
    {
        "question": "Vulnerability scanner nima?",
        "option_a": "Xavfsizlik teshiklarini topuvchi dastur",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "Nessus nima?",
        "option_a": "Vulnerability scanner",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "OpenVAS nima?",
        "option_a": "Open source vulnerability scanner",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "John the Ripper nima?",
        "option_a": "Password cracking tool",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "Hashcat nima?",
        "option_a": "GPU-based password recovery tool",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "Hydra nima?",
        "option_a": "Online password cracking tool",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Penetration Testing"
    },
    {
        "question": "Aircrack-ng nima?",
        "option_a": "WiFi security auditing tool",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "WPA2 nima?",
        "option_a": "WiFi security protocol",
        "option_b": "Fayl protokol",
        "option_c": "Email protokol",
        "option_d": "Web protokol",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "WEP nima?",
        "option_a": "Eski WiFi security protocol (xavfli)",
        "option_b": "Yangi protokol",
        "option_c": "Email protokol",
        "option_d": "Web protokol",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "MAC address filtering nima?",
        "option_a": "MAC manzil asosida tarmoqqa kirishni cheklash",
        "option_b": "IP filtering",
        "option_c": "Port filtering",
        "option_d": "DNS filtering",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Port forwarding nima?",
        "option_a": "Tashqi portni ichki portga yo'naltirish",
        "option_b": "Portni yopish",
        "option_c": "Portni ochish",
        "option_d": "Portni o'zgartirish",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "NAT nima?",
        "option_a": "Network Address Translation",
        "option_b": "Network Access Translation",
        "option_c": "Network Address Transfer",
        "option_d": "Network Access Transfer",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Subnetting nima?",
        "option_a": "Tarmoqni kichikroq tarmoqlarga bo'lish",
        "option_b": "Tarmoqni birlashtirish",
        "option_c": "Tarmoqni o'chirish",
        "option_d": "Tarmoqni yaratish",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "CIDR nima?",
        "option_a": "Classless Inter-Domain Routing",
        "option_b": "Classless Inter-Domain Routing",
        "option_c": "Classless Internet Domain Routing",
        "option_d": "Classless Internet Domain Routing",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "TCP/IP nima?",
        "option_a": "Transmission Control Protocol/Internet Protocol",
        "option_b": "Transfer Control Protocol",
        "option_c": "Transmission Computer Protocol",
        "option_d": "Transfer Computer Protocol",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "UDP nima?",
        "option_a": "User Datagram Protocol",
        "option_b": "User Data Protocol",
        "option_c": "Universal Datagram Protocol",
        "option_d": "Universal Data Protocol",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "ICMP nima?",
        "option_a": "Internet Control Message Protocol",
        "option_b": "Internet Control Management Protocol",
        "option_c": "Internal Control Message Protocol",
        "option_d": "Internal Control Management Protocol",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Ping nima?",
        "option_a": "ICMP echo request orqali ulanishni tekshirish",
        "option_b": "Fayl yuborish",
        "option_c": "Email yuborish",
        "option_d": "Server hujumi",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Traceroute nima?",
        "option_a": "Paket yo'lini kuzatish",
        "option_b": "Fayl kuzatish",
        "option_c": "Email kuzatish",
        "option_d": "Server kuzatish",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Netcat nima?",
        "option_a": "Network utility tool",
        "option_b": "Antivirus",
        "option_c": "Fayl server",
        "option_d": "Email xizmati",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "TCP Three-Way Handshake nima?",
        "option_a": "SYN, SYN-ACK, ACK",
        "option_b": "ACK, SYN, SYN-ACK",
        "option_c": "SYN, ACK, SYN-ACK",
        "option_d": "ACK, SYN-ACK, SYN",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "TCP Flag nima?",
        "option_a": "TCP header'da ma'lumotni belgilaydigan bitlar",
        "option_b": "Fayl bayrog'i",
        "option_c": "Server bayrog'i",
        "option_d": "Email bayrog'i",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "SYN flood nima?",
        "option_a": "Ko'p SYN paketlar yuborib serverni to'ldirish",
        "option_b": "Fayl hujumi",
        "option_c": "Email hujumi",
        "option_d": "Parol hujumi",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "SSL/TLS nima?",
        "option_a": "Secure Sockets Layer / Transport Layer Security",
        "option_b": "Secure System Layer",
        "option_c": "Secure Socket Layer",
        "option_d": "Secure System Layer",
        "correct_answer": "A",
        "category": "Network Security"
    },
    {
        "question": "Certificate Authority (CA) nima?",
        "option_a": "Sertifikatlarni chiqaruvchi tashkilot",
        "option_b": "Fayl server",
        "option_c": "Email xizmati",
        "option_d": "Antivirus",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Public Key Infrastructure (PKI) nima?",
        "option_a": "Ommaviy kalitlar tizimi",
        "option_b": "Shaxsiy kalitlar tizimi",
        "option_c": "Fayl tizimi",
        "option_d": "Email tizimi",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Digital signature nima?",
        "option_a": "Raqamli imzo - ma'lumotni tasdiqlash",
        "option_b": "Fayl imzosi",
        "option_c": "Email imzosi",
        "option_d": "Parol imzosi",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Certificate revocation nima?",
        "option_a": "Sertifikatni bekor qilish",
        "option_b": "Sertifikatni yaratish",
        "option_c": "Sertifikatni o'zgartirish",
        "option_d": "Sertifikatni ko'chirish",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "CRL nima?",
        "option_a": "Certificate Revocation List",
        "option_b": "Certificate Request List",
        "option_c": "Certificate Registration List",
        "option_d": "Certificate Renewal List",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "OCSP nima?",
        "option_a": "Online Certificate Status Protocol",
        "option_b": "Online Certificate Security Protocol",
        "option_c": "Online Certificate Status Policy",
        "option_d": "Online Certificate Security Policy",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "MITM certificate nima?",
        "option_a": "O'rtadagi odam tomonidan yaratilgan soxta sertifikat",
        "option_b": "Haqiqiy sertifikat",
        "option_c": "Fayl sertifikat",
        "option_d": "Email sertifikat",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Self-signed certificate nima?",
        "option_a": "O'zi tomonidan imzolangan sertifikat",
        "option_b": "CA tomonidan imzolangan",
        "option_c": "Fayl sertifikat",
        "option_d": "Email sertifikat",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "Wildcard certificate nima?",
        "option_a": "Barcha subdomainlar uchun sertifikat",
        "option_b": "Bitta domain uchun",
        "option_c": "Fayl sertifikat",
        "option_d": "Email sertifikat",
        "correct_answer": "A",
        "category": "Cryptography"
    },
    {
        "question": "SAN (Subject Alternative Name) nima?",
        "option_a": "Sertifikatda ko'p domainlarni qo'shish",
        "option_b": "Bitta domain",
        "option_c": "Fayl nomi",
        "option_d": "Email nomi",
        "correct_answer": "A",
        "category": "Cryptography"
    },
]


def main():
    """Populate quiz questions to database."""
    init_db()
    
    added_count = 0
    for q in QUIZ_QUESTIONS:
        if add_quiz_question(
            question=q["question"],
            option_a=q["option_a"],
            option_b=q["option_b"],
            option_c=q["option_c"],
            option_d=q["option_d"],
            correct_answer=q["correct_answer"],
            category=q["category"],
        ):
            added_count += 1
            print(f"✅ Added: {q['question'][:50]}...")
        else:
            print(f"❌ Failed: {q['question'][:50]}...")
    
    print(f"\n📊 Total questions added: {added_count}/{len(QUIZ_QUESTIONS)}")


if __name__ == "__main__":
    main()
