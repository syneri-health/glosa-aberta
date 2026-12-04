#!/usr/bin/env python3
"""Figuras do estudo (F1-F4). Lê SÓ os CSVs de results/tables/; nenhum número vem de outra fonte.
Rodar: python analysis/30_figuras.py
Saída: results/figures/f{1..4}_*.png (1080 px de largura, dpi 100)
Paleta: azul #2a78d6 (slot 1) e laranja #eb6834 (slot 2).
Fonte mínima dos rótulos principais: 18-20 pt a 100 dpi (= 25-28 px); rodapé 13 pt (= 18 px).
"""
import textwrap

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import pandas as pd

from _paths import TABLES as T, FIGURES as OUT
OUT.mkdir(parents=True, exist_ok=True)

BG, INK, INK2, MUTED, GRID = '#fcfcfb', '#0b0b0b', '#52514e', '#6f6e69', '#e3e2de'
AZUL, LARANJA = '#2a78d6', '#eb6834'
W, DPI = 10.8, 100
FONTE = ('Fonte: ANS, dados abertos TISS Hospitalar (republicação de 09/11/2026), eventos jan–dez/2025. '
         'Cobertura do TISS incompleta e variável por operadora.')
plt.rcParams.update({'text.parse_math': False, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.edgecolor': INK2,
                     'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK,
                     'figure.facecolor': BG, 'axes.facecolor': BG})


# ---------- formatação brasileira ----------
def _sep(s):  # 1,234.5 -> 1.234,5
    return s.replace(',', '#').replace('.', ',').replace('#', '.')


def pct(x, d=1):
    return _sep(f'{x * 100:,.{d}f}') + '%'


def inteiro(x):
    return _sep(f'{x:,.0f}')


def dec(x, d=1):
    return _sep(f'{x:,.{d}f}')


def reais(x):  # valor monetário em R$ com unidade legível
    a = abs(x)
    if a >= 1e9:
        return f'R$ {dec(x / 1e9)} bi'
    if a >= 1e6:
        return f'R$ {dec(x / 1e6, 0 if a >= 1e8 else 1)} mi'
    return f'R$ {inteiro(x)}'


def quebra(s, n):
    return '\n'.join(textwrap.wrap(s, n))


# ---------- moldura ----------
def nova(h, titulo, subtitulo, csv, n_tit=46, n_sub=74, n_rod=86):
    fig = plt.figure(figsize=(W, h), dpi=DPI)
    y = h - 0.3
    tt = quebra(titulo, n_tit)
    fig.text(0.04, y / h, tt, fontsize=24, fontweight='bold', va='top', ha='left', linespacing=1.15)
    y -= 0.46 * (tt.count('\n') + 1) + 0.25
    st = quebra(subtitulo, n_sub)
    fig.text(0.04, y / h, st, fontsize=16, va='top', ha='left', color=INK2, linespacing=1.2)
    y -= 0.34 * (st.count('\n') + 1) + 0.2
    rod = quebra(FONTE, n_rod) + '\n' + quebra('CSV de origem: ' + csv, n_rod)
    fig.text(0.04, 0.12 / h, rod, fontsize=14.5, va='bottom', ha='left', color=MUTED, linespacing=1.25)
    rod_h = 0.12 + 0.28 * (rod.count('\n') + 1) + 0.2
    return fig, y, rod_h  # y = topo livre (polegadas); rod_h = reserva do rodapé


def ax_in(fig, h, left, bottom, width, height):
    """eixo em polegadas (esq/base/largura/altura) contadas de baixo."""
    return fig.add_axes([left / W, bottom / h, width / W, height / h])


def limpa(ax, x_grid=True):
    for s in ('top', 'right', 'left'):
        ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color(GRID)
    ax.tick_params(axis='y', length=0)
    ax.tick_params(axis='x', length=0, labelsize=15)
    if x_grid:
        ax.xaxis.grid(True, color=GRID, lw=1)
        ax.set_axisbelow(True)


def salva(fig, nome):
    fig.savefig(OUT / nome, dpi=DPI, facecolor=BG)
    plt.close(fig)
    print('ok', nome)


# =====================================================================
# F1  erro de escala x taxa de glosa
# =====================================================================
def f1():
    q5 = pd.read_csv(T / 'q5_cenarios_taxa_glosa.csv')
    q2 = pd.read_csv(T / 'q2_classes_escala.csv')
    lim = pd.read_csv(T / 'D_limiares_informado.csv')
    g99 = pd.read_csv(T / 'D_eventos_ge1mi_glosa99.csv')
    c = {int(r.cenario.split()[0]): r for r in q5.itertuples()}
    f = lim[(lim.semestre == 'ano') & lim.corte.isin(['250_mil', '500_mil', '1_mi', '2_mi', '5_mi'])]
    lo, hi = f.taxa_glosa_valor.min(), f.taxa_glosa_valor.max()
    nlo, nhi = f.taxa_glosa_numero.min(), f.taxa_glosa_numero.max()
    t99 = g99[(g99.dimensao == 'total') & (g99.grupo == 'glosa99')].iloc[0]
    esc = q2[q2.evento_escala == True]  # noqa: E712
    ev_r2, gl_r2 = esc.eventos.sum(), esc.glosa.sum()
    ev_tot, gl_tot = c[0].eventos, c[0].glosa
    cen = [('Todos os eventos\n(bruto)', c[0].taxa_glosa_valor, None, c[0].taxa_glosa_eventos, None),
           ('Escopo painel ANS\n(eventos fechados)', c[3].taxa_glosa_valor, None, c[3].taxa_glosa_eventos, None),
           ('Principal\n(sem escala inválida)', c[1].taxa_glosa_valor, None, c[1].taxa_glosa_eventos, None),
           ('S1: principal sem\ninformado ≥ R$ 1 mi', c[4].taxa_glosa_valor, None, c[4].taxa_glosa_eventos, None),
           ('Principal, cortes de\nR$ 250 mil a 5 mi', lo, hi, nlo, nhi)]
    h = 13.9
    fig, top, rod = nova(h, f'Sem os valores extremos, a taxa de glosa em valor fica entre {pct(lo)} e {pct(hi)}; com eles, chega a {pct(c[1].taxa_glosa_valor)} (e {pct(c[0].taxa_glosa_valor)} no dado bruto)',
                         'Eventos de internação hospitalar do TISS aberto, 2025 (8,0 milhões de eventos); cinco tratamentos dos dados.',
                         'q5_cenarios_taxa_glosa.csv; q2_classes_escala.csv; D_limiares_informado.csv; D_eventos_ge1mi_glosa99.csv')
    ax = ax_in(fig, h, 3.3, rod + 5.25, 5.6, top - rod - 5.25 - 0.1)
    ys = list(range(len(cen)))[::-1]
    for y, (nome, v, v2, n1, n2) in zip(ys, cen):
        if v2 is None:
            ax.barh(y, v, height=0.58, color=AZUL, edgecolor=BG, lw=2)
            ax.text(v + 0.012, y + 0.1, pct(v), va='center', fontsize=20, fontweight='bold')
            ax.text(v + 0.012, y - 0.22, f'em número: {pct(n1)}', va='center', fontsize=14, color=INK2)
        else:
            ax.barh(y, v, height=0.58, color=AZUL, edgecolor=BG, lw=2)
            ax.barh(y, v2 - v, left=v, height=0.58, color=LARANJA, edgecolor=BG, lw=2)
            ax.text(v2 + 0.012, y + 0.1, f'{pct(v)} a {pct(v2)}', va='center', fontsize=20, fontweight='bold')
            ax.text(v2 + 0.012, y - 0.22, f'em número: {pct(n1)} a {pct(n2)}', va='center', fontsize=14, color=INK2)
    ax.set_yticks(ys)
    ax.set_yticklabels([x[0] for x in cen], fontsize=17)
    ax.set_xlim(0, 1.0)
    ax.set_xticks([0, .25, .5, .75, 1])
    ax.set_xticklabels(['0%', '25%', '50%', '75%', '100%'])
    limpa(ax)
    ax.set_xlabel('Glosa ÷ valor informado (ponderada por valor)', fontsize=14, labelpad=8)
    txt = ('Eventos com item em escala inválida\n(informado ≈ 1.000 vezes o pago):\n'
           f'{inteiro(ev_r2)} eventos = {pct(ev_r2 / ev_tot, 1)} do total, que respondem por\n'
           f'R$ {dec(gl_r2 / 1e9, 0)} bi de R$ {dec(gl_tot / 1e9, 0)} bi da glosa bruta ({pct(gl_r2 / gl_tot)}).\n'
           f'{inteiro(t99.n_eventos)} eventos ≥ R$ 1 mi com glosa ≥ 99% somam\n'
           f'{pct(t99.prop_glosa_do_principal, 0)} da glosa da população principal.')
    fig.text(0.05, (rod + 4.5) / h, txt, fontsize=16.5, va='top', ha='left', linespacing=1.4,
             bbox=dict(boxstyle='round,pad=0.55', fc='#f1efe9', ec=GRID))
    nota = ('A taxa em valor depende do tratamento dos valores extremos.\n'
            f'Em número: {pct(c[0].taxa_glosa_eventos)} (bruto), {pct(c[3].taxa_glosa_eventos)} (painel),\n'
            f'{pct(c[1].taxa_glosa_eventos)} (principal e S1); varia menos, mas não em qualquer corte.')
    fig.text(0.05, (rod + 1.3) / h, nota, fontsize=16, fontweight='bold', va='top', ha='left', linespacing=1.35)
    salva(fig, 'f1_qualidade_escala.png')
    return dict(lo=lo, hi=hi, nlo=nlo, nhi=nhi, n99=t99.n_eventos, p99=t99.prop_glosa_do_principal)


# =====================================================================
# F2  pago sem glosa x pago com glosa
# =====================================================================
def f2():
    b = pd.read_csv(T / 'B_resumo_executivo.csv')
    g = {(r.populacao, r.grupo): r for r in b.itertuples()}
    paineis = [('Eventos (volume)', 'volume_eventos', lambda v: inteiro(v), None),
               ('Valor informado: média', 'ticket_medio_informado', reais, None),
               ('Valor informado: mediana', 'mediana_informado', reais, None),
               ('Valor pago: média', 'ticket_medio_pago', reais, None),
               ('Valor pago: mediana', 'mediana_pago', reais, None)]
    h = 16.0
    fig, top, rod = nova(h, 'Eventos pagos com glosa têm valor informado e pago maiores que os pagos sem glosa',
                         'Eventos com valor pago maior que zero, internação hospitalar, 2025. Principal e S1 (sem informado ≥ R$ 1 mi).',
                         'B_resumo_executivo.csv')
    # legenda
    lg_y = top - 0.05
    fig.legend(handles=[Patch(fc=AZUL, ec=BG, label='Pago sem glosa'), Patch(fc=LARANJA, ec=BG, label='Pago com glosa'),
                        Patch(fc='#c9c8c2', ec=INK2, label='Principal (cheio)'),
                        Patch(fc='#c9c8c2', ec=INK2, hatch='///', label='S1 (hachurado)')],
               loc='upper left', bbox_to_anchor=(0.03, lg_y / h), ncol=2, frameon=False, fontsize=15,
               handlelength=1.4, columnspacing=1.5)
    top2 = top - 0.95
    area = top2 - rod
    ph = area / len(paineis)
    for i, (nome, col, f, _) in enumerate(paineis):
        base = top2 - (i + 1) * ph + 0.12
        ax = ax_in(fig, h, 2.0, base, 7.2, ph - 0.7)
        fig.text(0.04, (base + ph - 0.62) / h, nome, fontsize=19, fontweight='bold', va='bottom', ha='left')
        rows = [('sem', 'pago_sem_glosa', AZUL), ('com', 'pago_com_glosa', LARANJA)]
        ys, mx = [], 0
        for j, (_, grp, cor) in enumerate(rows[::-1]):
            for k, pop in enumerate(['principal', 's1']):
                y = j * 1.0 + (0.17 if k == 0 else -0.17)
                v = getattr(g[(pop, grp)], col)
                ax.barh(y, v, height=0.32, color=cor, edgecolor=INK2 if pop == 's1' else BG, lw=1,
                        hatch='///' if pop == 's1' else None)
                mx = max(mx, v)
        for j, (_, grp, cor) in enumerate(rows[::-1]):
            for k, pop in enumerate(['principal', 's1']):
                y = j * 1.0 + (0.17 if k == 0 else -0.17)
                v = getattr(g[(pop, grp)], col)
                ax.text(v + mx * 0.02, y, f(v), va='center', fontsize=15)
        ax.set_xlim(0, mx * 1.42)
        ax.set_ylim(-0.55, 1.55)
        ax.set_yticks([0, 1])
        ax.set_yticklabels(['Com glosa', 'Sem glosa'], fontsize=17)
        ax.set_xticks([])
        limpa(ax, x_grid=False)
        ax.spines['bottom'].set_visible(False)
    salva(fig, 'f2_pago_com_sem_glosa.png')
    return {k: {c[1]: getattr(g[k], c[1]) for c in paineis} for k in g if k[1] in ('pago_sem_glosa', 'pago_com_glosa') and k[0] in ('principal', 's1')}


# =====================================================================
# F3  taxa por porte e modalidade
# =====================================================================
ROT = {'GRANDE': 'Grande', 'MÉDIO': 'Médio', 'PEQUENO': 'Pequeno', 'SEM BENEFICIÁRIOS': 'Sem beneficiários',
       'Autogestão': 'Autogestão', 'Cooperativa Médica': 'Cooperativa médica', 'Filantropia': 'Filantropia',
       'Medicina De Grupo': 'Medicina de grupo', 'Seguradora Especializada Em Saúde': 'Seguradora especializada'}


def f3():
    b = pd.read_csv(T / 'B_taxas_glosa.csv')
    tot = b[b.recorte == 'total'].iloc[0]
    grupos = [('PORTE', 'Por porte da operadora'), ('NM_MODALIDADE', 'Por modalidade da operadora')]
    linhas = []
    for rec, tit in grupos:
        d = b[b.recorte == rec].sort_values('p_taxa_glosa_valor', ascending=False)
        linhas.append(('H', tit))
        for r in d.itertuples():
            linhas.append(('R', r))
    n = len(linhas)
    rh = 0.78
    h = 3.0 + n * rh + 2.7
    fig, top, rod = nova(h, 'A taxa de glosa em valor varia entre portes e modalidades, e cai quando se excluem os eventos de informado ≥ R$ 1 mi',
                         'Eventos de internação hospitalar, 2025, por porte e modalidade da operadora. Principal × S1; rótulos na ordem principal | S1.',
                         'B_taxas_glosa.csv', n_tit=46)
    fig.legend(handles=[Line2D([], [], marker='o', ls='', mfc=AZUL, mec=AZUL, ms=15, label='Principal'),
                        Line2D([], [], marker='D', ls='', mfc=LARANJA, mec=LARANJA, ms=13, label='S1 (sem informado ≥ R$ 1 mi)')],
               loc='upper left', bbox_to_anchor=(0.03, (top - 0.02) / h), ncol=1, frameon=False, fontsize=15)
    area_top = top - 0.95
    ax = ax_in(fig, h, 3.6, rod + 1.1, 5.5, area_top - rod - 1.1)
    ys = list(range(n))[::-1]
    for y, (k, r) in zip(ys, linhas):
        if k == 'H':
            ax.text(-0.64, y, r, transform=ax.get_yaxis_transform(), ha='left', va='center', fontsize=17,
                    fontweight='bold', color=INK2, clip_on=False)
            ax.axhline(y - 0.5, color=GRID, lw=1)
            continue
        p, s = r.p_taxa_glosa_valor, r.s1_taxa_glosa_valor
        ax.plot([min(p, s), max(p, s)], [y, y], color='#b9b8b2', lw=3, zorder=1)
        ax.scatter([p], [y], s=230, color=AZUL, zorder=3, edgecolor=BG, lw=2)
        ax.scatter([s], [y], s=190, color=LARANJA, marker='D', zorder=3, edgecolor=BG, lw=2)
        if abs(p - s) < 0.03:
            ax.text(max(p, s) + 0.008, y, f'{pct(p)} | {pct(s)}', va='center', fontsize=14.5)
        else:
            hi, lo = (p, s) if p > s else (s, p)
            ax.text(hi + 0.008, y, pct(hi), va='center', fontsize=14.5)
            ax.text(lo - 0.008, y, pct(lo), va='center', ha='right', fontsize=14.5)
        ax.text(-0.02, y, f'{ROT[r.valor_recorte]}', transform=ax.get_yaxis_transform(), ha='right', va='center',
                fontsize=17, clip_on=False)
        ax.text(1.04, y, pct(r.p_taxa_glosa_numero, 0), transform=ax.get_yaxis_transform(), ha='left', va='center',
                fontsize=16, color=INK2)
    ax.text(1.04, n - 0.35, 'Em\nnúmero', transform=ax.get_yaxis_transform(), ha='left', va='bottom', fontsize=13, color=INK2)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xlim(0, 0.22)
    ax.set_yticks([])
    ax.set_xticks([0, .05, .10, .15, .20])
    ax.set_xticklabels(['0%', '5%', '10%', '15%', '20%'])
    limpa(ax)
    ax.set_xlabel('Taxa de glosa em valor (glosa ÷ informado)', fontsize=14)
    fig.text(0.04, (rod + 0.05) / h,
             f'Total: {pct(tot.p_taxa_glosa_valor)} (principal) e {pct(tot.s1_taxa_glosa_valor)} (S1) em valor; '
             f'{pct(tot.p_taxa_glosa_numero)} em número.', fontsize=14, color=INK2, va='bottom')
    salva(fig, 'f3_taxa_porte_modalidade.png')
    return b


# =====================================================================
# F4  curva ABC critério 1
# =====================================================================
CURTO = {('63', '031'): 'Diárias, taxas e gases (grupo 031)', ('63', '029'): 'Materiais e OPME (grupo 029)',
         ('63', '030'): 'Medicamentos (grupo 030)', ('63', '009'): 'Medicina laboratorial (grupo 009)',
         ('00', 'TABELA PROPRIA'): 'Tabela própria da operadora (sem código TUSS)',
         ('22', '10102019'): 'Visita hospitalar (internado)',
         ('22', '10104020'): 'Intensivista em UTI (plantão 12 h)',
         ('22', '31309054'): 'Cesariana',
         ('22', '31102360'): 'Ureterorrenolitotripsia a laser',
         ('22', '31403034'): 'Denervação de faceta articular',
         ('22', '31005497'): 'Colecistectomia videolaparoscópica',
         ('22', '10104011'): 'Intensivista diarista (por dia)'}


def rot4(tab, cod):
    if (tab, cod) in CURTO:
        return CURTO[(tab, cod)]
    if tab == '98':
        return f'Pacote da operadora ({cod})'
    raise KeyError((tab, cod))


def f4():
    d = pd.read_csv(T / 'C_02_top50.csv', dtype={'tabela': str, 'codigo': str})
    d = d[d.curva == 'c1_com'].sort_values('posto').head(15)
    c4 = pd.read_csv(T / 'C_04b_top10_entram_saem.csv', dtype={'tabela': str, 'codigo': str})
    s = c4[(c4.curva == 'c1_com') & (c4.cenario_comparado == 'sem_trat_sem63') & c4.posto_sem_trat.notna()].sort_values('posto_sem_trat').head(5)
    c01 = pd.read_csv(T / 'C_01_classes.csv')
    tot_s = c01[(c01.curva == 'c1_com') & (c01.cenario == 'sem_trat_sem63')].total_valor_positivo.iloc[0]
    tot_p = c01[(c01.curva == 'c1_com') & (c01.cenario == 'principal')].total_valor_positivo.iloc[0]
    n = len(d)
    h = 19.9
    fig, top, rod = nova(h, 'Nas internações com glosa, 4 chaves reúnem 61,0% do valor informado nos itens',
                         f'Itens de eventos com glosa (principal, {reais(tot_p)} informados), por valor informado, 2025. Chave = tabela + código.',
                         'C_02_top50.csv (curva c1_com); C_04b_top10_entram_saem.csv; C_01_classes.csv', n_tit=46)
    area_top = top - 0.1
    # painel A
    fig.legend(handles=[Patch(fc=AZUL, label='% do valor da chave'), Line2D([], [], color=LARANJA, lw=3, marker='o', label='% acumulado')],
               loc='upper left', bbox_to_anchor=(0.03, area_top / h), ncol=2, frameon=False, fontsize=14.5)
    a_h = n * 0.62
    a_bot = area_top - 0.6 - a_h
    ax = ax_in(fig, h, 4.7, a_bot, 5.7, a_h)
    ys = list(range(n))[::-1]
    ax.barh(ys, d.pct_valor, height=0.62, color=AZUL, edgecolor=BG, lw=2, label='% do valor da chave')
    ax.plot(d.pct_acum, ys, color=LARANJA, lw=3, marker='o', ms=9, mec=BG, mew=2, zorder=3, label='% acumulado')
    labs = []
    for y, r in zip(ys, d.itertuples()):
        lab = quebra(f'{r.posto}. {rot4(r.tabela, r.codigo)}', 30)
        labs.append(lab)
        t = f'{reais(r.valor)} · {pct(r.pct_valor)}'
        if r.posto == 1:
            ax.text(r.pct_valor - 0.012, y, f'{reais(r.valor)}', va='center', ha='right', fontsize=13.5, color='white', fontweight='bold')
        else:
            ax.text(r.pct_valor + 0.01, y, reais(r.valor), va='center', fontsize=13.5)
    for r, y in zip(d.itertuples(), ys):
        if r.posto in (2, 4, 15):
            ax.text(r.pct_acum + 0.015, y, pct(r.pct_acum), va='center', fontsize=15, fontweight='bold')
    ax.set_yticks(ys)
    ax.set_yticklabels(labs, fontsize=13.5, linespacing=1.0)
    ax.set_xlim(0, 0.85)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xticks([0, .2, .4, .6, .8])
    ax.set_xticklabels(['0%', '20%', '40%', '60%', '80%'])
    limpa(ax)
    ax.set_xlabel('% do valor informado em itens de eventos com glosa', fontsize=13)
    # nota
    ny = a_bot - 1.0
    nota = quebra('A glosa está no evento, não no item; o gráfico mostra onde está o valor cobrado nas internações que tiveram glosa.', 58)
    fig.text(0.04, ny / h, nota, fontsize=15.5, fontweight='bold', va='top', linespacing=1.3)
    ny -= 0.33 * (nota.count('\n') + 1) + 0.35
    # painel B
    fig.text(0.04, ny / h, quebra(f'Sem tabela própria, pacotes e grupos da tabela 63 ({reais(tot_s)} informados): 5 maiores chaves', 52),
             fontsize=15.5, fontweight='bold', va='top', linespacing=1.25)
    ny -= 0.75
    bh = 5 * 0.55
    ax2 = ax_in(fig, h, 4.7, ny - bh, 5.0, bh)
    ys2 = list(range(5))[::-1]
    mx = s.valor_sem_trat.max()
    ax2.barh(ys2, s.valor_sem_trat, height=0.62, color=AZUL, edgecolor=BG, lw=2)
    for y, r in zip(ys2, s.itertuples()):
        ax2.text(r.valor_sem_trat + mx * 0.02, y, reais(r.valor_sem_trat), va='center', fontsize=13.5)
    ax2.set_yticks(ys2)
    ax2.set_yticklabels([quebra(f'{int(r.posto_sem_trat)}. {rot4(r.tabela, r.codigo)}', 30) for r in s.itertuples()], fontsize=13.5, linespacing=1.0)
    ax2.set_xlim(0, mx * 1.6)
    ax2.set_xticks([])
    limpa(ax2, x_grid=False)
    ax2.spines['bottom'].set_visible(False)
    salva(fig, 'f4_abc_criterio1.png')
    return d, s, tot_s, tot_p


# =====================================================================
# F5  TISS x PDA 057 por porte e semestre
# =====================================================================
def f5():
    e = pd.read_csv(T / 'E_comparacao.csv')
    e = e[(e.recorte == 'porte') & e.porte.isin(['GRANDE', 'MÉDIO', 'PEQUENO'])]
    ordem = [(p_, per) for p_ in ['GRANDE', 'MÉDIO', 'PEQUENO'] for per in ['2025-01', '2025-02']]
    linhas = []
    for p_, per in ordem:
        r = e[(e.porte == p_) & (e.periodo == per)].iloc[0]
        linhas.append((f"{ROT[p_]} · {'1º' if per.endswith('01') else '2º'} sem.",
                       r.tiss_taxa_glosa_valor_escopo_painel_s1 / 100, r.tiss_taxa_glosa_valor_escopo_painel / 100,
                       r.mediana_inicial / 100, r.mediana_final / 100))
    n = len(linhas)
    rh = 1.05
    h = 3.9 + 1.3 + n * rh + 1.0 + 1.2
    vs1 = [l[1] for l in linhas]
    vpd = [v for l in linhas for v in (l[3], l[4])]
    fig, top, rod = nova(h, f'Por porte e semestre, a taxa do TISS (escopo painel S1) vai de {pct(min(vs1))} a {pct(max(vs1))}; a mediana do PDA 057, de {pct(min(vpd))} a {pct(max(vpd))}',
                         'Unidades diferentes: TISS = taxa ponderada por valor de eventos de internação; PDA 057 = mediana entre operadoras, '
                         'guias de todos os tipos segundo a ficha (inferência: inclui ambulatorial). Não são diretamente comparáveis.',
                         'E_comparacao.csv', n_tit=46, n_sub=74)
    mk = [Line2D([], [], marker='o', ls='', mfc=AZUL, mec=AZUL, ms=14, label='TISS, escopo painel S1'),
          Line2D([], [], marker='o', ls='', mfc=BG, mec=AZUL, mew=2.5, ms=14, label='TISS, escopo painel (com ≥ R$ 1 mi)'),
          Line2D([], [], marker='s', ls='', mfc=LARANJA, mec=LARANJA, ms=13, label='PDA 057, mediana, glosa inicial'),
          Line2D([], [], marker='D', ls='', mfc=BG, mec=LARANJA, mew=2.5, ms=12, label='PDA 057, mediana, glosa final')]
    fig.legend(handles=mk, loc='upper left', bbox_to_anchor=(0.03, (top - 0.02) / h), ncol=1, frameon=False, fontsize=14.5,
               labelspacing=0.5)
    area_top = top - 1.75
    ax = ax_in(fig, h, 2.6, rod + 0.9, 7.6, area_top - rod - 0.9)
    ys = list(range(n))[::-1]
    for y, (lab, s1, pn, pi, pf) in zip(ys, linhas):
        XM = 0.12
        ax.plot([min(pi, pf, s1), min(max(pn, s1), XM)], [y, y], color='#d3d2cc', lw=3, zorder=1)
        ax.scatter([pi], [y], s=190, marker='s', color=LARANJA, zorder=3, edgecolor=BG, lw=1.5)
        ax.scatter([pf], [y], s=170, marker='D', facecolor=BG, edgecolor=LARANJA, lw=2.5, zorder=4)
        if pn <= XM:
            ax.scatter([pn], [y], s=260, marker='o', facecolor=BG, edgecolor=AZUL, lw=2.8, zorder=3)
        else:
            ax.scatter([XM - 0.002], [y], s=260, marker='>', facecolor=BG, edgecolor=AZUL, lw=2.8, zorder=3, clip_on=False)
            ax.text(XM - 0.006, y + 0.3, f'{pct(pn)} →', ha='right', va='center', fontsize=13, color=INK2)
        ax.scatter([s1], [y], s=200, marker='o', color=AZUL, zorder=5, edgecolor=BG, lw=1.5)
        ax.text(-0.015, y + 0.12, lab, transform=ax.get_yaxis_transform(), ha='right', va='center', fontsize=16)
        ax.text(0.01, y - 0.37, f'TISS {pct(s1)} (com ≥ R$ 1 mi: {pct(pn)})  ·  PDA {pct(pi)} inicial, {pct(pf)} final',
                transform=ax.get_yaxis_transform(), ha='left', va='center', fontsize=13, color=INK2)
    ax.set_ylim(-0.7, n - 0.4)
    ax.set_xlim(0, 0.12)
    ax.set_yticks([])
    ax.set_xticks([0, .02, .04, .06, .08, .10, .12])
    ax.set_xticklabels(['0%', '2%', '4%', '6%', '8%', '10%', '12%'])
    limpa(ax)
    ax.set_xlabel('Taxa de glosa (%)', fontsize=14)
    salva(fig, 'f5_tiss_vs_pda057.png')
    return linhas


if __name__ == '__main__':
    r1 = f1()
    r2 = f2()
    r3 = f3()
    r4 = f4()
    r5 = f5()
    for l in r5: print(l)
    print(r1)
