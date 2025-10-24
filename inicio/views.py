from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from datetime import datetime

def agenda(request, data):
    try:
        data_formatada = datetime.strptime(data, '%Y-%m-%d')
        return HttpResponse(f"Data válida: {data_formatada.strftime('%d/%m/%Y')}")
    except ValueError:
        return HttpResponse("Data inválida", status=400)
