# tools_bmi.py
def hitung_bmi(berat, tinggi_cm):
    """
    Menghitung BMI (Body Mass Index) dan kategori
    berat: dalam kg
    tinggi_cm: dalam cm
    """
    try:
        tinggi_m = tinggi_cm / 100  # konversi ke meter
        bmi = berat / (tinggi_m ** 2)
        bmi = round(bmi, 2)

        if bmi < 18.5:
            kategori = "Kurus"
        elif bmi < 25:
            kategori = "Normal"
        elif bmi < 30:
            kategori = "Overweight"
        else:
            kategori = "Obesitas"

        return f"BMI: {bmi} ({kategori})"
    except ZeroDivisionError:
        return "Tinggi tidak boleh nol!"
    except Exception as e:
        return f"Terjadi error: {e}"
