from django import forms

class ActaServicioTécnico(forms.Form):
    numero_acta = forms.CharField(label = "N° Acta", required=True, widget=forms.HiddenInput())
    
    # Sección: Información de la Orden
    fecha_documento = forms.DateField(
        label= "Fecha del Acta",
        required=True,
        widget=forms.DateInput(attrs={
            "type": "date"
        })
    )
    hora_incio = forms.TimeField(
        label="Hora Inicio",
        required=True,
        widget=forms.DateInput(
            attrs={
                "type": "time"
            }
        )
    )
    hora_termino = forms.TimeField(
        label = "Hora Fin",
        required = True,
        widget = forms.DateInput(
            attrs={
                "type": "time"
            }
        )
    )
    
    SOT = forms.IntegerField(
        label = "SOT",
        required= True,
        min_value= 0
    )
    
    numero_cintillo = forms.IntegerField(
        label = "N° Cintillo",
        required = False,
        min_value = 0 
    )
    
    plano = forms.CharField(
        label = "Plano",
        required = True 
    )
    
    validacion = forms.IntegerField(
        label = "Validacion",
        required=True,
        min_value=0
    )
    
    FAT = forms.CharField(
        label = "FAT",
        required=False
    )
    
    numero_borne_FAT = forms.IntegerField(
        label = "N° Borne Fat",
        required = False,
        min_value = 0
    )
    
    # Sección: Información del Cliente    
    """
    N° Cintillo	No	Numero
    Plano	Si	Letra y Numero
    Validacion	Si	Numero
    FAT	No	Letra y Numero
    N° Borne FAT	No	Numero

    """