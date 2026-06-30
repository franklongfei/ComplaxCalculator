import cmath
import json
import math
import tkinter as tk
from tkinter import ttk
from pathlib import Path


TRANSLATIONS: dict[str, dict[str, str]] = {
    "zh": {
        "menu_settings": "设置",
        "menu_language": "语言",
        "lang_zh": "中文",
        "lang_en": "英文",
        "lang_fr": "法语",
        "tab_complex": "复数计算",
        "tab_ground": "接地阻抗计算",
        "ground_sec_kz": "Kz 计算",
        "ground_sec_imp": "阻抗计算",
        "ground_btn_compute_kz": "计算 Kz",
        "ground_btn_apply_kz": "Apply 到阻抗计算",
        "ground_btn_compute_imp": "计算接地阻抗",
        "ground_type_a": "Type A: KL",
        "ground_type_b": "Type B: RE/RL XE/XL",
        "ground_preview_rect": "转换结果: Re={re}  Im={im}",
        "ground_preview_polar": "转换结果: |Z|={mag}  deg={deg}",

        "sec1_title": "1) 实部/虚部 → 幅值/相角",
        "sec2_title": "2) 幅值/相角 → 实部/虚部",
        "sec3_title": "3) 两复数运算（结果用幅值/相角）",

        "label_re": "实部 Re",
        "label_im": "虚部 Im",
        "label_mag": "幅值 |Z|",
        "label_theta": "相角 θ",
        "label_ang_rad": "相角 (rad)",
        "label_ang_deg": "相角 (deg)",
        "label_op": "运算",

        "btn_convert": "转换",
        "btn_compute": "计算",
        "btn_plot": "绘图",

        "chk_use_polar": "使用幅值/相角输入",

        "result_re": "实部 Re",
        "result_im": "虚部 Im",
        "result_mag": "幅值 |Z|",
        "result_deg": "角度 (deg)",
        "result_rad": "弧度 (rad)",

        "err_reim": "输入有误：请填写有效的 Re / Im 数值",
        "err_magtheta": "输入有误：请填写有效的 |Z| 与 θ（并选择 deg/rad）",
        "err_div0": "计算错误：除数为 0",
        "err_input_calc": "输入/计算错误：{msg}",

        "plot1_title": "矢量图：功能 1 输入",
        "plot2_title": "矢量图：功能 2 输入",
        "plot3_title": "矢量图：功能 3",

        "legend_z1": "Z1",
        "legend_z2": "Z2",
        "legend_result": "结果",
        "label_result": "结果",
    },
    "en": {
        "menu_settings": "Settings",
        "menu_language": "Language",
        "lang_zh": "Chinese",
        "lang_en": "English",
        "lang_fr": "French",
        "tab_complex": "Complex Calculator",
        "tab_ground": "Ground Impedance",
        "ground_sec_kz": "Kz Calculation",
        "ground_sec_imp": "Impedance Calculation",
        "ground_btn_compute_kz": "Compute Kz",
        "ground_btn_apply_kz": "Apply to Impedance Calc",
        "ground_btn_compute_imp": "Compute Ground Impedance",
        "ground_type_a": "Type A: KL",
        "ground_type_b": "Type B: RE/RL XE/XL",
        "ground_preview_rect": "Converted: Re={re}  Im={im}",
        "ground_preview_polar": "Converted: |Z|={mag}  deg={deg}",

        "sec1_title": "1) Re/Im → Magnitude/Angle",
        "sec2_title": "2) Magnitude/Angle → Re/Im",
        "sec3_title": "3) Complex Ops (result as mag/angle)",

        "label_re": "Real Re",
        "label_im": "Imag Im",
        "label_mag": "Magnitude |Z|",
        "label_theta": "Angle θ",
        "label_ang_rad": "Angle (rad)",
        "label_ang_deg": "Angle (deg)",
        "label_op": "Op",

        "btn_convert": "Convert",
        "btn_compute": "Compute",
        "btn_plot": "Plot",

        "chk_use_polar": "Use magnitude/angle",

        "result_re": "Real Re",
        "result_im": "Imag Im",
        "result_mag": "Magnitude |Z|",
        "result_deg": "Degrees (deg)",
        "result_rad": "Radians (rad)",

        "err_reim": "Invalid input: please enter valid Re/Im numbers",
        "err_magtheta": "Invalid input: please enter valid |Z| and θ (choose deg/rad)",
        "err_div0": "Compute error: division by zero",
        "err_input_calc": "Input/compute error: {msg}",

        "plot1_title": "Vector Plot: Function 1 Input",
        "plot2_title": "Vector Plot: Function 2 Input",
        "plot3_title": "Vector Plot: Function 3",

        "legend_z1": "Z1",
        "legend_z2": "Z2",
        "legend_result": "Result",
        "label_result": "Result",
    },
    "fr": {
        "menu_settings": "Paramètres",
        "menu_language": "Langue",
        "lang_zh": "Chinois",
        "lang_en": "Anglais",
        "lang_fr": "Français",
        "tab_complex": "Calcul complexe",
        "tab_ground": "Impedance de terre",
        "ground_sec_kz": "Calcul de Kz",
        "ground_sec_imp": "Calcul d'impedance",
        "ground_btn_compute_kz": "Calculer Kz",
        "ground_btn_apply_kz": "Appliquer au calcul d'impedance",
        "ground_btn_compute_imp": "Calculer l'impedance de terre",
        "ground_type_a": "Type A: KL",
        "ground_type_b": "Type B: RE/RL XE/XL",
        "ground_preview_rect": "Conversion : Re={re}  Im={im}",
        "ground_preview_polar": "Conversion : |Z|={mag}  deg={deg}",

        "sec1_title": "1) Re/Im → Module/Angle",
        "sec2_title": "2) Module/Angle → Re/Im",
        "sec3_title": "3) Opérations (résultat en module/angle)",

        "label_re": "Réel Re",
        "label_im": "Imag Im",
        "label_mag": "Module |Z|",
        "label_theta": "Angle θ",
        "label_ang_rad": "Angle (rad)",
        "label_ang_deg": "Angle (deg)",
        "label_op": "Op",

        "btn_convert": "Convertir",
        "btn_compute": "Calculer",
        "btn_plot": "Tracer",

        "chk_use_polar": "Utiliser module/angle",

        "result_re": "Réel Re",
        "result_im": "Imag Im",
        "result_mag": "Module |Z|",
        "result_deg": "Degrés (deg)",
        "result_rad": "Radians (rad)",

        "err_reim": "Entrée invalide : veuillez saisir des nombres Re/Im valides",
        "err_magtheta": "Entrée invalide : veuillez saisir |Z| et θ (choisir deg/rad)",
        "err_div0": "Erreur : division par zéro",
        "err_input_calc": "Erreur de saisie/calcul : {msg}",

        "plot1_title": "Vecteur : Entrée fonction 1",
        "plot2_title": "Vecteur : Entrée fonction 2",
        "plot3_title": "Vecteur : Fonction 3",

        "legend_z1": "Z1",
        "legend_z2": "Z2",
        "legend_result": "Résultat",
        "label_result": "Résultat",
    },
}


def _to_float(value: str) -> float:
    value = value.strip()
    if not value:
        raise ValueError("empty")
    # Allow comma as decimal separator if user types it (common in some locales)
    value = value.replace(",", ".")
    return float(value)


def rectangular_to_polar(real: float, imag: float) -> tuple[float, float, float]:
    z = complex(real, imag)
    magnitude = abs(z)
    phase_rad = math.atan2(imag, real)
    phase_deg = math.degrees(phase_rad)
    return magnitude, phase_rad, phase_deg


def polar_to_rectangular(magnitude: float, angle: float, unit: str) -> tuple[float, float]:
    angle_rad = angle
    if unit == "deg":
        angle_rad = math.radians(angle)
    z = cmath.rect(magnitude, angle_rad)
    return z.real, z.imag


def format_num(value: float) -> str:
    if math.isfinite(value):
        value_rounded = round(value, 3)
        if value_rounded == 0:
            value_rounded = 0.0
        return f"{value_rounded:.3f}"
    return str(value)


def format_complex(value: complex) -> str:
    sign = "+" if value.imag >= 0 else "-"
    return f"{format_num(value.real)} {sign} {format_num(abs(value.imag))}j"


def format_complex_summary(label: str, value: complex) -> str:
    magnitude, _phase_rad, phase_deg = rectangular_to_polar(value.real, value.imag)
    return f"{label}    {format_num(magnitude)}∠{format_num(phase_deg)}    Re={format_num(value.real)}    Im={format_num(value.imag)}"


def format_polar_compact(value: complex) -> str:
    magnitude, _phase_rad, phase_deg = rectangular_to_polar(value.real, value.imag)
    return f"{format_num(magnitude)}∠{format_num(phase_deg)}"


class ComplaxCalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("ComplaxCalculator")

        self._i18n_bindings: list[tuple[tk.Misc, str, str]] = []
        self.lang = "zh"
        self._load_language_pre()
        self.lang_var = tk.StringVar(value=self.lang)
        self._build_menubar()

        main = ttk.Frame(root, padding=12)
        main.grid(row=0, column=0, sticky="nsew")

        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main.columnconfigure(0, weight=1)
        main.rowconfigure(0, weight=1)

        self.notebook = ttk.Notebook(main)
        self.notebook.grid(row=0, column=0, sticky="nsew")

        self.complex_tab = ttk.Frame(self.notebook, padding=2)
        self.complex_tab.columnconfigure(0, weight=1)
        self.ground_tab = ttk.Frame(self.notebook, padding=2)
        self.ground_tab.columnconfigure(0, weight=1)

        self.notebook.add(self.complex_tab, text=self._t("tab_complex"))
        self.notebook.add(self.ground_tab, text=self._t("tab_ground"))

        self._build_rect_to_polar(self.complex_tab)
        self._build_polar_to_rect(self.complex_tab)
        self._build_operations(self.complex_tab)
        self._build_ground_impedance_section(self.ground_tab)

        self._load_state()

        self._apply_language()

        self._update_z1_input_mode()
        self._update_z2_input_mode()

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ground_impedance_section(self, parent: ttk.Frame) -> None:
        frame = ttk.Frame(parent, padding=10)
        frame.grid(row=0, column=0, sticky="nsew")
        frame.columnconfigure(0, weight=1)

        kz_frame = ttk.LabelFrame(frame, padding=10)
        self._bind_text(kz_frame, "text", "ground_sec_kz")
        kz_frame.grid(row=0, column=0, sticky="ew")
        kz_frame.columnconfigure(0, weight=1)

        self._build_ground_complex_input(kz_frame, "gi_kzcalc_z1", "Z1", 0)
        self._build_ground_complex_input(kz_frame, "gi_kzcalc_z0", "Z0", 1)

        kz_button_row = ttk.Frame(kz_frame)
        kz_button_row.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        kz_compute_btn = ttk.Button(kz_button_row, command=self._on_compute_kz)
        self._bind_text(kz_compute_btn, "text", "ground_btn_compute_kz")
        kz_compute_btn.grid(row=0, column=0, sticky="w")
        kz_apply_btn = ttk.Button(kz_button_row, command=self._on_apply_kz)
        self._bind_text(kz_apply_btn, "text", "ground_btn_apply_kz")
        kz_apply_btn.grid(row=0, column=1, sticky="w", padx=(8, 0))

        parts_table = ttk.Frame(kz_frame)
        parts_table.grid(row=3, column=0, sticky="ew", pady=(8, 0))
        parts_table.columnconfigure(1, weight=1)

        self.gi_kz_polar_var = tk.StringVar(value="-")
        self.gi_re_rl_ratio_var = tk.StringVar(value="-")
        self.gi_xe_xl_ratio_var = tk.StringVar(value="-")

        ttk.Label(parts_table, text="Kz", foreground="#007700", width=10, anchor="w").grid(row=0, column=0, sticky="w")
        ttk.Label(parts_table, textvariable=self.gi_kz_polar_var, foreground="#007700", anchor="w", width=18).grid(row=0, column=1, sticky="w", padx=(8, 0))
        ttk.Label(parts_table, text="RE / RL", width=10, anchor="w").grid(row=1, column=0, sticky="w", pady=(2, 0))
        ttk.Label(parts_table, textvariable=self.gi_re_rl_ratio_var, anchor="w", width=18).grid(row=1, column=1, sticky="w", padx=(8, 0), pady=(2, 0))
        ttk.Label(parts_table, text="XE / XL", width=10, anchor="w").grid(row=2, column=0, sticky="w", pady=(2, 0))
        ttk.Label(parts_table, textvariable=self.gi_xe_xl_ratio_var, anchor="w", width=18).grid(row=2, column=1, sticky="w", padx=(8, 0), pady=(2, 0))

        self.gi_kz_err_var = tk.StringVar(value="")
        ttk.Label(kz_frame, textvariable=self.gi_kz_err_var, foreground="#a00").grid(row=4, column=0, sticky="w", pady=(6, 0))

        imp_frame = ttk.LabelFrame(frame, padding=10)
        self._bind_text(imp_frame, "text", "ground_sec_imp")
        imp_frame.grid(row=1, column=0, sticky="ew", pady=(12, 0))
        imp_frame.columnconfigure(0, weight=1)

        self._build_ground_complex_input(imp_frame, "gi_imp_kz", "Kz", 0)
        self._build_ground_complex_input(imp_frame, "gi_imp_u", "U", 1)
        self._build_ground_complex_input(imp_frame, "gi_imp_i", "I", 2)

        imp_button_row = ttk.Frame(imp_frame)
        imp_button_row.grid(row=3, column=0, sticky="ew", pady=(10, 0))
        imp_compute_btn = ttk.Button(imp_button_row, command=self._on_compute_ground_impedance)
        self._bind_text(imp_compute_btn, "text", "ground_btn_compute_imp")
        imp_compute_btn.grid(row=0, column=0, sticky="w")

        result_imp_frame = ttk.Frame(imp_frame)
        result_imp_frame.grid(row=4, column=0, sticky="ew", pady=(6, 0))
        result_imp_frame.columnconfigure(1, weight=1)
        result_imp_frame.columnconfigure(2, weight=1)
        result_imp_frame.columnconfigure(3, weight=1)

        self.gi_imp_type_a_polar_var = tk.StringVar(value="-")
        self.gi_imp_type_a_re_var = tk.StringVar(value="-")
        self.gi_imp_type_a_im_var = tk.StringVar(value="-")
        self.gi_imp_type_b_polar_var = tk.StringVar(value="-")
        self.gi_imp_type_b_re_var = tk.StringVar(value="-")
        self.gi_imp_type_b_im_var = tk.StringVar(value="-")
        self.gi_imp_err_var = tk.StringVar(value="")

        type_a_label = ttk.Label(result_imp_frame, foreground="#007700", width=22, anchor="w")
        self._bind_text(type_a_label, "text", "ground_type_a")
        type_a_label.grid(row=0, column=0, sticky="w")
        ttk.Label(result_imp_frame, textvariable=self.gi_imp_type_a_polar_var, foreground="#007700", width=18, anchor="w").grid(row=0, column=1, sticky="w")
        ttk.Label(result_imp_frame, textvariable=self.gi_imp_type_a_re_var, foreground="#007700", width=14, anchor="w").grid(row=0, column=2, sticky="w")
        ttk.Label(result_imp_frame, textvariable=self.gi_imp_type_a_im_var, foreground="#007700", width=14, anchor="w").grid(row=0, column=3, sticky="w")

        type_b_label = ttk.Label(result_imp_frame, width=22, anchor="w")
        self._bind_text(type_b_label, "text", "ground_type_b")
        type_b_label.grid(row=1, column=0, sticky="w", pady=(2, 0))
        ttk.Label(result_imp_frame, textvariable=self.gi_imp_type_b_polar_var, width=18, anchor="w").grid(row=1, column=1, sticky="w", pady=(2, 0))
        ttk.Label(result_imp_frame, textvariable=self.gi_imp_type_b_re_var, width=14, anchor="w").grid(row=1, column=2, sticky="w", pady=(2, 0))
        ttk.Label(result_imp_frame, textvariable=self.gi_imp_type_b_im_var, width=14, anchor="w").grid(row=1, column=3, sticky="w", pady=(2, 0))

        ttk.Label(imp_frame, textvariable=self.gi_imp_err_var, foreground="#a00").grid(row=5, column=0, sticky="w", pady=(2, 0))

        self.gi_kz_computed: complex | None = None
        self.gi_last_type_a: complex | None = None
        self.gi_last_type_b: complex | None = None
        self.gi_imp_result_frame = result_imp_frame

    def _build_ground_complex_input(self, parent: ttk.Frame, prefix: str, title: str, row: int) -> None:
        block = ttk.LabelFrame(parent, text=title, padding=10)
        block.grid(row=row, column=0, sticky="ew", pady=(8 if row else 0, 0))
        block.columnconfigure(0, weight=1)

        use_polar = tk.BooleanVar(value=False)
        setattr(self, f"{prefix}_use_polar", use_polar)
        setattr(self, f"{prefix}_prev_use_polar", bool(use_polar.get()))
        use_polar_chk = ttk.Checkbutton(
            block,
            variable=use_polar,
            command=lambda p=prefix: self._update_ground_input_mode(p),
        )
        self._bind_text(use_polar_chk, "text", "chk_use_polar")
        use_polar_chk.grid(row=0, column=0, sticky="w")

        rect_frame = ttk.Frame(block)
        rect_frame.grid(row=1, column=0, sticky="ew", pady=(6, 0))
        rect_frame.columnconfigure(1, weight=1)
        rect_frame.columnconfigure(3, weight=1)
        setattr(self, f"{prefix}_rect_frame", rect_frame)

        re_var = tk.StringVar()
        im_var = tk.StringVar()
        setattr(self, f"{prefix}_re_var", re_var)
        setattr(self, f"{prefix}_im_var", im_var)

        rect_re_label = ttk.Label(rect_frame)
        self._bind_text(rect_re_label, "text", "label_re")
        rect_re_label.grid(row=0, column=0, sticky="w")
        ttk.Entry(rect_frame, textvariable=re_var, width=16).grid(row=0, column=1, sticky="ew", padx=(6, 12))
        rect_im_label = ttk.Label(rect_frame)
        self._bind_text(rect_im_label, "text", "label_im")
        rect_im_label.grid(row=0, column=2, sticky="w")
        ttk.Entry(rect_frame, textvariable=im_var, width=16).grid(row=0, column=3, sticky="ew", padx=(6, 0))

        polar_frame = ttk.Frame(block)
        polar_frame.grid(row=1, column=0, sticky="ew", pady=(6, 0))
        polar_frame.columnconfigure(1, weight=1)
        polar_frame.columnconfigure(3, weight=1)
        setattr(self, f"{prefix}_polar_frame", polar_frame)

        mag_var = tk.StringVar()
        ang_var = tk.StringVar()
        ang_unit = tk.StringVar(value="deg")
        setattr(self, f"{prefix}_mag_var", mag_var)
        setattr(self, f"{prefix}_ang_var", ang_var)
        setattr(self, f"{prefix}_ang_unit", ang_unit)
        setattr(self, f"{prefix}_prev_ang_unit", ang_unit.get())

        polar_mag_label = ttk.Label(polar_frame)
        self._bind_text(polar_mag_label, "text", "label_mag")
        polar_mag_label.grid(row=0, column=0, sticky="w")
        ttk.Entry(polar_frame, textvariable=mag_var, width=16).grid(row=0, column=1, sticky="ew", padx=(6, 12))
        polar_theta_label = ttk.Label(polar_frame)
        self._bind_text(polar_theta_label, "text", "label_theta")
        polar_theta_label.grid(row=0, column=2, sticky="w")
        ttk.Entry(polar_frame, textvariable=ang_var, width=16).grid(row=0, column=3, sticky="ew", padx=(6, 12))
        unit_frame = ttk.Frame(polar_frame)
        unit_frame.grid(row=0, column=4, sticky="w")
        ttk.Radiobutton(
            unit_frame,
            text="deg",
            variable=ang_unit,
            value="deg",
            command=lambda p=prefix: self._on_ground_angle_unit_change(p),
        ).grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(
            unit_frame,
            text="rad",
            variable=ang_unit,
            value="rad",
            command=lambda p=prefix: self._on_ground_angle_unit_change(p),
        ).grid(row=0, column=1, sticky="w", padx=(8, 0))

        preview_var = tk.StringVar(value="转换结果: -")
        setattr(self, f"{prefix}_preview_var", preview_var)
        ttk.Label(block, textvariable=preview_var).grid(row=2, column=0, sticky="w", pady=(6, 0))

        for var in (use_polar, re_var, im_var, mag_var, ang_var, ang_unit):
            var.trace_add("write", lambda *_args, p=prefix: self._refresh_ground_input_preview(p))

        self._update_ground_input_mode(prefix)
        self._refresh_ground_input_preview(prefix)

    def _update_ground_input_mode(self, prefix: str) -> None:
        previous_use_polar = bool(getattr(self, f"{prefix}_prev_use_polar"))
        use_polar = bool(getattr(self, f"{prefix}_use_polar").get())
        try:
            value = self._get_ground_input_value_for_mode(prefix, previous_use_polar)
            self._set_ground_input_value(prefix, value)
        except Exception:
            pass

        rect_frame = getattr(self, f"{prefix}_rect_frame")
        polar_frame = getattr(self, f"{prefix}_polar_frame")
        if use_polar:
            rect_frame.grid_remove()
            polar_frame.grid()
        else:
            polar_frame.grid_remove()
            rect_frame.grid()
        setattr(self, f"{prefix}_prev_use_polar", use_polar)
        self._refresh_ground_input_preview(prefix)

    def _on_ground_angle_unit_change(self, prefix: str) -> None:
        previous_unit = str(getattr(self, f"{prefix}_prev_ang_unit"))
        current_unit = getattr(self, f"{prefix}_ang_unit").get()
        if previous_unit == current_unit:
            return
        if bool(getattr(self, f"{prefix}_use_polar").get()):
            try:
                value = self._get_ground_input_value_for_mode(prefix, True, unit_override=previous_unit)
                self._set_ground_input_value(prefix, value)
            except Exception:
                pass
        setattr(self, f"{prefix}_prev_ang_unit", current_unit)
        self._refresh_ground_input_preview(prefix)

    def _get_ground_input_value_for_mode(self, prefix: str, use_polar: bool, unit_override: str | None = None) -> complex:
        if use_polar:
            magnitude = _to_float(getattr(self, f"{prefix}_mag_var").get())
            angle = _to_float(getattr(self, f"{prefix}_ang_var").get())
            unit = unit_override or getattr(self, f"{prefix}_ang_unit").get()
            real, imag = polar_to_rectangular(magnitude, angle, unit)
            return complex(real, imag)
        return complex(
            _to_float(getattr(self, f"{prefix}_re_var").get()),
            _to_float(getattr(self, f"{prefix}_im_var").get()),
        )

    def _get_ground_input_value(self, prefix: str) -> complex:
        return self._get_ground_input_value_for_mode(prefix, bool(getattr(self, f"{prefix}_use_polar").get()))

    def _set_ground_input_value(self, prefix: str, value: complex) -> None:
        getattr(self, f"{prefix}_re_var").set(format_num(value.real))
        getattr(self, f"{prefix}_im_var").set(format_num(value.imag))
        magnitude, phase_rad, phase_deg = rectangular_to_polar(value.real, value.imag)
        getattr(self, f"{prefix}_mag_var").set(format_num(magnitude))
        unit = getattr(self, f"{prefix}_ang_unit").get()
        getattr(self, f"{prefix}_ang_var").set(format_num(phase_deg if unit == "deg" else phase_rad))

    def _refresh_ground_input_preview(self, prefix: str) -> None:
        preview_var = getattr(self, f"{prefix}_preview_var")
        try:
            value = self._get_ground_input_value(prefix)
            magnitude, phase_rad, phase_deg = rectangular_to_polar(value.real, value.imag)
            if bool(getattr(self, f"{prefix}_use_polar").get()):
                preview_var.set(self._t("ground_preview_rect", re=format_num(value.real), im=format_num(value.imag)))
            else:
                preview_var.set(self._t("ground_preview_polar", mag=format_num(magnitude), deg=format_num(phase_deg)))
        except Exception:
            preview_var.set("转换结果: -")

    def _clear_ground_result_rows(self) -> None:
        self.gi_kz_polar_var.set("-")
        self.gi_re_rl_ratio_var.set("-")
        self.gi_xe_xl_ratio_var.set("-")

    def _set_impedance_result_row(self, row_type: str, value: complex) -> None:
        getattr(self, f"gi_imp_{row_type}_polar_var").set(format_polar_compact(value))
        getattr(self, f"gi_imp_{row_type}_re_var").set(format_num(value.real))
        getattr(self, f"gi_imp_{row_type}_im_var").set(format_num(value.imag))

    def _clear_impedance_result_rows(self) -> None:
        for row_type in ("type_a", "type_b"):
            getattr(self, f"gi_imp_{row_type}_polar_var").set("-")
            getattr(self, f"gi_imp_{row_type}_re_var").set("-")
            getattr(self, f"gi_imp_{row_type}_im_var").set("-")

    def _serialize_ground_input(self, prefix: str) -> dict[str, object]:
        return {
            "use_polar": bool(getattr(self, f"{prefix}_use_polar").get()),
            "re": getattr(self, f"{prefix}_re_var").get(),
            "im": getattr(self, f"{prefix}_im_var").get(),
            "mag": getattr(self, f"{prefix}_mag_var").get(),
            "ang": getattr(self, f"{prefix}_ang_var").get(),
            "unit": getattr(self, f"{prefix}_ang_unit").get(),
        }

    def _restore_ground_input(self, prefix: str, data: dict[str, object]) -> None:
        getattr(self, f"{prefix}_use_polar").set(bool(data.get("use_polar", False)))
        getattr(self, f"{prefix}_re_var").set(str(data.get("re", "")))
        getattr(self, f"{prefix}_im_var").set(str(data.get("im", "")))
        getattr(self, f"{prefix}_mag_var").set(str(data.get("mag", "")))
        getattr(self, f"{prefix}_ang_var").set(str(data.get("ang", "")))
        unit = data.get("unit")
        if unit in {"deg", "rad"}:
            getattr(self, f"{prefix}_ang_unit").set(str(unit))
        setattr(self, f"{prefix}_prev_use_polar", bool(getattr(self, f"{prefix}_use_polar").get()))
        setattr(self, f"{prefix}_prev_ang_unit", getattr(self, f"{prefix}_ang_unit").get())
        self._update_ground_input_mode(prefix)

    def _on_compute_kz(self) -> None:
        self.gi_kz_err_var.set("")
        try:
            z0 = self._get_ground_input_value("gi_kzcalc_z0")
            z1 = self._get_ground_input_value("gi_kzcalc_z1")
            ze = z0 - z1
            zl = 3 * z1
            if abs(z1) < 1e-12:
                raise ZeroDivisionError("Z1 为 0，无法计算 Kz")
            kz = (z0 - z1) / (3 * z1)
            self.gi_kz_computed = kz
            self.gi_kz_polar_var.set(format_polar_compact(kz))
            if abs(zl.real) < 1e-12:
                self.gi_re_rl_ratio_var.set("-")
            else:
                self.gi_re_rl_ratio_var.set(format_num(ze.real / zl.real))

            if abs(zl.imag) < 1e-12:
                self.gi_xe_xl_ratio_var.set("-")
            else:
                self.gi_xe_xl_ratio_var.set(format_num(ze.imag / zl.imag))
        except ZeroDivisionError as exc:
            self.gi_kz_computed = None
            self._clear_ground_result_rows()
            self.gi_kz_err_var.set(f"错误: {exc}")
        except Exception as exc:
            self.gi_kz_computed = None
            self._clear_ground_result_rows()
            self.gi_kz_err_var.set(f"输入/计算错误: {exc}")

    def _on_apply_kz(self) -> None:
        self.gi_kz_err_var.set("")
        if self.gi_kz_computed is None:
            self._on_compute_kz()
        if self.gi_kz_computed is None:
            return
        self._set_ground_input_value("gi_imp_kz", self.gi_kz_computed)

    def _on_compute_ground_impedance(self) -> None:
        self.gi_imp_err_var.set("")
        try:
            z0 = self._get_ground_input_value("gi_kzcalc_z0")
            z1 = self._get_ground_input_value("gi_kzcalc_z1")
            ze = z0 - z1
            zl = 3 * z1
            if abs(zl.real) < 1e-12:
                raise ZeroDivisionError("ZL.real 为 0，无法计算 Kr")
            if abs(zl.imag) < 1e-12:
                raise ZeroDivisionError("ZL.imag 为 0，无法计算 Kx")

            kr = ze.real / zl.real
            kx = ze.imag / zl.imag

            kz = self._get_ground_input_value("gi_imp_kz")
            u = self._get_ground_input_value("gi_imp_u")
            i = self._get_ground_input_value("gi_imp_i")
            if abs(i) < 1e-12:
                raise ZeroDivisionError("I 为 0")

            vpg_over_ipg = u / i
            if abs(1 + kr) < 1e-12:
                raise ZeroDivisionError("1 + Kr 为 0")
            if abs(1 + kx) < 1e-12:
                raise ZeroDivisionError("1 + Kx 为 0")

            rl = vpg_over_ipg.real / (1 + kr)
            xl = vpg_over_ipg.imag / (1 + kx)

            denominator = i * (1 + kz)
            if abs(denominator) < 1e-12:
                raise ZeroDivisionError("I * (1 + Kz) 为 0")
            zg = u / denominator
            type_b = complex(rl, xl)
            self.gi_last_type_a = zg
            self.gi_last_type_b = type_b
            self._set_impedance_result_row("type_a", zg)
            self._set_impedance_result_row("type_b", type_b)
        except ZeroDivisionError as exc:
            self.gi_last_type_a = None
            self.gi_last_type_b = None
            self._clear_impedance_result_rows()
            self.gi_imp_err_var.set(f"错误: {exc}")
        except Exception as exc:
            self.gi_last_type_a = None
            self.gi_last_type_b = None
            self._clear_impedance_result_rows()
            self.gi_imp_err_var.set(f"输入/计算错误: {exc}")

    def _state_path(self) -> Path:
        return Path(__file__).with_name("last_state.json")

    def _read_state_file(self) -> dict:
        path = self._state_path()
        if not path.exists():
            return {}
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def _load_language_pre(self) -> None:
        state = self._read_state_file()
        lang = state.get("lang")
        if lang in TRANSLATIONS:
            self.lang = lang

    def _build_menubar(self) -> None:
        menubar = tk.Menu(self.root)
        settings = tk.Menu(menubar, tearoff=False)
        menubar.add_cascade(label=self._menu_label_with_english("menu_settings"), menu=settings)

        lang_menu = tk.Menu(settings, tearoff=False)
        settings.add_cascade(label=self._menu_label_with_english("menu_language"), menu=lang_menu)

        def set_lang(value: str) -> None:
            self._set_language(value)

        # Keep option labels fixed across UI languages
        lang_menu.add_radiobutton(label="中文", variable=self.lang_var, value="zh", command=lambda: set_lang("zh"))
        lang_menu.add_radiobutton(label="English", variable=self.lang_var, value="en", command=lambda: set_lang("en"))
        lang_menu.add_radiobutton(label="Français", variable=self.lang_var, value="fr", command=lambda: set_lang("fr"))

        self.root.config(menu=menubar)

    def _menu_label_with_english(self, key: str) -> str:
        localized = self._t(key)
        if self.lang == "en":
            return localized
        english = TRANSLATIONS.get("en", {}).get(key)
        if not english or english == localized:
            return localized
        return f"{localized} ({english})"

    def _set_language(self, lang: str) -> None:
        if lang not in TRANSLATIONS:
            return
        self.lang = lang
        self.lang_var.set(lang)
        self._build_menubar()
        self._apply_language()
        self._save_state()

    def _t(self, key: str, **kwargs: object) -> str:
        text = TRANSLATIONS.get(self.lang, {}).get(key)
        if text is None:
            text = TRANSLATIONS.get("zh", {}).get(key, key)
        try:
            return text.format(**kwargs)
        except Exception:
            return text

    def _bind_text(self, widget: tk.Misc, option: str, key: str) -> None:
        self._i18n_bindings.append((widget, option, key))
        try:
            widget.configure(**{option: self._t(key)})
        except Exception:
            pass

    def _apply_language(self) -> None:
        for widget, option, key in self._i18n_bindings:
            try:
                widget.configure(**{option: self._t(key)})
            except Exception:
                continue
        if hasattr(self, "notebook"):
            self.notebook.tab(self.complex_tab, text=self._t("tab_complex"))
            self.notebook.tab(self.ground_tab, text=self._t("tab_ground"))
        for prefix in ("gi_kzcalc_z1", "gi_kzcalc_z0", "gi_imp_kz", "gi_imp_u", "gi_imp_i"):
            if hasattr(self, f"{prefix}_preview_var"):
                self._refresh_ground_input_preview(prefix)
        if hasattr(self, "gi_last_type_a") and self.gi_last_type_a is not None:
            self._set_impedance_result_row("type_a", self.gi_last_type_a)
        if hasattr(self, "gi_last_type_b") and self.gi_last_type_b is not None:
            self._set_impedance_result_row("type_b", self.gi_last_type_b)

    def _on_close(self) -> None:
        self._save_state()
        self.root.destroy()

    def _save_state(self) -> None:
        try:
            state = {
                "v": 1,
                "lang": self.lang,
                "rect_to_polar": {
                    "re": self.re1_var.get(),
                    "im": self.im1_var.get(),
                },
                "polar_to_rect": {
                    "mag": self.mag2_var.get(),
                    "ang": self.ang2_var.get(),
                    "unit": self.ang2_unit.get(),
                },
                "ops": {
                    "op": self.op_var.get(),
                    "z1_use_polar": bool(self.z1_use_polar.get()),
                    "z1_re": self.z1_re_var.get(),
                    "z1_im": self.z1_im_var.get(),
                    "z1_mag": self.z1_mag_var.get(),
                    "z1_ang": self.z1_ang_var.get(),
                    "z1_unit": self.z1_ang_unit.get(),
                    "z2_use_polar": bool(self.z2_use_polar.get()),
                    "z2_re": self.z2_re_var.get(),
                    "z2_im": self.z2_im_var.get(),
                    "z2_mag": self.z2_mag_var.get(),
                    "z2_ang": self.z2_ang_var.get(),
                    "z2_unit": self.z2_ang_unit.get(),
                },
                "ground": {
                    "kzcalc_z0": self._serialize_ground_input("gi_kzcalc_z0"),
                    "kzcalc_z1": self._serialize_ground_input("gi_kzcalc_z1"),
                    "imp_kz": self._serialize_ground_input("gi_imp_kz"),
                    "imp_u": self._serialize_ground_input("gi_imp_u"),
                    "imp_i": self._serialize_ground_input("gi_imp_i"),
                },
            }
            self._state_path().write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            # Best-effort persistence; ignore errors
            pass

    def _load_state(self) -> None:
        try:
            state = self._read_state_file()

            rtp = state.get("rect_to_polar", {})
            if isinstance(rtp, dict):
                if "re" in rtp:
                    self.re1_var.set(str(rtp.get("re", "")))
                if "im" in rtp:
                    self.im1_var.set(str(rtp.get("im", "")))

            ptr = state.get("polar_to_rect", {})
            if isinstance(ptr, dict):
                if "mag" in ptr:
                    self.mag2_var.set(str(ptr.get("mag", "")))
                if "ang" in ptr:
                    self.ang2_var.set(str(ptr.get("ang", "")))
                unit = ptr.get("unit")
                if unit in {"deg", "rad"}:
                    self.ang2_unit.set(unit)

            ops = state.get("ops", {})
            if isinstance(ops, dict):
                op = ops.get("op")
                if op in {"+", "-", "*", "/"}:
                    self.op_var.set(op)

                self.z1_use_polar.set(bool(ops.get("z1_use_polar", False)))
                self.z1_re_var.set(str(ops.get("z1_re", "")))
                self.z1_im_var.set(str(ops.get("z1_im", "")))
                self.z1_mag_var.set(str(ops.get("z1_mag", "")))
                self.z1_ang_var.set(str(ops.get("z1_ang", "")))
                z1_unit = ops.get("z1_unit")
                if z1_unit in {"deg", "rad"}:
                    self.z1_ang_unit.set(z1_unit)

                self.z2_use_polar.set(bool(ops.get("z2_use_polar", False)))
                self.z2_re_var.set(str(ops.get("z2_re", "")))
                self.z2_im_var.set(str(ops.get("z2_im", "")))
                self.z2_mag_var.set(str(ops.get("z2_mag", "")))
                self.z2_ang_var.set(str(ops.get("z2_ang", "")))
                z2_unit = ops.get("z2_unit")
                if z2_unit in {"deg", "rad"}:
                    self.z2_ang_unit.set(z2_unit)

            ground = state.get("ground", {})
            if isinstance(ground, dict):
                kzcalc_z0 = ground.get("kzcalc_z0")
                if isinstance(kzcalc_z0, dict):
                    self._restore_ground_input("gi_kzcalc_z0", kzcalc_z0)

                kzcalc_z1 = ground.get("kzcalc_z1")
                if isinstance(kzcalc_z1, dict):
                    self._restore_ground_input("gi_kzcalc_z1", kzcalc_z1)

                imp_kz = ground.get("imp_kz")
                if isinstance(imp_kz, dict):
                    self._restore_ground_input("gi_imp_kz", imp_kz)

                imp_u = ground.get("imp_u")
                if isinstance(imp_u, dict):
                    self._restore_ground_input("gi_imp_u", imp_u)

                imp_i = ground.get("imp_i")
                if isinstance(imp_i, dict):
                    self._restore_ground_input("gi_imp_i", imp_i)
        except Exception:
            # Ignore malformed state file
            pass

    def _open_vector_window(self, title: str, z: complex) -> None:
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("520x420")

        container = ttk.Frame(win, padding=10)
        container.grid(row=0, column=0, sticky="nsew")
        win.columnconfigure(0, weight=1)
        win.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)
        container.rowconfigure(1, weight=1)

        magnitude = abs(z)
        phase_rad = math.atan2(z.imag, z.real)
        phase_deg = math.degrees(phase_rad)

        info = ttk.Label(
            container,
            text=(
                f"Re={format_num(z.real)}  Im={format_num(z.imag)}    "
                f"|Z|={format_num(magnitude)}    deg={format_num(phase_deg)}  rad={format_num(phase_rad)}"
            ),
        )
        info.grid(row=0, column=0, sticky="w")

        canvas = tk.Canvas(container, background="white", highlightthickness=1)
        canvas.grid(row=1, column=0, sticky="nsew", pady=(10, 0))

        def draw() -> None:
            canvas.delete("all")
            w = max(int(canvas.winfo_width()), 1)
            h = max(int(canvas.winfo_height()), 1)
            cx = w / 2
            cy = h / 2

            canvas.create_line(0, cy, w, cy)
            canvas.create_line(cx, 0, cx, h)

            x = float(z.real)
            y = float(z.imag)
            max_abs = max(abs(x), abs(y), 1e-9)
            padding = 28
            scale = (min(w, h) / 2 - padding) / max_abs

            x2 = cx + x * scale
            y2 = cy - y * scale

            canvas.create_line(cx, cy, x2, y2, width=2, arrow=tk.LAST)
            canvas.create_oval(x2 - 3, y2 - 3, x2 + 3, y2 + 3)
            canvas.create_text(x2 + 8, y2 + 8, text=f"({format_num(x)}, {format_num(y)})", anchor="nw")

        canvas.bind("<Configure>", lambda _e: draw())
        draw()

    def _open_operation_vector_window(self, title: str, z1: complex, z2: complex, op: str, z: complex) -> None:
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("640x460")

        container = ttk.Frame(win, padding=10)
        container.grid(row=0, column=0, sticky="nsew")
        win.columnconfigure(0, weight=1)
        win.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)
        container.rowconfigure(1, weight=1)

        magnitude = abs(z)
        phase_rad = math.atan2(z.imag, z.real)
        phase_deg = math.degrees(phase_rad)

        info = ttk.Label(
            container,
            text=(
                f"Z1=({format_num(z1.real)}, {format_num(z1.imag)})    "
                f"Z2=({format_num(z2.real)}, {format_num(z2.imag)})    "
                f"Result=({format_num(z.real)}, {format_num(z.imag)})  |Z|={format_num(magnitude)}  "
                f"deg={format_num(phase_deg)}  rad={format_num(phase_rad)}"
            ),
        )
        info.grid(row=0, column=0, sticky="w")

        canvas = tk.Canvas(container, background="white", highlightthickness=1)
        canvas.grid(row=1, column=0, sticky="nsew", pady=(10, 0))

        def draw_axes(cx: float, cy: float, w: int, h: int) -> None:
            canvas.create_line(0, cy, w, cy)
            canvas.create_line(cx, 0, cx, h)

        def draw_vec(
            start: complex,
            end: complex,
            *,
            color: str,
            dashed: bool,
            width: int,
            dash: tuple[int, int] | None = None,
            arrowshape: tuple[int, int, int] | None = None,
        ) -> None:
            if dashed and dash is None:
                dash = (6, 4)
            if not dashed:
                dash = None
            canvas.create_line(
                start.real,
                start.imag,
                end.real,
                end.imag,
                width=width,
                fill=color,
                dash=dash,
                arrow=tk.LAST,
                arrowshape=arrowshape or (12, 15, 6),
            )

        def label_at(end: complex, text: str, color: str) -> None:
            canvas.create_text(end.real + 8, end.imag + 8, text=text, fill=color, anchor="nw")

        def to_canvas(pt: complex, cx: float, cy: float, scale: float) -> complex:
            return complex(cx + pt.real * scale, cy - pt.imag * scale)

        def draw() -> None:
            canvas.delete("all")

            w = max(int(canvas.winfo_width()), 1)
            h = max(int(canvas.winfo_height()), 1)
            cx = w / 2
            cy = h / 2

            # Determine all points we need to fit
            points: list[complex] = [0 + 0j, z1, z2, z]

            if op == "+":
                points.extend([z1 + z2])
            elif op == "-":
                points.extend([z1 - z2])

            max_abs = 1e-9
            for p in points:
                max_abs = max(max_abs, abs(p.real), abs(p.imag))

            padding = 32
            scale = (min(w, h) / 2 - padding) / max_abs

            draw_axes(cx, cy, w, h)

            origin = to_canvas(0 + 0j, cx, cy, scale)
            z1_end = to_canvas(z1, cx, cy, scale)
            z2_end = to_canvas(z2, cx, cy, scale)
            res_end = to_canvas(z, cx, cy, scale)

            # 1) Always draw Z1 and Z2 (dashed)
            draw_vec(origin, z1_end, color="black", dashed=True, width=2, dash=(10, 5), arrowshape=(14, 18, 7))
            draw_vec(origin, z2_end, color="blue", dashed=True, width=2, dash=(2, 6), arrowshape=(10, 14, 6))
            label_at(z1_end, self._t("legend_z1"), "black")
            label_at(z2_end, self._t("legend_z2"), "blue")

            # 2/3) Composition for + and -
            if op == "+":
                # Z2 placed at the end of Z1
                z12_end = to_canvas(z1 + z2, cx, cy, scale)
                draw_vec(z1_end, z12_end, color="blue", dashed=True, width=2, dash=(2, 6), arrowshape=(10, 14, 6))
                draw_vec(origin, z12_end, color="red", dashed=False, width=3, arrowshape=(16, 22, 8))
                label_at(z12_end, "Z1+Z2", "red")
            elif op == "-":
                # -Z2 placed at the end of Z1
                z1_minus_z2_end = to_canvas(z1 - z2, cx, cy, scale)
                draw_vec(z1_end, z1_minus_z2_end, color="blue", dashed=True, width=2, dash=(2, 6), arrowshape=(10, 14, 6))
                draw_vec(origin, z1_minus_z2_end, color="red", dashed=False, width=3, arrowshape=(16, 22, 8))
                label_at(z1_minus_z2_end, "Z1-Z2", "red")
            else:
                # 4) * and / : draw result in red
                draw_vec(origin, res_end, color="red", dashed=False, width=3, arrowshape=(16, 22, 8))
                label_at(res_end, self._t("label_result"), "red")

            # Legend
            legend_x = 14
            legend_y = 14
            canvas.create_rectangle(legend_x, legend_y, legend_x + 170, legend_y + 70, outline="gray")
            canvas.create_line(legend_x + 10, legend_y + 18, legend_x + 60, legend_y + 18, fill="black", width=2, dash=(10, 5), arrow=tk.LAST, arrowshape=(14, 18, 7))
            canvas.create_text(legend_x + 70, legend_y + 18, text=self._t("legend_z1"), anchor="w", fill="black")
            canvas.create_line(legend_x + 10, legend_y + 38, legend_x + 60, legend_y + 38, fill="blue", width=2, dash=(2, 6), arrow=tk.LAST, arrowshape=(10, 14, 6))
            canvas.create_text(legend_x + 70, legend_y + 38, text=self._t("legend_z2"), anchor="w", fill="blue")
            canvas.create_line(legend_x + 10, legend_y + 58, legend_x + 60, legend_y + 58, fill="red", width=3, arrow=tk.LAST, arrowshape=(16, 22, 8))
            canvas.create_text(legend_x + 70, legend_y + 58, text=self._t("legend_result"), anchor="w", fill="red")

        canvas.bind("<Configure>", lambda _e: draw())
        draw()

    def _build_rect_to_polar(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, padding=10)
        self._bind_text(frame, "text", "sec1_title")
        frame.grid(row=0, column=0, sticky="ew")
        frame.columnconfigure(1, weight=1)
        frame.columnconfigure(3, weight=1)

        self.re1_var = tk.StringVar()
        self.im1_var = tk.StringVar()

        lbl_re = ttk.Label(frame)
        self._bind_text(lbl_re, "text", "label_re")
        lbl_re.grid(row=0, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.re1_var, width=18).grid(row=0, column=1, sticky="ew", padx=(6, 12))

        lbl_im = ttk.Label(frame)
        self._bind_text(lbl_im, "text", "label_im")
        lbl_im.grid(row=0, column=2, sticky="w")
        ttk.Entry(frame, textvariable=self.im1_var, width=18).grid(row=0, column=3, sticky="ew", padx=(6, 0))

        btn = ttk.Button(frame, command=self._on_rect_to_polar)
        self._bind_text(btn, "text", "btn_convert")
        btn.grid(row=0, column=4, padx=(12, 0))

        plot_btn = ttk.Button(frame, command=self._on_plot_from_rect_to_polar)
        self._bind_text(plot_btn, "text", "btn_plot")
        plot_btn.grid(row=0, column=5, padx=(8, 0))

        self.mag1_out = tk.StringVar(value="-")
        self.ang1_rad_out = tk.StringVar(value="-")
        self.ang1_deg_out = tk.StringVar(value="-")

        lbl_mag = ttk.Label(frame)
        self._bind_text(lbl_mag, "text", "label_mag")
        lbl_mag.grid(row=1, column=0, sticky="w", pady=(10, 0))
        ttk.Label(frame, textvariable=self.mag1_out).grid(row=1, column=1, sticky="w", pady=(10, 0))

        lbl_rad = ttk.Label(frame)
        self._bind_text(lbl_rad, "text", "label_ang_rad")
        lbl_rad.grid(row=1, column=2, sticky="w", pady=(10, 0))
        ttk.Label(frame, textvariable=self.ang1_rad_out).grid(row=1, column=3, sticky="w", pady=(10, 0))

        lbl_deg = ttk.Label(frame)
        self._bind_text(lbl_deg, "text", "label_ang_deg")
        lbl_deg.grid(row=2, column=2, sticky="w")
        ttk.Label(frame, textvariable=self.ang1_deg_out).grid(row=2, column=3, sticky="w")

        self.rect1_err = tk.StringVar(value="")
        ttk.Label(frame, textvariable=self.rect1_err, foreground="#a00").grid(row=2, column=0, columnspan=2, sticky="w")

    def _build_polar_to_rect(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, padding=10)
        self._bind_text(frame, "text", "sec2_title")
        frame.grid(row=1, column=0, sticky="ew", pady=(12, 0))
        frame.columnconfigure(1, weight=1)
        frame.columnconfigure(3, weight=1)

        self.mag2_var = tk.StringVar()
        self.ang2_var = tk.StringVar()
        self.ang2_unit = tk.StringVar(value="deg")

        lbl_mag = ttk.Label(frame)
        self._bind_text(lbl_mag, "text", "label_mag")
        lbl_mag.grid(row=0, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.mag2_var, width=18).grid(row=0, column=1, sticky="ew", padx=(6, 12))

        lbl_theta = ttk.Label(frame)
        self._bind_text(lbl_theta, "text", "label_theta")
        lbl_theta.grid(row=0, column=2, sticky="w")
        ttk.Entry(frame, textvariable=self.ang2_var, width=18).grid(row=0, column=3, sticky="ew", padx=(6, 0))

        unit_frame = ttk.Frame(frame)
        unit_frame.grid(row=0, column=4, padx=(12, 0), sticky="w")
        ttk.Radiobutton(unit_frame, text="deg", variable=self.ang2_unit, value="deg").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(unit_frame, text="rad", variable=self.ang2_unit, value="rad").grid(row=0, column=1, sticky="w", padx=(8, 0))

        btn = ttk.Button(frame, command=self._on_polar_to_rect)
        self._bind_text(btn, "text", "btn_convert")
        btn.grid(row=0, column=5, padx=(12, 0))

        plot_btn = ttk.Button(frame, command=self._on_plot_from_polar_to_rect)
        self._bind_text(plot_btn, "text", "btn_plot")
        plot_btn.grid(row=0, column=6, padx=(8, 0))

        self.re2_out = tk.StringVar(value="-")
        self.im2_out = tk.StringVar(value="-")

        lbl_re = ttk.Label(frame)
        self._bind_text(lbl_re, "text", "label_re")
        lbl_re.grid(row=1, column=0, sticky="w", pady=(10, 0))
        ttk.Label(frame, textvariable=self.re2_out).grid(row=1, column=1, sticky="w", pady=(10, 0))

        lbl_im = ttk.Label(frame)
        self._bind_text(lbl_im, "text", "label_im")
        lbl_im.grid(row=1, column=2, sticky="w", pady=(10, 0))
        ttk.Label(frame, textvariable=self.im2_out).grid(row=1, column=3, sticky="w", pady=(10, 0))

        self.polar2_err = tk.StringVar(value="")
        ttk.Label(frame, textvariable=self.polar2_err, foreground="#a00").grid(row=2, column=0, columnspan=6, sticky="w")

    def _build_operations(self, parent: ttk.Frame) -> None:
        frame = ttk.LabelFrame(parent, padding=10)
        self._bind_text(frame, "text", "sec3_title")
        frame.grid(row=2, column=0, sticky="ew", pady=(12, 0))
        frame.columnconfigure(0, weight=1)

        inputs = ttk.Frame(frame)
        inputs.grid(row=0, column=0, sticky="ew")
        inputs.columnconfigure(0, weight=1)
        inputs.columnconfigure(1, weight=0)
        inputs.columnconfigure(2, weight=1)

        # Z1 block
        z1_block = ttk.LabelFrame(inputs, text="Z1", padding=10)
        z1_block.grid(row=0, column=0, sticky="ew")
        z1_block.columnconfigure(0, weight=1)

        self.z1_use_polar = tk.BooleanVar(value=False)

        z1_chk = ttk.Checkbutton(z1_block, variable=self.z1_use_polar, command=self._update_z1_input_mode)
        self._bind_text(z1_chk, "text", "chk_use_polar")
        z1_chk.grid(row=0, column=0, sticky="w")

        self.z1_rect_frame = ttk.Frame(z1_block)
        self.z1_rect_frame.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.z1_rect_frame.columnconfigure(1, weight=1)
        self.z1_rect_frame.columnconfigure(3, weight=1)

        self.z1_re_var = tk.StringVar()
        self.z1_im_var = tk.StringVar()

        ttk.Label(self.z1_rect_frame, text="Re").grid(row=0, column=0, sticky="w")
        ttk.Entry(self.z1_rect_frame, textvariable=self.z1_re_var, width=14).grid(row=0, column=1, sticky="ew", padx=(6, 12))
        ttk.Label(self.z1_rect_frame, text="Im").grid(row=0, column=2, sticky="w")
        ttk.Entry(self.z1_rect_frame, textvariable=self.z1_im_var, width=14).grid(row=0, column=3, sticky="ew", padx=(6, 0))

        self.z1_polar_frame = ttk.Frame(z1_block)
        self.z1_polar_frame.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.z1_polar_frame.columnconfigure(1, weight=1)
        self.z1_polar_frame.columnconfigure(3, weight=1)

        self.z1_mag_var = tk.StringVar()
        self.z1_ang_var = tk.StringVar()
        self.z1_ang_unit = tk.StringVar(value="deg")

        ttk.Label(self.z1_polar_frame, text="|Z|").grid(row=0, column=0, sticky="w")
        ttk.Entry(self.z1_polar_frame, textvariable=self.z1_mag_var, width=14).grid(row=0, column=1, sticky="ew", padx=(6, 12))
        ttk.Label(self.z1_polar_frame, text="θ").grid(row=0, column=2, sticky="w")
        ttk.Entry(self.z1_polar_frame, textvariable=self.z1_ang_var, width=14).grid(row=0, column=3, sticky="ew", padx=(6, 12))
        z1_unit = ttk.Frame(self.z1_polar_frame)
        z1_unit.grid(row=0, column=4, sticky="w")
        ttk.Radiobutton(z1_unit, text="deg", variable=self.z1_ang_unit, value="deg").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(z1_unit, text="rad", variable=self.z1_ang_unit, value="rad").grid(row=0, column=1, sticky="w", padx=(8, 0))

        # Operator block
        self.op_var = tk.StringVar(value="+")
        op_block = ttk.Frame(inputs, padding=(10, 0))
        op_block.grid(row=0, column=1, sticky="n")
        op_lbl = ttk.Label(op_block)
        self._bind_text(op_lbl, "text", "label_op")
        op_lbl.grid(row=0, column=0, sticky="w")
        op = ttk.Combobox(op_block, textvariable=self.op_var, values=["+", "-", "*", "/"], width=5, state="readonly")
        op.grid(row=1, column=0, sticky="w", pady=(6, 0))

        # Z2 block
        z2_block = ttk.LabelFrame(inputs, text="Z2", padding=10)
        z2_block.grid(row=0, column=2, sticky="ew")
        z2_block.columnconfigure(0, weight=1)

        self.z2_use_polar = tk.BooleanVar(value=False)

        z2_chk = ttk.Checkbutton(z2_block, variable=self.z2_use_polar, command=self._update_z2_input_mode)
        self._bind_text(z2_chk, "text", "chk_use_polar")
        z2_chk.grid(row=0, column=0, sticky="w")

        self.z2_rect_frame = ttk.Frame(z2_block)
        self.z2_rect_frame.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.z2_rect_frame.columnconfigure(1, weight=1)
        self.z2_rect_frame.columnconfigure(3, weight=1)

        self.z2_re_var = tk.StringVar()
        self.z2_im_var = tk.StringVar()

        ttk.Label(self.z2_rect_frame, text="Re").grid(row=0, column=0, sticky="w")
        ttk.Entry(self.z2_rect_frame, textvariable=self.z2_re_var, width=14).grid(row=0, column=1, sticky="ew", padx=(6, 12))
        ttk.Label(self.z2_rect_frame, text="Im").grid(row=0, column=2, sticky="w")
        ttk.Entry(self.z2_rect_frame, textvariable=self.z2_im_var, width=14).grid(row=0, column=3, sticky="ew", padx=(6, 0))

        self.z2_polar_frame = ttk.Frame(z2_block)
        self.z2_polar_frame.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.z2_polar_frame.columnconfigure(1, weight=1)
        self.z2_polar_frame.columnconfigure(3, weight=1)

        self.z2_mag_var = tk.StringVar()
        self.z2_ang_var = tk.StringVar()
        self.z2_ang_unit = tk.StringVar(value="deg")

        ttk.Label(self.z2_polar_frame, text="|Z|").grid(row=0, column=0, sticky="w")
        ttk.Entry(self.z2_polar_frame, textvariable=self.z2_mag_var, width=14).grid(row=0, column=1, sticky="ew", padx=(6, 12))
        ttk.Label(self.z2_polar_frame, text="θ").grid(row=0, column=2, sticky="w")
        ttk.Entry(self.z2_polar_frame, textvariable=self.z2_ang_var, width=14).grid(row=0, column=3, sticky="ew", padx=(6, 12))
        z2_unit = ttk.Frame(self.z2_polar_frame)
        z2_unit.grid(row=0, column=4, sticky="w")
        ttk.Radiobutton(z2_unit, text="deg", variable=self.z2_ang_unit, value="deg").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(z2_unit, text="rad", variable=self.z2_ang_unit, value="rad").grid(row=0, column=1, sticky="w", padx=(8, 0))

        btn_row = ttk.Frame(frame)
        btn_row.grid(row=1, column=0, sticky="ew")
        btn_row.columnconfigure(0, weight=1)

        btns = ttk.Frame(btn_row)
        btns.grid(row=0, column=0, sticky="e", pady=(10, 0))

        btn = ttk.Button(btns, command=self._on_compute)
        self._bind_text(btn, "text", "btn_compute")
        btn.grid(row=0, column=0)

        plot_btn = ttk.Button(btns, command=self._on_plot_from_operation_result)
        self._bind_text(plot_btn, "text", "btn_plot")
        plot_btn.grid(row=0, column=1, padx=(8, 0))

        self.res_re_out = tk.StringVar(value="-")
        self.res_im_out = tk.StringVar(value="-")
        self.res_mag_out = tk.StringVar(value="-")
        self.res_ang_rad_out = tk.StringVar(value="-")
        self.res_ang_deg_out = tk.StringVar(value="-")

        result = ttk.Frame(frame)
        result.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        result.columnconfigure(0, weight=1)
        result.columnconfigure(1, weight=1)
        result.columnconfigure(2, weight=1)

        left = ttk.Frame(result)
        left.grid(row=0, column=0, sticky="ew")
        left.columnconfigure(1, weight=1)

        lbl_rre = ttk.Label(left)
        self._bind_text(lbl_rre, "text", "result_re")
        lbl_rre.grid(row=0, column=0, sticky="w")
        ttk.Label(left, textvariable=self.res_re_out).grid(row=0, column=1, sticky="w", padx=(8, 0))
        lbl_rim = ttk.Label(left)
        self._bind_text(lbl_rim, "text", "result_im")
        lbl_rim.grid(row=1, column=0, sticky="w", pady=(4, 0))
        ttk.Label(left, textvariable=self.res_im_out).grid(row=1, column=1, sticky="w", padx=(8, 0), pady=(4, 0))

        mid = ttk.Frame(result)
        mid.grid(row=0, column=1, sticky="ew")
        mid.columnconfigure(0, weight=1)

        lbl_rmag = ttk.Label(mid)
        self._bind_text(lbl_rmag, "text", "result_mag")
        lbl_rmag.grid(row=0, column=0, sticky="w")
        ttk.Label(mid, textvariable=self.res_mag_out).grid(row=1, column=0, sticky="w", pady=(4, 0))

        right = ttk.Frame(result)
        right.grid(row=0, column=2, sticky="ew")
        right.columnconfigure(1, weight=1)

        lbl_rdeg = ttk.Label(right)
        self._bind_text(lbl_rdeg, "text", "result_deg")
        lbl_rdeg.grid(row=0, column=0, sticky="w")
        ttk.Label(right, textvariable=self.res_ang_deg_out).grid(row=0, column=1, sticky="w", padx=(8, 0))
        lbl_rrad = ttk.Label(right)
        self._bind_text(lbl_rrad, "text", "result_rad")
        lbl_rrad.grid(row=1, column=0, sticky="w", pady=(4, 0))
        ttk.Label(right, textvariable=self.res_ang_rad_out).grid(row=1, column=1, sticky="w", padx=(8, 0), pady=(4, 0))

        self.ops_err = tk.StringVar(value="")
        ttk.Label(frame, textvariable=self.ops_err, foreground="#a00").grid(row=3, column=0, sticky="w", pady=(6, 0))

    def _update_z1_input_mode(self) -> None:
        if bool(self.z1_use_polar.get()):
            self.z1_rect_frame.grid_remove()
            self.z1_polar_frame.grid()
        else:
            self.z1_polar_frame.grid_remove()
            self.z1_rect_frame.grid()

    def _update_z2_input_mode(self) -> None:
        if bool(self.z2_use_polar.get()):
            self.z2_rect_frame.grid_remove()
            self.z2_polar_frame.grid()
        else:
            self.z2_polar_frame.grid_remove()
            self.z2_rect_frame.grid()

    def _on_rect_to_polar(self) -> None:
        self.rect1_err.set("")
        try:
            real = _to_float(self.re1_var.get())
            imag = _to_float(self.im1_var.get())
            magnitude, phase_rad, phase_deg = rectangular_to_polar(real, imag)
            self.mag1_out.set(format_num(magnitude))
            self.ang1_rad_out.set(format_num(phase_rad))
            self.ang1_deg_out.set(format_num(phase_deg))
        except Exception:
            self.mag1_out.set("-")
            self.ang1_rad_out.set("-")
            self.ang1_deg_out.set("-")
            self.rect1_err.set(self._t("err_reim"))

    def _on_polar_to_rect(self) -> None:
        self.polar2_err.set("")
        try:
            magnitude = _to_float(self.mag2_var.get())
            angle = _to_float(self.ang2_var.get())
            unit = self.ang2_unit.get()
            real, imag = polar_to_rectangular(magnitude, angle, unit)
            self.re2_out.set(format_num(real))
            self.im2_out.set(format_num(imag))
        except Exception:
            self.re2_out.set("-")
            self.im2_out.set("-")
            self.polar2_err.set(self._t("err_magtheta"))

    def _on_compute(self) -> None:
        self.ops_err.set("")
        try:
            z = self._compute_operation_result()

            magnitude = abs(z)
            phase_rad = math.atan2(z.imag, z.real)
            phase_deg = math.degrees(phase_rad)

            self.res_re_out.set(format_num(z.real))
            self.res_im_out.set(format_num(z.imag))
            self.res_mag_out.set(format_num(magnitude))
            self.res_ang_rad_out.set(format_num(phase_rad))
            self.res_ang_deg_out.set(format_num(phase_deg))
        except ZeroDivisionError:
            self.res_re_out.set("-")
            self.res_im_out.set("-")
            self.res_mag_out.set("-")
            self.res_ang_rad_out.set("-")
            self.res_ang_deg_out.set("-")
            self.ops_err.set(self._t("err_div0"))
        except Exception as exc:
            self.res_re_out.set("-")
            self.res_im_out.set("-")
            self.res_mag_out.set("-")
            self.res_ang_rad_out.set("-")
            self.res_ang_deg_out.set("-")
            self.ops_err.set(self._t("err_input_calc", msg=str(exc)))

    def _compute_operation_result(self) -> complex:
        z1, z2 = self._get_operation_operands()
        op = self.op_var.get()
        if op == "+":
            return z1 + z2
        if op == "-":
            return z1 - z2
        if op == "*":
            return z1 * z2
        if op == "/":
            return z1 / z2
        raise ValueError("invalid op")

    def _get_operation_operands(self) -> tuple[complex, complex]:
        if self.z1_use_polar.get():
            z1_mag = _to_float(self.z1_mag_var.get())
            z1_ang = _to_float(self.z1_ang_var.get())
            z1_re, z1_im = polar_to_rectangular(z1_mag, z1_ang, self.z1_ang_unit.get())
            z1 = complex(z1_re, z1_im)
        else:
            z1 = complex(_to_float(self.z1_re_var.get()), _to_float(self.z1_im_var.get()))

        if self.z2_use_polar.get():
            z2_mag = _to_float(self.z2_mag_var.get())
            z2_ang = _to_float(self.z2_ang_var.get())
            z2_re, z2_im = polar_to_rectangular(z2_mag, z2_ang, self.z2_ang_unit.get())
            z2 = complex(z2_re, z2_im)
        else:
            z2 = complex(_to_float(self.z2_re_var.get()), _to_float(self.z2_im_var.get()))

        return z1, z2

    def _on_plot_from_rect_to_polar(self) -> None:
        self.rect1_err.set("")
        try:
            z = complex(_to_float(self.re1_var.get()), _to_float(self.im1_var.get()))
            self._open_vector_window(self._t("plot1_title"), z)
        except Exception:
            self.rect1_err.set(self._t("err_reim"))

    def _on_plot_from_polar_to_rect(self) -> None:
        self.polar2_err.set("")
        try:
            magnitude = _to_float(self.mag2_var.get())
            angle = _to_float(self.ang2_var.get())
            real, imag = polar_to_rectangular(magnitude, angle, self.ang2_unit.get())
            self._open_vector_window(self._t("plot2_title"), complex(real, imag))
        except Exception:
            self.polar2_err.set(self._t("err_magtheta"))

    def _on_plot_from_operation_result(self) -> None:
        self.ops_err.set("")
        try:
            z1, z2 = self._get_operation_operands()
            op = self.op_var.get()

            if op == "+":
                z = z1 + z2
            elif op == "-":
                z = z1 - z2
            elif op == "*":
                z = z1 * z2
            elif op == "/":
                z = z1 / z2
            else:
                raise ValueError("invalid op")

            magnitude = abs(z)
            phase_rad = math.atan2(z.imag, z.real)
            phase_deg = math.degrees(phase_rad)

            self.res_re_out.set(format_num(z.real))
            self.res_im_out.set(format_num(z.imag))
            self.res_mag_out.set(format_num(magnitude))
            self.res_ang_rad_out.set(format_num(phase_rad))
            self.res_ang_deg_out.set(format_num(phase_deg))

            self._open_operation_vector_window(self._t("plot3_title"), z1, z2, op, z)
        except ZeroDivisionError:
            self.res_re_out.set("-")
            self.res_im_out.set("-")
            self.res_mag_out.set("-")
            self.res_ang_rad_out.set("-")
            self.res_ang_deg_out.set("-")
            self.ops_err.set(self._t("err_div0"))
        except Exception as exc:
            self.res_re_out.set("-")
            self.res_im_out.set("-")
            self.res_mag_out.set("-")
            self.res_ang_rad_out.set("-")
            self.res_ang_deg_out.set("-")
            self.ops_err.set(self._t("err_input_calc", msg=str(exc)))


def main() -> None:
    root = tk.Tk()
    try:
        # Windows DPI friendliness
        root.tk.call("tk", "scaling", 1.2)
    except Exception:
        pass

    # Use themed widgets for a native look
    style = ttk.Style(root)
    try:
        style.theme_use("vista")
    except Exception:
        pass

    ComplaxCalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
