from django.shortcuts import render, redirect
from datetime import datetime
from .forms import ActaServicioTecnico


def acta_nueva(request):
    if request.method == "POST":
        form = ActaServicioTecnico(request.POST)
        if form.is_valid():
            datos = form.cleaned_data
            # TODO: guardar en BD / enviar a Google Sheets / PDF / etc.
            return redirect("acta_ok")
    else:
        form = ActaServicioTecnico(initial={"n_acta": datetime.now().strftime("%Y%m%d%H%M%S")})
    return render(request, "acta_form.html", {"form": form})