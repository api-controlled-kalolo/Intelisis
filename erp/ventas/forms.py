from django import forms
from django.core.validators import RegexValidator

# Validadores
letters_validator = RegexValidator(
    regex=r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ ]+$",
    message="Solo letras y espacios."
)
alnum_validator = RegexValidator(
    regex=r"^[A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ\-_/ ]+$",
    message="Solo letras, números, espacios y - _ /"
)

TITULAR_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

USUARIO_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

OTROS_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

SI_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

NO_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

HFC_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

FTTH_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

DTH_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

OTROS_2_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

INSTALACION_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

POST_VENTA_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

MANTTO_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

RETIRO_DE_EQUIPO_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

RETIRO_DE_ACOMETIDA_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

CABLE_FIBRA_DROP_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

DIVISOR_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

SI_2_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

NO_2_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

SI_3_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

NO_3_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]

SE_NEGO_CHOICES = [
    ("", "— Seleccione —"),
    ("op1", "Opción 1"),
    ("op2", "Opción 2"),
    ("op3", "Opción 3")
]


letters_validator = RegexValidator(
    regex=r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ ]+$",
    message="Solo letras y espacios."
)
alnum_validator = RegexValidator(
    regex=r"^[A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ\-_/ ]+$",
    message="Solo letras, números, espacios y - _ /"
)

class ActaServicioTecnico(forms.Form):

    n_acta = forms.CharField(label="N° Acta", required=False, widget=forms.HiddenInput())
    fecha = forms.DateField(label="Fecha", required=True, widget=forms.DateInput(attrs={"type":"date"}))
    hra_de_inicio = forms.TimeField(label="Hra de inicio", required=True, widget=forms.TimeInput(attrs={"type":"time"}))
    hra_de_termino = forms.TimeField(label="Hra de termino", required=True, widget=forms.TimeInput(attrs={"type":"time"}))
    sot = forms.IntegerField(label="SOT", required=True, min_value=0)
    n_cintillo = forms.IntegerField(label="N° Cintillo", required=False, min_value=0)
    plano = forms.CharField(label="Plano", required=True, max_length=100, validators=[alnum_validator])
    validacion = forms.IntegerField(label="Validacion", required=True, min_value=0)
    fat = forms.CharField(label="FAT", required=False, max_length=100, validators=[alnum_validator])
    n_borne_fat = forms.IntegerField(label="N° Borne FAT", required=False, min_value=0)
    razon_social = forms.CharField(label="Razon social", required=True, max_length=100, validators=[alnum_validator])
    direccion = forms.CharField(label="Direccion", required=True, max_length=100, validators=[alnum_validator])
    codigo_del_cliente = forms.CharField(label="Codigo del cliente", required=True, max_length=100, validators=[alnum_validator])
    distriro = forms.CharField(label="Distriro", required=True, max_length=80, validators=[letters_validator])
    telefono = forms.IntegerField(label="Telefono", required=True, min_value=0)
    provincia = forms.CharField(label="Provincia", required=True, max_length=80, validators=[letters_validator])
    titular = forms.ChoiceField(label="Titular", required=False, choices=TITULAR_CHOICES)
    usuario = forms.ChoiceField(label="Usuario", required=False, choices=USUARIO_CHOICES)
    otros = forms.ChoiceField(label="Otros", required=False, choices=OTROS_CHOICES)
    relacion_con_el_titular = forms.CharField(label="Relacion con el titular", required=False, max_length=80, validators=[letters_validator])
    si = forms.ChoiceField(label="Si", required=False, choices=SI_CHOICES)
    no = forms.ChoiceField(label="No", required=False, choices=NO_CHOICES)
    ti_lider = forms.CharField(label="TI Lider", required=True, max_length=80, validators=[letters_validator])
    t2 = forms.CharField(label="T2", required=True, max_length=80, validators=[letters_validator])
    t1_t2 = forms.CharField(label="T1/T2", required=False, max_length=80, validators=[letters_validator])
    i = forms.CharField(label="I", required=False, max_length=1, validators=[letters_validator])
    r = forms.CharField(label="R", required=False, max_length=1, validators=[letters_validator])
    marca = forms.CharField(label="Marca", required=False, max_length=80, validators=[letters_validator])
    modelo = forms.CharField(label="Modelo", required=False, max_length=100, validators=[alnum_validator])
    n_serie = forms.CharField(label="N° Serie", required=False, max_length=100, validators=[alnum_validator])
    mac_pon = forms.CharField(label="MAC/PON", required=False, max_length=100, validators=[alnum_validator])
    ua = forms.CharField(label="UA", required=False, max_length=100, validators=[alnum_validator])
    datos_tv = forms.CharField(label="Datos TV", required=False, max_length=100, validators=[alnum_validator])
    hfc = forms.ChoiceField(label="HFC", required=False, choices=HFC_CHOICES)
    ftth = forms.ChoiceField(label="FTTH", required=False, choices=FTTH_CHOICES)
    dth = forms.ChoiceField(label="DTH", required=False, choices=DTH_CHOICES)
    otros_2 = forms.ChoiceField(label="Otros", required=False, choices=OTROS_2_CHOICES)
    otros_3 = forms.CharField(label="Otros", required=False, max_length=300, widget=forms.Textarea(attrs={"rows":3}))
    plan = forms.CharField(label="Plan", required=False, max_length=300, widget=forms.Textarea(attrs={"rows":3}))
    instalacion = forms.ChoiceField(label="Instalacion", required=False, choices=INSTALACION_CHOICES)
    post_venta = forms.ChoiceField(label="Post venta", required=False, choices=POST_VENTA_CHOICES)
    mantto = forms.ChoiceField(label="Mantto", required=False, choices=MANTTO_CHOICES)
    retiro_de_equipo = forms.ChoiceField(label="Retiro de equipo", required=False, choices=RETIRO_DE_EQUIPO_CHOICES)
    retiro_de_acometida = forms.ChoiceField(label="Retiro de acometida", required=False, choices=RETIRO_DE_ACOMETIDA_CHOICES)
    coaxial_c_mens_rg6 = forms.IntegerField(label="Coaxial c/mens RG6", required=False, min_value=0)
    coaxial_s_mens_rg6 = forms.IntegerField(label="Coaxial s/mens RG6", required=False, min_value=0)
    cable_telefonico = forms.IntegerField(label="Cable telefonico", required=False, min_value=0)
    cable_utp = forms.IntegerField(label="Cable UTP", required=False, min_value=0)
    cable_sc_apc = forms.IntegerField(label="Cable SC/APC", required=False, min_value=0)
    conector_rj11 = forms.IntegerField(label="Conector RJ11", required=False, min_value=0)
    conector_rj45 = forms.IntegerField(label="Conector RJ45", required=False, min_value=0)
    conector_rg6 = forms.IntegerField(label="Conector RG6", required=False, min_value=0)
    conector_opt = forms.IntegerField(label="Conector OPT", required=False, min_value=0)
    anclaje_p = forms.IntegerField(label="Anclaje P", required=False, min_value=0)
    control_remoto = forms.IntegerField(label="Control remoto", required=False, min_value=0)
    cable_hdmi = forms.IntegerField(label="Cable HDMI", required=False, min_value=0)
    roseta_telef = forms.IntegerField(label="Roseta Telef.", required=False, min_value=0)
    roseta_optica = forms.IntegerField(label="Roseta Optica", required=False, min_value=0)
    chapa_q = forms.IntegerField(label="Chapa Q", required=False, min_value=0)
    cable_fibra_drop = forms.ChoiceField(label="Cable fibra Drop", required=False, choices=CABLE_FIBRA_DROP_CHOICES)
    divisor = forms.ChoiceField(label="Divisor", required=False, choices=DIVISOR_CHOICES)
    otros_4 = forms.IntegerField(label="Otros:", required=False, min_value=0)
    otro = forms.CharField(label="Otro", required=False, max_length=100, validators=[alnum_validator])
    grpas_de_pared = forms.IntegerField(label="Grpas de pared", required=False, min_value=0)
    alchol_isopropilico = forms.IntegerField(label="Alchol isopropilico", required=False, min_value=0)
    cintillos = forms.IntegerField(label="Cintillos", required=False, min_value=0)
    panos_secos = forms.IntegerField(label="Paños secos", required=False, min_value=0)
    cinta_asilante = forms.IntegerField(label="Cinta asilante", required=False, min_value=0)
    cinta_doble_contacto = forms.IntegerField(label="Cinta doble contacto", required=False, min_value=0)
    otros_5 = forms.CharField(label="Otros:", required=False, max_length=100, validators=[alnum_validator])
    inconveniente = forms.CharField(label="Inconveniente", required=False, max_length=100, validators=[alnum_validator])
    codigo = forms.CharField(label="Codigo", required=False, max_length=100, validators=[alnum_validator])
    acciones = forms.CharField(label="Acciones", required=False, max_length=100, validators=[alnum_validator])
    si_2 = forms.ChoiceField(label="Si", required=False, choices=SI_2_CHOICES)
    no_2 = forms.ChoiceField(label="No", required=False, choices=NO_2_CHOICES)
    indicar = forms.CharField(label="Indicar", required=False, max_length=100, validators=[alnum_validator])
    observaciones = forms.CharField(label="Observaciones", required=False, max_length=100, validators=[alnum_validator])
    si_3 = forms.ChoiceField(label="Si", required=False, choices=SI_3_CHOICES)
    no_3 = forms.ChoiceField(label="no", required=False, choices=NO_3_CHOICES)
    observaciones_2 = forms.CharField(label="Observaciones", required=False, max_length=100, validators=[alnum_validator])
    f_1 = forms.IntegerField(label="1", required=True, min_value=0)
    f_2 = forms.IntegerField(label="2", required=True, min_value=0)
    f_3 = forms.IntegerField(label="3", required=True, min_value=0)
    nombre_del_cliente = forms.CharField(label="Nombre del cliente", required=True, max_length=80, validators=[letters_validator])
    dni = forms.IntegerField(label="DNI", required=True, min_value=0)
    firma = forms.CharField(label="Firma", required=True, widget=forms.HiddenInput(), help_text="Capturar firma con signature-pad (base64).")
    nombre_del_tecnico = forms.CharField(label="Nombre del tecnico", required=True, max_length=80, validators=[letters_validator])
    dni_2 = forms.IntegerField(label="DNI", required=True, min_value=0)
    firma_2 = forms.CharField(label="Firma", required=True, widget=forms.HiddenInput(), help_text="Capturar firma con signature-pad (base64).")
    se_nego = forms.ChoiceField(label="Se nego?", required=False, choices=SE_NEGO_CHOICES)
    motivo = forms.CharField(label="Motivo", required=False, max_length=100, validators=[alnum_validator])

    # --- Validaciones cruzadas ---
    def clean(self):
        data = super().clean()
        hi = data.get("hra_de_inicio") or data.get("hora_inicio")
        ht = data.get("hra_de_termino") or data.get("hora_termino")
        if hi and ht and ht <= hi:
            # Detectar automáticamente nombre del campo de hora_termino
            if "hora_termino" in self.fields:
                self.add_error("hora_termino", "La hora de término debe ser mayor que la hora de inicio.")
            elif "hra_de_termino" in self.fields:
                self.add_error("hra_de_termino", "La hora de término debe ser mayor que la hora de inicio.")
        return data
