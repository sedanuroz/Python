import qrcode
import json
import os

# Teknofest görsellerindeki verilere göre hazırlanan 6 farklı görev seti
qr_missions = [
    {
        "qr_id": 1,
        "gorev": {
            "formasyon": {"aktif": True, "tip": "OKBASI"}, # Görsel a
            "manevra_pitch_roll": {"aktif": False, "pitch_deg": "-10", "roll_deg": "0"},
            "irtifa_degisim": {"aktif": True, "deger": 20},
            "bekleme_suresi_s": 3
        },
        "suruden_ayrilma": {"aktif": False, "ayrilacak_drone_id": None, "hedef_renk": None, "bekleme_suresi_s": None},
        "sonraki_qr": {"team_1": 2, "team_2": 3, "team_3": 4}
    },
    {
        "qr_id": 2,
        "gorev": {
            "formasyon": {"aktif": True, "tip": "V_FORMASYONU"}, # Görsel b
            "manevra_pitch_roll": {"aktif": True, "pitch_deg": "5", "roll_deg": "0"},
            "irtifa_degisim": {"aktif": False, "deger": 0},
            "bekleme_suresi_s": 5
        },
        "suruden_ayrilma": {"aktif": False, "ayrilacak_drone_id": None, "hedef_renk": None, "bekleme_suresi_s": None},
        "sonraki_qr": {"team_1": 3, "team_2": 4, "team_3": 5}
    },
    {
        "qr_id": 3,
        "gorev": {
            "formasyon": {"aktif": True, "tip": "CIZGI_FORMASYONU"}, # Görsel c
            "manevra_pitch_roll": {"aktif": False, "pitch_deg": "0", "roll_deg": "0"},
            "irtifa_degisim": {"aktif": True, "deger": 15},
            "bekleme_suresi_s": 4
        },
        "suruden_ayrilma": {"aktif": True, "ayrilacak_drone_id": 3, "hedef_renk": "MAVI", "bekleme_suresi_s": 8},
        "sonraki_qr": {"team_1": 4, "team_2": 5, "team_3": 6}
    },
    {
        "qr_id": 4,
        "gorev": {
            "formasyon": {"aktif": True, "tip": "OKBASI"},
            "manevra_pitch_roll": {"aktif": True, "pitch_deg": "0", "roll_deg": "10"},
            "irtifa_degisim": {"aktif": True, "deger": -10},
            "bekleme_suresi_s": 2
        },
        "suruden_ayrilma": {"aktif": False, "ayrilacak_drone_id": None, "hedef_renk": None, "bekleme_suresi_s": None},
        "sonraki_qr": {"team_1": 5, "team_2": 6, "team_3": 1}
    },
    {
        "qr_id": 5,
        "gorev": {
            "formasyon": {"aktif": True, "tip": "V_FORMASYONU"},
            "manevra_pitch_roll": {"aktif": False, "pitch_deg": "0", "roll_deg": "0"},
            "irtifa_degisim": {"aktif": True, "deger": 5},
            "bekleme_suresi_s": 6
        },
        "suruden_ayrilma": {"aktif": True, "ayrilacak_drone_id": 1, "hedef_renk": "KIRMIZI", "bekleme_suresi_s": 12},
        "sonraki_qr": {"team_1": 6, "team_2": 1, "team_3": 2}
    },
    {
        "qr_id": 6,
        "gorev": {
            "formasyon": {"aktif": True, "tip": "CIZGI_FORMASYONU"},
            "manevra_pitch_roll": {"aktif": True, "pitch_deg": "-5", "roll_deg": "5"},
            "irtifa_degisim": {"aktif": False, "deger": 0},
            "bekleme_suresi_s": 10
        },
        "suruden_ayrilma": {"aktif": False, "ayrilacak_drone_id": None, "hedef_renk": None, "bekleme_suresi_s": None},
        "sonraki_qr": {"team_1": 1, "team_2": 2, "team_3": 3}
    }
]

def generate_qr_codes(missions):
    output_path = "teknofest_qrs"
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    for mission in missions:
        # JSON verisini sıkıştırılmış (boşluksuz) string'e çeviriyoruz
        qr_content = json.dumps(mission, separators=(',', ':'))
        
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_H, # Yüksek hata düzeltme
            box_size=10,
            border=4,
        )
        qr.add_data(qr_content)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        file_name = f"{output_path}/mission_qr_{mission['qr_id']}.png"
        img.save(file_name)
        print(f"Oluşturuldu: {file_name}")

if __name__ == "__main__":
    generate_qr_codes(qr_missions)
