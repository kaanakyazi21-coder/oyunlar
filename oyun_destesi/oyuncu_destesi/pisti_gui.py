# pisti_gui.py — ADIM 3: Masa kuralları bağlandı (aynı değer, Vale, pişti, toplama)
import tkinter as tk
from tkinter import ttk

from oyuncu_destesi import masa as m_masa, oyuncu as m_oyuncu

# ---- Görsel: semboller ----
SUIT_TO_SYMBOL = {
    "Karo": "♦", "Kupa": "♥", "Sinek": "♣", "Maça": "♠",
    "karo": "♦", "kupa": "♥", "sinek": "♣", "maça": "♠"
}
RANK_MAP = {"As": "A", "Vale": "J", "Kız": "Q", "Papaz": "K"}


def card_label(kart):
    """Kartı güvenli şekilde etiketle (None dahil)."""
    if kart is None:
        return "—"
    suit = getattr(kart, "isim", "?")          # Sinek/Karo/Kupa/Maça
    rank = getattr(kart, "deger", "?")         # As, 2..10, Vale, Kız, Papaz
    suit_symbol = SUIT_TO_SYMBOL.get(str(suit), str(suit))
    rank_str = RANK_MAP.get(str(rank), str(rank))
    return f"{suit_symbol}{rank_str}"


# ---- Yardımcılar ----
_HAND_ATTR_CANDIDATES = ("el", "eldekiler", "hand", "kartlar", "eldeki_kartlar")

def get_hand(player):
    for attr in _HAND_ATTR_CANDIDATES:
        if hasattr(player, attr):
            val = getattr(player, attr)
            if val is None:
                val = []
                setattr(player, attr, val)
            return val
    player.el = []
    return player.el

def clear_hand(player):
    for attr in _HAND_ATTR_CANDIDATES:
        if hasattr(player, attr):
            setattr(player, attr, [])
            return
    player.el = []

def give_card(player, card):
    if card is not None:
        get_hand(player).append(card)

def deck_len(masa_obj):
    try:
        return len(masa_obj.deste.kartlar)
    except Exception:
        return 0

def _safe_draw_from_masa_deck(masa_obj):
    """Deste.kart_ver() None dönerse bile iç listeden çekerek bir kart döndürmeye çalış."""
    try:
        if hasattr(masa_obj.deste, "kart_ver"):
            c = masa_obj.deste.kart_ver()
            if c is not None:
                return c
    except Exception:
        pass
    lst = getattr(masa_obj.deste, "kartlar", None)
    if isinstance(lst, list) and lst:
        try:
            return lst.pop(0)
        except Exception:
            return None
    return None


class PistiApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pişti - Görsel")
        self.geometry("900x600")
        self.minsize(800, 500)

        # Üst bar
        top = ttk.Frame(self, padding=8)
        top.pack(side="top", fill="x")
        ttk.Label(top, text="Pişti", font=("Segoe UI", 14, "bold")).pack(side="left")
        ttk.Button(top, text="↻ Yeni Oyun", command=self.new_game).pack(side="right")

        # Masa (Canvas)
        self.canvas = tk.Canvas(self, bg="#0f172a", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.redraw())

        # Alt: durum + el butonları
        bottom = ttk.Frame(self, padding=6)
        bottom.pack(side="bottom", fill="x")
        self.status = tk.StringVar(value="Hazır.")
        ttk.Label(bottom, textvariable=self.status).pack(side="left")

        self.hand_frame = ttk.Frame(self, padding=6)
        self.hand_frame.pack(side="bottom", fill="x")

        # Model & durumlar
        self.masa: m_masa.Masa | None = None
        self.player: m_oyuncu.Oyuncu | None = None
        self.bot: m_oyuncu.Oyuncu | None = None
        self.turn = "player"   # "player" | "bot"

        # 1..9 kısayolu
        for i in range(1, 10):
            self.bind(str(i), self._play_by_key)

        self.new_game()

    # ---------- Oyun başlat ----------
    def new_game(self):
        # Oyuncular
        self.player = m_oyuncu.Oyuncu("Siz")
        self.bot = m_oyuncu.Oyuncu("Bot")

        # Masa: deste kurar, ortayı 4 kartla başlatır
        self.masa = m_masa.Masa([self.player, self.bot])

        # İlk dağıtım
        self.masa.dagit()

        # Eğer dagit() kimseye kart vermediyse (kart_ver None döndürdüğü için) GUI telafisi yap
        if len(get_hand(self.player)) == 0 and len(get_hand(self.bot)) == 0:
            for _ in range(4):
                give_card(self.player, _safe_draw_from_masa_deck(self.masa))
                give_card(self.bot, _safe_draw_from_masa_deck(self.masa))

        self.turn = "player"
        self._draw_hand_buttons()
        self.redraw()
        self.status.set("Kartına tıkla (veya 1-4).")

    # ---------- Kural uygulama ----------
    def _vale_mi(self, kart):
        return getattr(kart, "deger", None) == "Vale"

    def _ortayi_al(self, alan_oyuncu, atilan_kart):
        """
        Ortayı alan oyuncuya kartları ver, pişti kontrolü yap.
        Sizin masa.py akışınızla aynı olacak şekilde uyguluyoruz:
            if len(orta) == 1: pişti
            orta.append(atılan)
            oyuncu.topla(orta)
            orta.clear()
        """
        assert self.masa is not None
        if len(self.masa.orta) == 1 and hasattr(alan_oyuncu, "pisti"):
            alan_oyuncu.pisti()

        self.masa.orta.append(atilan_kart)
        if hasattr(alan_oyuncu, "topla"):
            alan_oyuncu.topla(self.masa.orta)
        self.masa.orta.clear()

    def _hamleyi_isle(self, oynayan, atilan_kart):
        """
        Bir kart oynandığında kuralı uygula:
          - Vale ise ortayı alır.
          - Değer aynıysa (masa.kural_kontrol True) ortayı alır.
          - Aksi halde orta yığına bırakılır.
        """
        assert self.masa is not None

        if self._vale_mi(atilan_kart):
            self._ortayi_al(oynayan, atilan_kart)
            return

        kural = False
        if hasattr(self.masa, "kural_kontrol"):
            try:
                kural = self.masa.kural_kontrol(atilan_kart)
            except Exception:
                kural = False

        if kural:
            self._ortayi_al(oynayan, atilan_kart)
        else:
            self.masa.orta.append(atilan_kart)

    # ---------- Çizim ----------
    def redraw(self):
        self.canvas.delete("all")
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()

        # Masa konturu
        self.canvas.create_oval(20, 20, w - 20, h - 20, outline="#94a3b8")

        # Üst bilgi
        dlen = deck_len(self.masa)
        bot_el = len(get_hand(self.bot))
        self.canvas.create_text(120, 45, text=f"Deste: {dlen}", fill="white", font=("Segoe UI", 12))
        self.canvas.create_text(w // 2, 45, text=f"Bot el: {bot_el}", fill="white", font=("Segoe UI", 12))
        self.canvas.create_text(
            w - 120, 45,
            text=("Sıra: Siz" if self.turn == "player" else "Sıra: Bot"),
            fill="white", font=("Segoe UI", 12)
        )

        # Orta: yığının son geçerli kartı (None'ları yok say)
        last_valid = None
        if self.masa and getattr(self.masa, "orta", None):
            for c in reversed(self.masa.orta):
                if c is not None:
                    last_valid = c
                    break

        label = card_label(last_valid)
        self._draw_card_rect(w // 2, h // 2, label)

        # Debug/status: anlık el sayıları
        try:
            self.status.set(
                f"Kartına tıkla (veya 1-4). | Sen: {len(get_hand(self.player))} | Bot: {len(get_hand(self.bot))}"
            )
        except Exception:
            pass

    def _draw_card_rect(self, x, y, label):
        W, H = 90, 130
        self.canvas.create_rectangle(
            x - W // 2, y - H // 2, x + W // 2, y + H // 2,
            fill="#f8fafc", outline="#e2e8f0", width=2
        )
        self.canvas.create_text(x, y, text=label, font=("Segoe UI", 18))

    def _draw_hand_buttons(self):
        for w in self.hand_frame.winfo_children():
            w.destroy()
        for i, k in enumerate(get_hand(self.player)):
            ttk.Button(
                self.hand_frame, text=card_label(k),
                command=lambda idx=i: self.play_card(idx)
            ).pack(side="left", padx=4, pady=4)

    # ---------- Etkileşim ----------
    def play_card(self, index):
        if self.turn != "player" or not self.masa:
            return
        hand = get_hand(self.player)
        if not (0 <= index < len(hand)):
            return

        atilan = hand.pop(index)
        self._hamleyi_isle(self.player, atilan)

        self._draw_hand_buttons()
        self.redraw()

        # Sıra bota
        self.turn = "bot"
        self.after(700, self._bot_move)

    def _bot_move(self):
        if not self.masa:
            return

        hand = get_hand(self.bot)
        if hand:
            atilan = hand.pop(0)  # basit strateji
            self._hamleyi_isle(self.bot, atilan)

        # Elde kart kalmadıysa ve destede kart varsa 4'er dağıt
        if not get_hand(self.player) and not get_hand(self.bot) and deck_len(self.masa) > 0:
            self.masa.dagit()

            # dagit() başarısızsa GUI telafisi:
            if len(get_hand(self.player)) == 0 and len(get_hand(self.bot)) == 0 and deck_len(self.masa) > 0:
                for _ in range(4):
                    give_card(self.player, _safe_draw_from_masa_deck(self.masa))
                    give_card(self.bot, _safe_draw_from_masa_deck(self.masa))

            self._draw_hand_buttons()

        # Sıra tekrar sizde
        self.turn = "player"
        self.redraw()

    def _play_by_key(self, e):
        try:
            idx = int(e.char) - 1
        except Exception:
            return
        if 0 <= idx < len(get_hand(self.player)):
            self.play_card(idx)


if __name__ == "__main__":
    app = PistiApp()
    app.mainloop()
