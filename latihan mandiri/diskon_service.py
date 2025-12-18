import pdb

class DiskonCalculator:
    """Menghitung harga akhir setelah diskon."""
    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
        # Langkah 1: Hitung jumlah diskon (Logika ini sudah benar)
        jumlah_diskon = harga_awal * persentase_diskon / 100 
        
        # Langkah 2: Hitung harga setelah diskon
        harga_akhir = harga_awal - jumlah_diskon
        
        # pdb.set_trace() # < Aktifkan ini untuk melacak nilai sebelum bug PPN 
        
        return harga_akhir

if __name__ == '__main__':
    calc = DiskonCalculator()
    # Input: 1000, 10%. Hasil yang diharapkan (tanpa PPN): 900.0
    hasil = calc.hitung_diskon(1000, 10)
    print(f"Hasil Akhir (dengan bug PPN): {hasil}") 
    # Output akan menjadi 990.0 karena bug PPN tersebut.r