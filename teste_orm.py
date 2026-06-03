"""
=======================================================================
  STORK ERP — ORM COMPLETO COM 8 CLASSES
  Baseado no models.py gerado pelo Django (Database First / inspectdb)
  Cada classe possui: INSERT, SELECT, UPDATE, DELETE e listagem
=======================================================================
"""

import os
import django
from datetime import date
from django.utils import timezone

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema.settings")
django.setup()

from meubanco.models import (
    Cliente, Usuario, CentroTrabalho, Maquina,
    Peca, Operacao, OrdemProducao, ItemOp,
    Tratamento, Fornecedor, MpMaterial, PecaMp,
    Turno, ItemOpOperacao, ExecucaoOperacao
)


# ═══════════════════════════════════════════════════════════════════════
# CLASSE 1 — CLIENTE
# Campos: razao_social, cnpj, contato, cargo, email, telefone,
#         endereco, observacoes, ativo, criado_em, atualizado_em
# ═══════════════════════════════════════════════════════════════════════

def orm_cliente():
    print("\n" + "═" * 60)
    print("  CLASSE 1 — CLIENTE")
    print("═" * 60)

    agora = timezone.now()

    # ── INSERT ──────────────────────────────────────────────────────────
    cliente = Cliente(
        razao_social="Padaria Central Ltda",
        cnpj="98.765.432/0001-11",
        contato="João Silva",
        cargo="Gerente de Compras",
        email="joao@padariacentral.com.br",
        telefone="41 3333-2222",
        endereco="Rua das Flores, 100 — Curitiba/PR",
        observacoes="Cliente preferencial, prazo 30 dias",
        ativo=1,
        criado_em=agora,
        atualizado_em=agora
    )
    cliente.save()
    print(f"\n[INSERT] Cliente criado     → ID: {cliente.id} | {cliente.razao_social}")

    # ── SELECT ──────────────────────────────────────────────────────────
    cliente_db = Cliente.objects.get(pk=cliente.id)
    print(f"[SELECT] Cliente encontrado → {cliente_db.razao_social} | CNPJ: {cliente_db.cnpj}")

    # ── UPDATE ──────────────────────────────────────────────────────────
    cliente_db.contato = "Maria Souza"
    cliente_db.cargo = "Diretora Administrativa"
    cliente_db.atualizado_em = timezone.now()
    cliente_db.save()
    print(f"[UPDATE] Contato atualizado → {cliente_db.contato} | Cargo: {cliente_db.cargo}")

    # ── LISTAGEM ────────────────────────────────────────────────────────
    todos = Cliente.objects.filter(ativo=1).order_by("razao_social")
    print(f"[LIST]   Total de clientes ativos: {todos.count()}")
    for c in todos:
        print(f"         → [{c.id}] {c.razao_social} | {c.email}")

    # ── DELETE ──────────────────────────────────────────────────────────
    cliente_db.delete()
    print(f"[DELETE] Cliente ID {cliente.id} removido.")


# ═══════════════════════════════════════════════════════════════════════
# CLASSE 2 — USUÁRIO
# Campos: nome, email, perfil, taxa_hora, ativo, senha_hash,
#         ultimo_acesso, criado_em
# ═══════════════════════════════════════════════════════════════════════

def orm_usuario():
    print("\n" + "═" * 60)
    print("  CLASSE 2 — USUÁRIO")
    print("═" * 60)

    agora = timezone.now()

    # ── INSERT ──────────────────────────────────────────────────────────
    usuario = Usuario(
        nome="Lucas Ferreira",
        email="lucas.ferreira@storkerp.com.br",
        perfil="operador",
        taxa_hora=35.00,
        ativo=1,
        senha_hash="hashed_senha_exemplo",
        ultimo_acesso=agora,
        criado_em=agora
    )
    usuario.save()
    print(f"\n[INSERT] Usuário criado     → ID: {usuario.id} | {usuario.nome}")

    # ── SELECT ──────────────────────────────────────────────────────────
    usuario_db = Usuario.objects.get(email="lucas.ferreira@storkerp.com.br")
    print(f"[SELECT] Usuário encontrado → {usuario_db.nome} | Perfil: {usuario_db.perfil} | R$/h: {usuario_db.taxa_hora}")

    # ── UPDATE ──────────────────────────────────────────────────────────
    usuario_db.perfil = "supervisor"
    usuario_db.taxa_hora = 55.00
    usuario_db.save()
    print(f"[UPDATE] Perfil/taxa atualizados → {usuario_db.perfil} | R$/h: {usuario_db.taxa_hora}")

    # ── LISTAGEM ────────────────────────────────────────────────────────
    usuarios = Usuario.objects.filter(ativo=1).order_by("nome")
    print(f"[LIST]   Usuários ativos: {usuarios.count()}")
    for u in usuarios:
        print(f"         → [{u.id}] {u.nome} ({u.perfil}) | R$/h: {u.taxa_hora}")

    # ── DELETE ──────────────────────────────────────────────────────────
    usuario_db.delete()
    print(f"[DELETE] Usuário ID {usuario.id} removido.")


# ═══════════════════════════════════════════════════════════════════════
# CLASSE 3 — CENTRO DE TRABALHO
# Campos: codigo, descricao, overhead_pct, ativo, criado_em
# ═══════════════════════════════════════════════════════════════════════

def orm_centro_trabalho():
    print("\n" + "═" * 60)
    print("  CLASSE 3 — CENTRO DE TRABALHO")
    print("═" * 60)

    agora = timezone.now()

    # ── INSERT ──────────────────────────────────────────────────────────
    centro = CentroTrabalho(
        codigo="CT-SOLDA",
        descricao="Célula de Soldagem MIG/MAG",
        overhead_pct=12.50,
        ativo=1,
        criado_em=agora
    )
    centro.save()
    print(f"\n[INSERT] Centro criado     → ID: {centro.id} | {centro.descricao}")

    # ── SELECT ──────────────────────────────────────────────────────────
    centro_db = CentroTrabalho.objects.get(codigo="CT-SOLDA")
    print(f"[SELECT] Centro encontrado → {centro_db.descricao} | Overhead: {centro_db.overhead_pct}%")

    # ── UPDATE ──────────────────────────────────────────────────────────
    centro_db.overhead_pct = 18.75
    centro_db.save()
    print(f"[UPDATE] Overhead atualizado → {centro_db.overhead_pct}%")

    # ── LISTAGEM ────────────────────────────────────────────────────────
    centros = CentroTrabalho.objects.filter(ativo=1).order_by("codigo")
    print(f"[LIST]   Centros de trabalho ativos: {centros.count()}")
    for ct in centros:
        print(f"         → [{ct.codigo}] {ct.descricao} | Overhead: {ct.overhead_pct}%")

    # ── DELETE ──────────────────────────────────────────────────────────
    centro_db.delete()
    print(f"[DELETE] Centro '{centro.codigo}' removido.")


# ═══════════════════════════════════════════════════════════════════════
# CLASSE 4 — MÁQUINA
# Campos: codigo, descricao, tipo, taxa_horaria, status,
#         centro_trabalho (FK), operador (FK), criado_em
# ═══════════════════════════════════════════════════════════════════════

def orm_maquina():
    print("\n" + "═" * 60)
    print("  CLASSE 4 — MÁQUINA")
    print("═" * 60)

    agora = timezone.now()

    # Dependências temporárias
    centro = CentroTrabalho.objects.create(
        codigo="CT-USI-TMP", descricao="Usinagem Temp",
        overhead_pct=0.00, ativo=1, criado_em=agora
    )
    operador = Usuario.objects.create(
        nome="Operador CNC", email="op.cnc.tmp@storkerp.com.br",
        perfil="operador", taxa_hora=40.00, ativo=1, criado_em=agora
    )

    # ── INSERT ──────────────────────────────────────────────────────────
    maquina = Maquina(
        codigo="MAQ-FRESA-01",
        descricao="Fresadora CNC 5 Eixos",
        tipo="Usinagem",
        taxa_horaria=120.00,
        status="Ativa",
        centro_trabalho=centro,
        operador=operador,
        criado_em=agora
    )
    maquina.save()
    print(f"\n[INSERT] Máquina criada     → ID: {maquina.id} | {maquina.descricao}")

    # ── SELECT ──────────────────────────────────────────────────────────
    maquina_db = Maquina.objects.select_related("centro_trabalho", "operador").get(codigo="MAQ-FRESA-01")
    print(f"[SELECT] Máquina encontrada → {maquina_db.descricao} | Status: {maquina_db.status} | CT: {maquina_db.centro_trabalho.codigo}")

    # ── UPDATE ──────────────────────────────────────────────────────────
    maquina_db.status = "Manutenção"
    maquina_db.taxa_horaria = 0.00
    maquina_db.save()
    print(f"[UPDATE] Status atualizado  → {maquina_db.status} | Taxa: R$ {maquina_db.taxa_horaria}/h")

    # ── LISTAGEM ────────────────────────────────────────────────────────
    maquinas = Maquina.objects.select_related("centro_trabalho").order_by("codigo")
    print(f"[LIST]   Total de máquinas: {maquinas.count()}")
    for m in maquinas:
        ct = m.centro_trabalho.codigo if m.centro_trabalho else "—"
        print(f"         → [{m.codigo}] {m.descricao} | {m.status} | CT: {ct}")

    # ── DELETE ──────────────────────────────────────────────────────────
    maquina_db.delete()
    operador.delete()
    centro.delete()
    print(f"[DELETE] Máquina '{maquina.codigo}' e dependências removidas.")


# ═══════════════════════════════════════════════════════════════════════
# CLASSE 5 — PEÇA
# Campos: cliente (FK), codigo, descricao, unidade, tratamento (FK),
#         tratamento_custo_unitario, valor_unitario, observacoes,
#         ativo, criado_em, atualizado_em
# ═══════════════════════════════════════════════════════════════════════

def orm_peca():
    print("\n" + "═" * 60)
    print("  CLASSE 5 — PEÇA")
    print("═" * 60)

    agora = timezone.now()

    # Dependência temporária
    cliente = Cliente.objects.create(
        razao_social="Cliente Teste Peça",
        cnpj="11.222.333/0001-44",
        contato="Fulano", cargo="Comprador",
        email="fulano@pecateste.com", telefone="41 0000-1111",
        ativo=1, criado_em=agora, atualizado_em=agora
    )

    # ── INSERT ──────────────────────────────────────────────────────────
    peca = Peca(
        cliente=cliente,
        codigo="PC-FLANGE-050",
        descricao="Flange de Fixação DN50",
        unidade="PC",
        tratamento=None,
        tratamento_custo_unitario=None,
        valor_unitario=88.5000,
        observacoes="Material: ABNT 1045",
        ativo=1,
        criado_em=agora,
        atualizado_em=agora
    )
    peca.save()
    print(f"\n[INSERT] Peça criada        → ID: {peca.id} | {peca.descricao}")

    # ── SELECT ──────────────────────────────────────────────────────────
    peca_db = Peca.objects.select_related("cliente").get(cliente=cliente, codigo="PC-FLANGE-050")
    print(f"[SELECT] Peça encontrada    → {peca_db.descricao} | R$ {peca_db.valor_unitario} | Cliente: {peca_db.cliente.razao_social}")

    # ── UPDATE ──────────────────────────────────────────────────────────
    peca_db.valor_unitario = 95.0000
    peca_db.observacoes = "Material: ABNT 1045 — Revisado"
    peca_db.atualizado_em = timezone.now()
    peca_db.save()
    print(f"[UPDATE] Valor atualizado   → R$ {peca_db.valor_unitario}")

    # ── LISTAGEM ────────────────────────────────────────────────────────
    pecas = Peca.objects.filter(cliente=cliente, ativo=1).order_by("codigo")
    print(f"[LIST]   Peças do cliente '{cliente.razao_social}': {pecas.count()}")
    for p in pecas:
        print(f"         → [{p.codigo}] {p.descricao} | R$ {p.valor_unitario}")

    # ── DELETE ──────────────────────────────────────────────────────────
    peca_db.delete()
    cliente.delete()
    print(f"[DELETE] Peça '{peca.codigo}' e cliente temporário removidos.")


# ═══════════════════════════════════════════════════════════════════════
# CLASSE 6 — OPERAÇÃO
# Campos: peca (FK), sequencia, nome, maquina (FK), tratamento (FK),
#         tempo_min_peca, observacoes, ativo, criado_em
# Unique_together: (peca, sequencia)
# ═══════════════════════════════════════════════════════════════════════

def orm_operacao():
    print("\n" + "═" * 60)
    print("  CLASSE 6 — OPERAÇÃO")
    print("═" * 60)

    agora = timezone.now()

    # Dependências temporárias
    cliente = Cliente.objects.create(
        razao_social="Cliente Teste Operação",
        cnpj="55.666.777/0001-88",
        ativo=1, criado_em=agora, atualizado_em=agora
    )
    peca = Peca.objects.create(
        cliente=cliente, codigo="PC-EIXO-ORM",
        descricao="Eixo Cardan 300mm", unidade="PC",
        valor_unitario=210.0000, ativo=1,
        criado_em=agora, atualizado_em=agora
    )
    centro = CentroTrabalho.objects.create(
        codigo="CT-RET-TMP2", descricao="Retífica Temp",
        overhead_pct=8.00, ativo=1, criado_em=agora
    )
    operador = Usuario.objects.create(
        nome="Op. Retífica", email="retica.tmp@storkerp.com.br",
        perfil="operador", taxa_hora=38.00, ativo=1, criado_em=agora
    )
    maquina = Maquina.objects.create(
        codigo="MAQ-RET-TMP2", descricao="Retífica Cilíndrica",
        tipo="Usinagem", taxa_horaria=90.00, status="Ativa",
        centro_trabalho=centro, operador=operador, criado_em=agora
    )

    # ── INSERT ──────────────────────────────────────────────────────────
    operacao = Operacao(
        peca=peca,
        sequencia=10,
        nome="Torneamento Externo",
        maquina=maquina,
        tratamento=None,
        tempo_min_peca=8.50,
        observacoes="Tolerância ±0,05mm",
        ativo=1,
        criado_em=agora
    )
    operacao.save()
    print(f"\n[INSERT] Operação criada    → ID: {operacao.id} | Seq {operacao.sequencia}: {operacao.nome}")

    # ── SELECT ──────────────────────────────────────────────────────────
    op_db = Operacao.objects.select_related("peca", "maquina").get(peca=peca, sequencia=10)
    print(f"[SELECT] Operação encontrada → {op_db.nome} | {op_db.tempo_min_peca} min/pc | Máquina: {op_db.maquina.codigo}")

    # ── UPDATE ──────────────────────────────────────────────────────────
    op_db.tempo_min_peca = 6.25
    op_db.observacoes = "Tolerância ±0,05mm — Otimizado"
    op_db.save()
    print(f"[UPDATE] Tempo atualizado   → {op_db.tempo_min_peca} min/pc")

    # ── LISTAGEM ────────────────────────────────────────────────────────
    ops = Operacao.objects.filter(peca=peca, ativo=1).order_by("sequencia")
    print(f"[LIST]   Operações da peça '{peca.descricao}': {ops.count()}")
    for o in ops:
        maq = o.maquina.codigo if o.maquina else "—"
        print(f"         → [Seq {o.sequencia:02d}] {o.nome} | {o.tempo_min_peca} min/pc | Máq: {maq}")

    # ── DELETE ──────────────────────────────────────────────────────────
    op_db.delete()
    maquina.delete()
    operador.delete()
    centro.delete()
    peca.delete()
    cliente.delete()
    print(f"[DELETE] Operação e todas as dependências removidas.")


# ═══════════════════════════════════════════════════════════════════════
# CLASSE 7 — ORDEM DE PRODUÇÃO
# Campos: numero_op, cliente (FK), prioridade, status, data_criacao,
#         observacoes, criado_em, atualizado_em
# ═══════════════════════════════════════════════════════════════════════

def orm_ordem_producao():
    print("\n" + "═" * 60)
    print("  CLASSE 7 — ORDEM DE PRODUÇÃO")
    print("═" * 60)

    agora = timezone.now()

    # Dependência temporária
    cliente = Cliente.objects.create(
        razao_social="Indústria Alfa S.A.",
        cnpj="22.333.444/0001-55",
        contato="Diretor Industrial",
        email="industrial@alfa.com.br",
        telefone="41 5555-6666",
        ativo=1, criado_em=agora, atualizado_em=agora
    )

    # ── INSERT ──────────────────────────────────────────────────────────
    op = OrdemProducao(
        numero_op="OP-2026-ORM",
        cliente=cliente,
        prioridade="Alta",
        status="Aguardando",
        data_criacao=date.today(),
        observacoes="Entrega urgente — cliente VIP",
        criado_em=agora,
        atualizado_em=agora
    )
    op.save()
    print(f"\n[INSERT] OP criada          → ID: {op.id} | {op.numero_op} | Prioridade: {op.prioridade}")

    # ── SELECT ──────────────────────────────────────────────────────────
    op_db = OrdemProducao.objects.select_related("cliente").get(numero_op="OP-2026-ORM")
    print(f"[SELECT] OP encontrada      → {op_db.numero_op} | Status: {op_db.status} | Cliente: {op_db.cliente.razao_social}")

    # ── UPDATE ──────────────────────────────────────────────────────────
    op_db.status = "Em Produção"
    op_db.atualizado_em = timezone.now()
    op_db.save()
    print(f"[UPDATE] Status atualizado  → {op_db.status}")

    # ── LISTAGEM ────────────────────────────────────────────────────────
    ops_abertas = OrdemProducao.objects.filter(
        status__in=["Aguardando", "Em Produção"]
    ).select_related("cliente").order_by("-prioridade", "data_criacao")
    print(f"[LIST]   OPs abertas: {ops_abertas.count()}")
    for o in ops_abertas:
        cli = o.cliente.razao_social if o.cliente else "—"
        print(f"         → [{o.numero_op}] {o.status} | {o.prioridade} | {cli}")

    # ── DELETE ──────────────────────────────────────────────────────────
    op_db.delete()
    cliente.delete()
    print(f"[DELETE] OP '{op.numero_op}' e cliente temporário removidos.")


# ═══════════════════════════════════════════════════════════════════════
# CLASSE 8 — ITEM DA ORDEM DE PRODUÇÃO
# Campos: ordem_producao (FK), peca (FK), peca_codigo, peca_descricao,
#         quantidade, tratamento (FK), data_entrega_prevista,
#         data_entrega_real, valor_unitario, progresso, status,
#         nota_fiscal, observacoes, criado_em, atualizado_em
# ═══════════════════════════════════════════════════════════════════════

def orm_item_op():
    print("\n" + "═" * 60)
    print("  CLASSE 8 — ITEM DA ORDEM DE PRODUÇÃO")
    print("═" * 60)

    agora = timezone.now()

    # Dependências temporárias
    cliente = Cliente.objects.create(
        razao_social="Metalúrgica Beta Ltda",
        cnpj="33.444.555/0001-66",
        contato="Gerência", email="gerencia@beta.com.br",
        ativo=1, criado_em=agora, atualizado_em=agora
    )
    peca = Peca.objects.create(
        cliente=cliente, codigo="PC-BUCHA-ORM",
        descricao="Bucha de Bronze 25mm", unidade="PC",
        valor_unitario=32.5000, ativo=1,
        criado_em=agora, atualizado_em=agora
    )
    op = OrdemProducao.objects.create(
        numero_op="OP-2026-ITEM",
        cliente=cliente,
        prioridade="Normal",
        status="Aguardando",
        data_criacao=date.today(),
        criado_em=agora,
        atualizado_em=agora
    )

    # ── INSERT ──────────────────────────────────────────────────────────
    item = ItemOp(
        ordem_producao=op,
        peca=peca,
        peca_codigo=peca.codigo,
        peca_descricao=peca.descricao,
        quantidade=200,
        tratamento=None,
        data_entrega_prevista=date(2026, 6, 30),
        data_entrega_real=None,
        valor_unitario=peca.valor_unitario,
        progresso=0,
        status="Aguardando",
        nota_fiscal=None,
        observacoes="Lote inicial de produção",
        criado_em=agora,
        atualizado_em=agora
    )
    item.save()
    print(f"\n[INSERT] ItemOP criado      → ID: {item.id} | {item.quantidade}x {item.peca_codigo}")

    # ── SELECT ──────────────────────────────────────────────────────────
    item_db = ItemOp.objects.select_related("peca", "ordem_producao__cliente").get(pk=item.id)
    print(f"[SELECT] Item encontrado    → {item_db.quantidade}x {item_db.peca_descricao} | OP: {item_db.ordem_producao.numero_op}")

    # ── UPDATE (avança o progresso) ──────────────────────────────────────
    item_db.progresso = 50
    item_db.status = "Em Produção"
    item_db.atualizado_em = timezone.now()
    item_db.save()
    print(f"[UPDATE] Progresso          → {item_db.progresso}% | Status: {item_db.status}")

    # ── LISTAGEM ────────────────────────────────────────────────────────
    itens = ItemOp.objects.filter(
        ordem_producao=op
    ).select_related("peca").order_by("peca_codigo")
    print(f"[LIST]   Itens da OP '{op.numero_op}': {itens.count()}")
    for i in itens:
        print(f"         → [{i.peca_codigo}] {i.peca_descricao} | Qtd: {i.quantidade} | Progresso: {i.progresso}%")

    # ── DELETE ──────────────────────────────────────────────────────────
    item_db.delete()
    op.delete()
    peca.delete()
    cliente.delete()
    print(f"[DELETE] ItemOP e todas as dependências removidas.")


# ═══════════════════════════════════════════════════════════════════════
# EXECUÇÃO PRINCIPAL
# ═══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("\n" + "═" * 60)
    print("  STORK ERP — ORM COMPLETO (8 CLASSES)")
    print("  Baseado no models.py gerado pelo inspectdb")
    print("═" * 60)

    orm_cliente()           # Classe 1
    orm_usuario()           # Classe 2
    orm_centro_trabalho()   # Classe 3
    orm_maquina()           # Classe 4
    orm_peca()              # Classe 5
    orm_operacao()          # Classe 6
    orm_ordem_producao()    # Classe 7
    orm_item_op()           # Classe 8

    print("\n" + "═" * 60)
    print("  ✅ TODOS OS 8 ORMs EXECUTADOS COM SUCESSO!")
    print("═" * 60 + "\n")