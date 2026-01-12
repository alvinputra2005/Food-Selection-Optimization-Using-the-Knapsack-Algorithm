from abc import ABC, abstractmethod

class Kendaraan:
    def __kendaraan__(self, nama_kendaraan, harga_sewa, harga_diskon, harga_lebaran ):
        self.nama_kendaraan = nama_kendaraan
        self.harga_sewa = harga_sewa
        self.harga_diskon = harga_diskon
        self.harga_lebaran = harga_lebaran

    @property
    def nama_kendaraan(self) -> str:
        if (self.nama_kendaraan == int):
            raise ValueError("Harus berupa abjad")
        return self.nama_kendaraan

    @property
    def harga_sewa(self) -> int:
        return self.harga_sewa

    @property
    def harga_diskon(self) :
        return self.harga_diskon

    @harga_diskon.setter
    def harga_diskon(self, nilai) -> int:
            if not 0.0 <= nilai <= 0.5:
                raise ValueError("Diskon harus 0.0–0.5 (0–50%)")
            self._diskon = nilai

    @property
    def harga_sewa(self) -> int:
        return self.harga_sewa

    @property
    def harga_lebaran(self) -> int:
        return self.harga_lebaran

    @harga_diskon.setter
    def harga_lebaran(self, harga_sewa, sungkem):
        sungkem = (harga_sewa * 80)/100 + harga_sewa
        return sungkem

    def deskripsi(self) -> str:
            return f"{self.nama}, Rp {self.harga_setelah_diskon:,.0f}/hari"

class Mobil(Kendaraan):
     def __init__(self):
          super().__kendaraan__()