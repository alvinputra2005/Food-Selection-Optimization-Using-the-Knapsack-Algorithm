from abc import ABC, abstractmethod


class Kendaraan:
    def __init__(self, nama: str, harga_per_hari: float):
        self._nama = nama
        self._harga_per_hari = harga_per_hari
        self._diskon = 0.0  # disimpan terlindungi (enkapsulasi)

    # --- getter & setter ---
    @property
    def nama(self) -> str:
        return self._nama

    @nama.setter
    def nama(self, nilai: str):
        if not nilai.strip():
            raise ValueError("Nama tidak boleh kosong")
        self._nama = nilai

    @property
    def harga_per_hari(self) -> float:
        return self._harga_per_hari

    @harga_per_hari.setter
    def harga_per_hari(self, nilai: float):
        if nilai <= 0:
            raise ValueError("Harga harus lebih besar dari 0")
        self._harga_per_hari = nilai

    @property
    def diskon(self) -> float:
        return self._diskon

    @diskon.setter
    def diskon(self, nilai: float):
        if not 0.0 <= nilai <= 0.5:
            raise ValueError("Diskon harus 0.0–0.5 (0–50%)")
        self._diskon = nilai

    @property
    def harga_setelah_diskon(self) -> float:
        return self._harga_per_hari * (1 - self._diskon)

    def deskripsi(self) -> str:
        # default, di-override di turunan
        return f"{self.nama}, Rp {self.harga_setelah_diskon:,.0f}/hari"

class Mobil(Kendaraan):
    def __init__(self, nama: str, harga_per_hari: float, kursi: int, supir_termasuk: bool):
        super().__init__(nama, harga_per_hari)
        self.kursi = kursi
        self.supir_termasuk = supir_termasuk

    def deskripsi(self) -> str:  # override
        supir = "dengan supir" if self.supir_termasuk else "tanpa supir"
        return f"Mobil {self.nama} ({self.kursi} kursi, {supir}), Rp {self.harga_setelah_diskon:,.0f}/hari"


class Motor(Kendaraan):
    def __init__(self, nama: str, harga_per_hari: float, cc: int):
        super().__init__(nama, harga_per_hari)
        self.cc = cc

    def deskripsi(self) -> str:  # override
        return f"Motor {self.nama} ({self.cc} cc), Rp {self.harga_setelah_diskon:,.0f}/hari"

class Sewa:
    def __init__(self):
        self._daftar = []

    def tambah(self, kendaraan: Kendaraan):
        self._daftar.append(kendaraan)

    def tampilkan_semua(self):
        print("=== Daftar Kendaraan ===")
        for item in self._daftar:
            print("-", item.deskripsi())

    def hitung_biaya(self, nama: str, hari: int) -> float:
        for item in self._daftar:
            if item.nama.lower() == nama.lower():
                return item.harga_setelah_diskon * hari
        raise ValueError(f"Kendaraan '{nama}' tidak ditemukan")


def demo():
    avanza = Mobil("Avanza", 450_000, kursi=7, supir_termasuk=False)
    alphard = Mobil("Alphard", 1_500_000, kursi=7, supir_termasuk=True)
    nmax = Motor("NMax", 120_000, cc=155)

    alphard.diskon = 0.1   # setter diskon
    nmax.diskon = 0.05
    avanza.harga_per_hari = 470_000  # setter harga
    avanza.nama = "Avanza G"         # setter nama

    sewa = Sewa()
    for k in (avanza, alphard, nmax):
        sewa.tambah(k)

    sewa.tampilkan_semua()

    nama_pilihan = "Alphard"
    hari = 3
    total = sewa.hitung_biaya(nama_pilihan, hari)
    print(f"\nTotal sewa {nama_pilihan} selama {hari} hari: Rp {total:,.0f}")


if __name__ == "__main__":
    demo()
