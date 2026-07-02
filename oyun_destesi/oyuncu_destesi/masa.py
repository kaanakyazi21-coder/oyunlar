import random
from deste import Deste
from kart import Kart
from oyuncu import Oyuncu

class Masa:
    def __init__(self, oyuncular: list[Oyuncu]):
        # Deste oluşturma
        self.deste = Deste()

        # Orta alana 4 kart koyma
        self.orta: list[Kart] = [self.deste.kart_ver() for _ in range(4)]

        # Oyuncuların listesini saklama
        self.oyuncular = oyuncular

    def dagit(self):
        """Her oyuncuya 4 kart dağıtır."""
        for oyuncu in self.oyuncular:
            for _ in range(4):
                kart = self.deste.kart_ver()
                if kart:
                    oyuncu.el.append(kart)

    def el_oyna(self):
        """Her oyuncunun elindeki kartları oynar."""
        for oyuncu in self.oyuncular:
            if oyuncu.el:
                # Oyuncunun elinden rastgele bir kart atar
                rastgele_index = random.randint(0, len(oyuncu.el) - 1)
                kart = oyuncu.kart_at(rastgele_index)
                if kart:
                    print(f"{oyuncu.isim} {kart} kartını oynadı.")
                    # Kural kontrolü burada yapılacak.
                    if self.kural_kontrol(kart):
                        print(f"{oyuncu.isim} kuralı geçerli!")
                        # Eğer kural kontrolü başarılıysa, kart orta alana eklenir
                        if len(self.orta) == 1:
                            # Eğer orta alanda sadece 1 kart varsa, oyuncu pist yapar
                            print(f"{oyuncu.isim} pist yaptı!")
                            oyuncu.pisti()

                        self.orta.append(kart)
                        oyuncu.topla(self.orta)
                        self.orta.clear()
                    else:
                        # Kural kontrolü başarısızsa, kart orta alana eklenir
                        self.orta.append(kart)

    def kural_kontrol(self, atilan: Kart):
        if self.orta:
            if atilan.deger == self.orta[-1].deger:
                return True
        return False

    def oyna(self):
        while self.deste.kartlar:
            self.dagit()
            for _ in range(4):
                self.el_oyna()
        # Oyun sonu kural kontrolü burada yapılacak.


if __name__ == "__main__":
    # Oyuncu örneklerini oluşturma
    oyuncu1 = Oyuncu("Ali")
    oyuncu2 = Oyuncu("Ayşe")
    oyuncu3 = Oyuncu("Mehmet")
    oyuncu4 = Oyuncu("Fatma")
    oyuncular = [oyuncu1, oyuncu2, oyuncu3, oyuncu4]

    # Masa örneğini oluşturma
    masa = Masa(oyuncular)

    # Oyunu başlatma
    masa.oyna()

    # Oyuncuların bilgilerini yazdırma
    for oyuncu in oyuncular:
        print(oyuncu)
        print()

    # Orta alandaki kartları yazdırma
    print(f"Orta alandaki kartlar ({len(masa.orta)}):", masa.orta)