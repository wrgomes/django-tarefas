from django.shortcuts import render, redirect # Adicionamos o redirect
from .models import Tarefa

def home(request):
    tarefas_do_banco = Tarefa.objects.all().order_by('-criada_em') # Ordena pelas mais novas
    return render(request, 'index.html', {'lista_tarefas': tarefas_do_banco})

def criar_tarefa(request):
    if request.method == "POST":
        novo_titulo = request.POST.get("titulo")
        if novo_titulo:
            Tarefa.objects.create(titulo=novo_titulo)
    return redirect('home') # Volta para a página inicial após salvar

from django.shortcuts import get_object_or_404 # Adicione este import

def excluir_tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)
    tarefa.delete()
    return redirect('home')

def completar_tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)
    tarefa.concluida = not tarefa.concluida # Inverte o valor (True/False)
    tarefa.save()
    return redirect('home')