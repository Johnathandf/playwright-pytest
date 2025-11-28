"""
CT002: Adesão com Falha de Pagamento (Saldo Insuficiente)

Objetivo: Validar o tratamento de erro do sistema quando um pagamento 
é recusado por saldo insuficiente.
"""
import pytest
from playwright.sync_api import expect


@pytest.mark.e2e
def test_ct002_adesao_falha_pagamento_saldo_insuficiente(page):
    """Testa o tratamento de erro quando o pagamento é recusado por saldo insuficiente"""
    
    # Dados de teste
    base_url = "https://babyrefil.vercel.app"
    cep = "04534-011"
    numero_endereco = "1000"
    complemento = "17o andar"
    nome_completo = "João Silva"
    email = "joao.silva@example.com"
    telefone = "11987654321"
    nome_bebe = "Maria Silva"
    numero_cartao_invalido = "5555555555554444"  # Cartão inválido (Saldo Insuf.)
    nome_cartao = "João Silva"
    validade = "12/25"
    cvv = "182"
    cpf = "123.456.789-00"
    mensagem_erro_esperada = "Transação não autorizada. Entre em contato com o emissor do cartão."
    
    # Passo 1: Navegar para a página inicial e clicar em "Assinar Agora"
    page.goto(base_url)
    expect(page).to_have_url(f"{base_url}/")
    expect(page).to_have_title("BabyRefil - Clube de Assinatura de Fraldas")
    
    # Checkpoint: Validar que a página inicial carregou corretamente
    expect(page.get_by_role("heading", name="Fraldas e cuidados na sua porta.")).to_be_visible()
    
    # Clicar no botão "Assinar Agora" na seção principal
    page.get_by_role("main").get_by_role("link", name="Assinar Agora", exact=True).click()
    
    # Checkpoint: Validar redirecionamento para página de seleção de plano
    expect(page).to_have_url(f"{base_url}/subscribe")
    
    # Passo 2: Validar que os planos estão visíveis e selecionar o plano Essencial
    expect(page.get_by_role("heading", name="Escolha o seu plano")).to_be_visible()
    expect(page.get_by_text("Plano Essencial")).to_be_visible()
    expect(page.get_by_text("Plano Conforto")).to_be_visible()
    expect(page.get_by_text("Plano Completo")).to_be_visible()
    
    # Selecionar o plano Essencial (primeiro botão "Selecionar Plano")
    page.get_by_role("button", name="Selecionar Plano").first.click()
    
    # Checkpoint: Validar que avançou para a etapa de recorrência
    expect(page.get_by_text("Frequência da Entrega")).to_be_visible()
    
    # Passo 3: Selecionar recorrência Mensal e avançar
    expect(page.get_by_role("radiogroup")).to_be_visible()
    expect(page.get_by_role("radio", name="Mensal A cada 30 dias")).to_be_checked()
    
    # Avançar para a próxima etapa
    page.get_by_role("button", name="Avançar").click()
    
    # Checkpoint: Validar que avançou para a etapa de dados pessoais
    expect(page.get_by_text("Seus Dados")).to_be_visible()
    
    # Passo 4: Preencher dados pessoais e endereço
    # Preencher CEP e buscar endereço
    page.get_by_role("textbox", name="CEP").fill(cep)
    page.get_by_role("button", name="Buscar").click()
    
    # Checkpoint: Validar que o endereço foi preenchido automaticamente
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("Rua Joaquim Floriano")
    expect(page.get_by_role("textbox", name="Bairro")).to_have_value("Itaim Bibi")
    expect(page.get_by_role("textbox", name="Cidade")).to_have_value("São Paulo")
    expect(page.get_by_role("textbox", name="Estado")).to_have_value("SP")
    
    # Preencher número do endereço
    page.get_by_role("textbox", name="Número").fill(numero_endereco)
    
    # Preencher complemento
    page.get_by_role("textbox", name="Complemento (Opcional)").fill(complemento)
    
    # Preencher dados pessoais
    page.get_by_role("textbox", name="Nome Completo").fill(nome_completo)
    page.get_by_role("textbox", name="E-mail").fill(email)
    page.get_by_role("textbox", name="Telefone").fill(telefone)
    
    # Preencher dados do bebê
    page.get_by_role("textbox", name="Nome do Bebê").fill(nome_bebe)
    
    # Selecionar idade do bebê
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="0-3 meses").click()
    
    # Checkpoint: Validar que todos os campos foram preenchidos
    expect(page.get_by_role("textbox", name="Nome Completo")).to_have_value(nome_completo)
    expect(page.get_by_role("textbox", name="E-mail")).to_have_value(email)
    expect(page.get_by_role("textbox", name="Telefone")).to_have_value(telefone)
    expect(page.get_by_role("textbox", name="Nome do Bebê")).to_have_value(nome_bebe)
    
    # Avançar para a etapa de pagamento
    page.get_by_role("button", name="Avançar").click()
    
    # Checkpoint: Validar que avançou para a etapa de pagamento
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_be_visible()
    
    # Passo 5: Preencher dados de pagamento com cartão inválido
    # Validar resumo do pedido
    expect(page.get_by_text("Plano Essencial")).to_be_visible()
    expect(page.get_by_text("mensal")).to_be_visible()
    expect(page.get_by_text("R$ 119,90/entrega")).to_be_visible()
    
    # Preencher campos do cartão inválido
    page.get_by_role("textbox", name="Número do Cartão").fill(numero_cartao_invalido)
    page.get_by_role("textbox", name="Nome no Cartão").fill(nome_cartao)
    page.get_by_role("textbox", name="Validade").fill(validade)
    page.get_by_role("textbox", name="CVV").fill(cvv)
    page.get_by_role("textbox", name="CPF do Titular").fill(cpf)
    
    # Checkpoint: Validar que os campos de pagamento foram preenchidos
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_have_value("5555 5555 5555 4444")
    expect(page.get_by_role("textbox", name="Nome no Cartão")).to_have_value(nome_cartao)
    expect(page.get_by_role("textbox", name="Validade")).to_have_value(validade)
    expect(page.get_by_role("textbox", name="CVV")).to_have_value(cvv)
    expect(page.get_by_role("textbox", name="CPF do Titular")).to_have_value(cpf)
    
    # Passo 6: Submeter o formulário de pagamento
    page.get_by_role("button", name="Finalizar Assinatura").click()
    
    # Checkpoint: Validar que o pagamento está sendo processado
    expect(page.get_by_role("button", name="Processando...")).to_be_visible()
    
    # Aguardar a mensagem de erro aparecer
    expect(page.get_by_text(mensagem_erro_esperada).first).to_be_visible()
    
    # Checkpoint: Validar que o usuário permaneceu na tela de pagamento
    expect(page).to_have_url(f"{base_url}/subscribe")
    expect(page.get_by_role("button", name="Finalizar Assinatura")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_be_visible()
    
    # Validar mensagem de erro completa
    expect(page.get_by_text("Pagamento Recusado").first).to_be_visible()
    expect(page.get_by_text(mensagem_erro_esperada).first).to_be_visible()

