from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.messages import constants
from .models import Cadastro
from plataforma.models import Imovei, Cidade
from django.shortcuts import get_object_or_404

@login_required(login_url="/auth/logar")
def chamarForm(request, id=None):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        idade = request.POST.get('idade')
        cpf = request.POST.get('cpf')
        telefone = request.POST.get('telefone')
        renda_mensal = request.POST.get('renda_mensal')
        cidade_nascto_id = request.POST.get('cidade_id')
        imoveis_ids = request.POST.getlist('imoveis')

        if not all([nome, email, idade, cpf, telefone, renda_mensal, cidade_nascto_id]):
            messages.add_message(request, constants.ERROR, 'Preencha todos os campos')
            return redirect('chamarForm')

        if Cadastro.objects.filter(nome=nome).exclude(id=id).exists():
            messages.add_message(request, constants.ERROR, 'Já existe um cadastro com esse nome')
            return redirect('chamarForm')

        try:
            if id:
                cadastro = get_object_or_404(Cadastro, pk=id)
                cadastro.nome = nome
                cadastro.email = email
                cadastro.idade = int(idade)
                cadastro.cpf = cpf
                cadastro.telefone = telefone
                cadastro.renda_mensal = float(renda_mensal)
                cadastro.cidade_nascto_id = int(cidade_nascto_id)
            else:
                cadastro = Cadastro.objects.create(
                    nome=nome,
                    email=email,
                    idade=int(idade),
                    cpf=cpf,
                    telefone=telefone,
                    renda_mensal=float(renda_mensal),
                    cidade_nascto_id=int(cidade_nascto_id),
                    usuario=request.user
                )

            cadastro.imoveis.set(imoveis_ids)
            cadastro.save()

            messages.add_message(request, constants.SUCCESS, 'Pessoa cadastrada com sucesso')
            return redirect('grid')
        except Exception as e:
            messages.add_message(request, constants.ERROR, f'Erro ao salvar: {e}')
            return redirect('chamarForm')

    elif request.method == 'GET':
        Cidades = Cidade.objects.all()
        Imoveis = Imovei.objects.all()
        if id:
            cadastro = get_object_or_404(Cadastro, pk=id)
        else:
            cadastro = None

        return render(request, 'cadastro_pessoa.html', {'cadastro': cadastro, 'cidades': Cidades, 'imoveis': Imoveis})

@login_required(login_url="/auth/logar")
def excluir_pessoa(request, id):
    """Remove uma pessoa cadastrada"""
    pessoa = get_object_or_404(Cadastro, pk=id)
    try:
        pessoa.delete()
        messages.add_message(request, constants.SUCCESS, 'Pessoa excluída com sucesso')
    except Exception as e:
        messages.add_message(request, constants.ERROR, f'Erro ao excluir: {e}')
    return redirect('grid')

@login_required(login_url="/auth/logar")
def grid(request):
    donos = Cadastro.objects.all()
    return render(request, 'grid.html', {'donos': donos})