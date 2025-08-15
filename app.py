
import tkinter as tk
from tkinter import ttk, messagebox
from clips import Environment

SYMPTOMS = [
    ("Hojas amarillas", "yellow_leaves"),
    ("Hojas caídas/marchitas", "wilting"),
    ("Manchas en hojas", "spots"),
    ("Se ven plagas", "pests_seen"),
    ("Bordes quemados", "leaf_burn"),
    ("Crecimiento estirado (etiolado)", "leggy_growth"),
    ("Primero amarillean hojas viejas", "older_leaves_first"),
]

class PlantExpertGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Experto: Diagnóstico Básico de Plantas")
        self.symptom_vars = {}
        self.context_soil = tk.StringVar(value="moist")
        self.context_humidity = tk.StringVar(value="normal")
        self.context_sunlight = tk.StringVar(value="normal")

        self._build_ui()

    def _build_ui(self):
        frm = ttk.Frame(self.root, padding=12)
        frm.grid(row=0, column=0, sticky="nsew")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        ttk.Label(frm, text="Seleccione síntomas observados").grid(row=0, column=0, sticky="w")
        sym_frame = ttk.Frame(frm)
        sym_frame.grid(row=1, column=0, sticky="w")
        for i, (label, key) in enumerate(SYMPTOMS):
            var = tk.BooleanVar(value=False)
            chk = ttk.Checkbutton(sym_frame, text=label, variable=var)
            chk.grid(row=i//2, column=i%2, sticky="w", padx=4, pady=2)
            self.symptom_vars[key] = var

        ctx = ttk.LabelFrame(frm, text="Contexto")
        ctx.grid(row=2, column=0, sticky="ew", pady=(10,4))
        # Soil
        ttk.Label(ctx, text="Suelo:").grid(row=0, column=0, sticky="w")
        for j, (txt, val) in enumerate([("Seco", "dry"), ("Húmedo", "moist"), ("Encharcado", "wet")]):
            ttk.Radiobutton(ctx, text=txt, variable=self.context_soil, value=val).grid(row=0, column=j+1, padx=4)
        # Humidity
        ttk.Label(ctx, text="Humedad ambiental:").grid(row=1, column=0, sticky="w")
        for j, (txt, val) in enumerate([("Baja", "low"), ("Normal", "normal"), ("Alta", "high")]):
            ttk.Radiobutton(ctx, text=txt, variable=self.context_humidity, value=val).grid(row=1, column=j+1, padx=4)
        # Sunlight
        ttk.Label(ctx, text="Luz solar:").grid(row=2, column=0, sticky="w")
        for j, (txt, val) in enumerate([("Baja", "low"), ("Normal", "normal"), ("Alta", "high")]):
            ttk.Radiobutton(ctx, text=txt, variable=self.context_sunlight, value=val).grid(row=2, column=j+1, padx=4)

        btn = ttk.Button(frm, text="Diagnosticar", command=self.run_expert_system)
        btn.grid(row=3, column=0, pady=10, sticky="ew")

        self.result_text = tk.Text(frm, height=8, width=80, wrap="word")
        self.result_text.grid(row=4, column=0, sticky="nsew")
        frm.rowconfigure(4, weight=1)

        ttk.Label(frm, text="© 2025 - Proyecto académico").grid(row=5, column=0, sticky="e", pady=(8,0))

    def run_expert_system(self):
        env = Environment()
        # Load rules
        try:
            env.load("expert_system.clp")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar expert_system.clp: {e}")
            return

        # Assert symptoms
        for key, var in self.symptom_vars.items():
            value = "yes" if var.get() else "no"
            env.assert_string(f'(symptom (name {key}) (value {value}))')

        # Assert context
        env.assert_string(f'(context (humidity {self.context_humidity.get()}) (sunlight {self.context_sunlight.get()}) (soil {self.context_soil.get()}))')

        env.run()

        # Collect diagnoses
        results = []
        for fact in env.facts():
            if fact.template.name == "diagnosis":
                issue = fact["issue"]
                advice = fact["advice"]
                conf = fact["confidence"]
                results.append((conf, issue, advice))

        results.sort(reverse=True, key=lambda x: x[0])

        self.result_text.delete("1.0", tk.END)
        if results:
            best = results[0]
            self.result_text.insert(tk.END, f"Diagnóstico principal: {best[1]} (confianza {best[0]}/10)\nRecomendación: {best[2]}\n\n")
            if len(results) > 1:
                self.result_text.insert(tk.END, "Posibles adicionales:\n")
                for conf, issue, advice in results[1:]:
                    self.result_text.insert(tk.END, f" - {issue} (confianza {conf}/10)\n")
        else:
            self.result_text.insert(tk.END, "No se encontraron diagnósticos.")

if __name__ == "__main__":
    root = tk.Tk()
    PlantExpertGUI(root)
    root.mainloop()
