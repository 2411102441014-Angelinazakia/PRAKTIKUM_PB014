import pdb

class DiskonCalculator:
    """Menghitung harga akhir setelah diskon."""
    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
        # pdb.set_trace() # Aktifkan ini untuk debugging di Langkah 2
        
        # BUG LOGIKA: Persentase tidak dibagi 100
        jumlah_diskon = harga_awal * persentase_diskon 
        
        harga_akhir = harga_awal - jumlah_diskon
        return harga_akhir

if __name__ == '__main__':
    calc = DiskonCalculator()
    # Input: 1000, 10%. Harapan: 900.0
    hasil = calc.hitung_diskon(1000, 10)
    print(f"Hasil: {hasil}") 
    # Output saat ini: -9000.0 