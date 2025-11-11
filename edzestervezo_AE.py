import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
from adat_AE import GyakorlatAE, GYAKORLATOK_AE

class EdzesAppAE:
    def __init__(self, root):
        self.root = root
        self.cel_var = tk.StringVar(value="Izomtömeg növelés")
        self.szint_var = tk.StringVar(value="Kezdő")
        self.nap_var = tk.IntVar(value=3)
        self.hely_var = tk.StringVar(value="Konditerem")
        self.nev_var = tk.StringVar(value="")
        self.app = "app"
        self.letrehoz_gui()

    def letrehoz_gui(self):
        main = ttk.Frame(self.root, padding=10)
        main.pack(fill="both", expand=True)
        ttk.Label(main, text="Edzéstervező - AE", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=5)
        ttk.Label(main, text="Név:").grid(row=1, column=0, sticky="w")
        ttk.Entry(main, textvariable=self.nev_var).grid(row=1, column=1, sticky="ew")
        ttk.Label(main, text="Cél:").grid(row=2, column=0, sticky="w")
        ttk.Combobox(main, textvariable=self.cel_var,
                     values=["Izomtömeg növelés", "Fogyás", "Erőnövelés", "Általános fittség"],
                     state="readonly").grid(row=2, column=1, sticky="ew")
        ttk.Label(main, text="Szint:").grid(row=3, column=0, sticky="w")
        ttk.Combobox(main, textvariable=self.szint_var,
                     values=["Kezdő", "Középhaladó", "Haladó"],
                     state="readonly").grid(row=3, column=1, sticky="ew")
        ttk.Label(main, text="Heti napok száma:").grid(row=4, column=0, sticky="w")
        ttk.Spinbox(main, from_=2, to=6, textvariable=self.nap_var).grid(row=4, column=1, sticky="ew")
        ttk.Label(main, text="Edzés helye:").grid(row=5, column=0, sticky="w")
        ttk.Combobox(main, textvariable=self.hely_var,
                     values=["Konditerem", "Otthon", "Saját testsúly"],
                     state="readonly").grid(row=5, column=1, sticky="ew")
        ttk.Button(main, text="Terv generálása", command=self.generate_plan_event).grid(row=6, column=0, pady=5, sticky="ew")
        ttk.Button(main, text="Terv mentése fájlba", command=self.save_plan_event).grid(row=6, column=1, pady=5, sticky="ew")
        self.szoveg = tk.Text(main, height=18, width=60)
        self.szoveg.grid(row=7, column=0, columnspan=2, pady=5, sticky="nsew")
        self.szoveg.insert("end", "Add meg az adataidat, majd kattints a 'Terv generálása' gombra.")
        main.columnconfigure(1, weight=1)
        main.rowconfigure(7, weight=1)

    def AE_valtoztat_intenzitas(self, cel, alap_ism):
        if cel == "Izomtömeg növelés":
            return alap_ism
        if cel == "Fogyás":
            return alap_ism.replace("8-10", "10-15").replace("8-12", "12-15")
        if cel == "Erőnövelés":
            return alap_ism.replace("8-12", "4-6").replace("10-12", "5-8")
        return alap_ism

    def AE_osszterheles(self, terv):
        ossz = 0
        for nap in terv.values():
            for g in nap:
                s = g.ismetles
                szamok = []
                for resz in s.replace("x", " ").replace("mp", "").split():
                    if resz.isdigit():
                        szamok.append(int(resz))
                if len(szamok) >= 2:
                    ossz += szamok[0] * szamok[1]
        return ossz

    def szint_kulcs(self):
        if self.szint_var.get() == "Kezdő":
            return "beginner"
        if self.szint_var.get() == "Középhaladó":
            return "intermediate"
        return "advanced"

    def hely_kulcs(self):
        if self.hely_var.get() == "Konditerem":
            return "gym"
        if self.hely_var.get() == "Otthon":
            return "home"
        return "bodyweight"

    def split_for_days(self, napok):
        if napok == 2:
            return {1: ["fullbody"], 2: ["fullbody"]}
        if napok == 3:
            return {1: ["fullbody"], 2: ["push", "legs"], 3: ["pull", "core"]}
        if napok == 4:
            return {1: ["upper"], 2: ["lower"], 3: ["upper"], 4: ["lower"]}
        if napok == 5:
            return {1: ["chest", "core"], 2: ["back"], 3: ["legs"], 4: ["shoulders", "core"], 5: ["arms"]}
        return {1: ["push"], 2: ["pull"], 3: ["legs"], 4: ["push"], 5: ["pull"], 6: ["legs"]}

    def szuro(self, izom, hely, szint):
        eredmeny = []
        for g in GYAKORLATOK_AE:
            if izom != "fullbody" and g.izom != izom:
                continue
            if hely == "bodyweight" and g.tipus != "bodyweight":
                continue
            if szint == "beginner" and g.szint == "advanced":
                continue
            eredmeny.append(g)
        return eredmeny

    def nap_terv(self, cel, hely, szint, celcsoportok):
        terv = []
        csoport_map = {
            "push": ["chest", "shoulders", "arms"],
            "pull": ["back", "arms"],
            "legs": ["legs", "core"],
            "upper": ["chest", "back", "shoulders", "arms"],
            "lower": ["legs", "core"]
        }
        if "fullbody" in celcsoportok:
            for izom in ["chest", "back", "legs", "shoulders", "arms", "core"]:
                lista = self.szuro(izom, hely, szint)
                if lista:
                    g = random.choice(lista)
                    g = GyakorlatAE(g.nev, g.izom, g.tipus, g.szint, self.AE_valtoztat_intenzitas(cel, g.ismetles))
                    terv.append(g)
            return terv

        kibovitett = []
        for c in celcsoportok:
            if c in csoport_map:
                kibovitett.extend(csoport_map[c])
            else:
                kibovitett.append(c)
        random.shuffle(kibovitett)
        for izom in kibovitett:
            lista = self.szuro(izom, hely, szint)
            if lista:
                kivalasztott = random.sample(lista, 1)
                for g in kivalasztott:
                    g2 = GyakorlatAE(g.nev, g.izom, g.tipus, g.szint, self.AE_valtoztat_intenzitas(cel, g.ismetles))
                    if g2 not in terv:
                        terv.append(g2)
        return terv

    def general_terv(self):
        nev = self.nev_var.get().strip() or "Sportoló"
        cel = self.cel_var.get()
        napok = int(self.nap_var.get())
        hely = self.hely_kulcs()
        szint = self.szint_kulcs()
        split = self.split_for_days(napok)
        teljes_terv = {}
        for nap, csoportok in split.items():
            teljes_terv[nap] = self.nap_terv(cel, hely, szint, csoportok)
        ossz = self.AE_osszterheles(teljes_terv)
        return nev, cel, napok, teljes_terv, ossz

    def generate_plan_event(self):
        nev, cel, napok, teljes_terv, ossz = self.general_terv()
        self.szoveg.delete("1.0", "end")
        self.szoveg.insert("end", "Edzéstervező - AE\n")
        self.szoveg.insert("end", "Név: " + nev + "\n")
        self.szoveg.insert("end", "Cél: " + cel + "\n")
        self.szoveg.insert("end", "Heti napok: " + str(napok) + "\n\n")
        for nap in sorted(teljes_terv.keys()):
            self.szoveg.insert("end", str(nap) + ". nap:\n")
            if not teljes_terv[nap]:
                self.szoveg.insert("end", "Nincs gyakorlat.\n\n")
            else:
                for g in teljes_terv[nap]:
                    self.szoveg.insert("end", "- " + g.nev + " (" + g.izom + ") " + g.ismetles + "\n")
                self.szoveg.insert("end", "\n")
        self.szoveg.insert("end", "Becsült heti össz ismétlésszám: " + str(ossz) + "\n")
        messagebox.showinfo("Kész", "Az edzésterv elkészült.")

    def save_plan_event(self):
        tartalom = self.szoveg.get("1.0", "end").strip()
        if not tartalom:
            messagebox.showwarning("Hiba", "Előbb generálj tervet.")
            return
        filename = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Szöveg fájl", "*.txt")])
        if not filename:
            return
        with open(filename, "w", encoding="utf-8") as f:
            f.write(tartalom)
        messagebox.showinfo("Mentve", "Az edzésterv mentve lett.")
