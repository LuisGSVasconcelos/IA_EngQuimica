# -*- coding: utf-8 -*-
"""compatibilizar_decks.py — funde os dois acervos de slides em um só.

PROBLEMA
    Existiam duas familias de deck para a mesma aula: a do professor (gerada
    do plano .md, 24-44 telas) e a publicada no repositorio (projetada a mao,
    7-12 telas). Corrigir uma nunca alcancava a outra.

SOLUCAO
    O deck projetado passa a ser a BASE (design preservado, telas intactas) e
    o plano entra como CAMADA GERADA: um slide de roteiro e um de referencias,
    ambos escritos pelo script a partir do plano.

    Consequencia: o conteudo corrigivel deixou de existir escrito a mao dentro
    do .pptx. Corrigir a bibliografia no plano e regenerar e o unico caminho
    para mudar o deck — logo, a correcao sempre chega aos dois lados.
    `verificar_sincronia.py` prova isso e falha se divergirem.

USO
    python ferramentas/compatibilizar_decks.py --aula 20 --planos ../IAI_Aulas
    python ferramentas/compatibilizar_decks.py --todas --planos ../IAI_Aulas
"""
import re, os, copy, glob, argparse
from pptx import Presentation
from pptx.text.text import _Paragraph
from pptx.util import Pt

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SLIDES = os.path.join(RAIZ, 'slides')


def limpar_md(s):
    """Remove marcacao markdown: **x**, *x*, `x`, [txt](url), e asteriscos orfaos."""
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)
    anterior = None
    while anterior != s:                       # negrito e italico podem estar aninhados
        anterior = s
        s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
        s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'\1', s)
    s = s.replace('*', '').replace('`', '')
    return re.sub(r'\s+', ' ', s).strip()


# ------------------------------------------------------------------ plano ---
def ler_plano(caminho):
    s = open(caminho, encoding='utf-8').read()

    m = re.search(r'^#\s+Plano de Aula:\s*(.+)$', s, re.M)
    titulo = limpar_md(m.group(1)) if m else ''

    roteiro = []
    for ln in s.splitlines():
        mh = re.match(r'^###\s+(\d+)\.\s+(.*)$', ln)
        if not mh:
            continue
        num, resto = int(mh.group(1)), mh.group(2)
        mm = re.search(r'\(\s*(\d+)\s*min', resto)
        corte = len(resto)
        if mm:
            corte = min(corte, mm.start())
        if '—' in resto:
            corte = min(corte, resto.index('—'))
        roteiro.append((num, limpar_md(resto[:corte]), int(mm.group(1)) if mm else None))

    bib = []
    mb = re.search(r'^##\s+Bibliografia.*?$(.*?)(?=^##\s|\Z)', s, re.M | re.S)
    if mb:
        for ln in mb.group(1).splitlines():
            t = ln.strip()
            if not t.startswith(('-', '*')):
                continue
            if set(t) <= set('-*_ ') or t.startswith(('- [ ]', '- [x]')):
                continue
            v = limpar_md(t.lstrip('-* '))
            if len(v) > 12:
                bib.append(v)

    matriz = {}
    mm2 = re.search(r'^##\s+Matriz Pedagógica(.*?)(?=^##\s)', s, re.M | re.S)
    if mm2:
        for ln in mm2.group(1).splitlines():
            if ln.startswith('|'):
                c = [limpar_md(x) for x in ln.strip('|').split('|')]
                if len(c) >= 2 and c[0] and set(c[0]) - set('-: '):
                    matriz[c[0]] = c[1]

    return {'titulo': titulo, 'roteiro': roteiro, 'bib': bib, 'matriz': matriz,
            'arquivo': os.path.basename(caminho)}


# ---------------------------------------------------------------- pptx ------
def clonar(prs, idx):
    """Duplica a tela idx no fim do deck, preservando shapes e estilo."""
    nova = prs.slides.add_slide(prs.slide_layouts[6])
    for sh in list(nova.shapes):
        sh._element.getparent().remove(sh._element)
    for sh in prs.slides[idx].shapes:
        nova.shapes._spTree.append(copy.deepcopy(sh._element))
    return nova


def caixa(slide, y_alvo, tipo_pref=17):
    cands = [sh for sh in slide.shapes
             if sh.has_text_frame and abs(sh.top / 914400 - y_alvo) < 0.25]
    if not cands:
        return None
    cands.sort(key=lambda sh: (abs(sh.top / 914400 - y_alvo), sh.shape_type != tipo_pref))
    return cands[0]


def escolher_template(prs):
    """Slide com estrutura de titulo + corpo (nao a tela de encerramento)."""
    melhor, nota_max = len(prs.slides) - 1, -1
    for i, s in enumerate(prs.slides):
        tit = any(sh.has_text_frame and abs(sh.top / 914400 - 0.8) < 0.25 for sh in s.shapes)
        corpo = any(sh.has_text_frame and abs(sh.top / 914400 - 2.0) < 0.35
                    and sh.height / 914400 > 1.5 for sh in s.shapes)
        nota = (2 if tit else 0) + (2 if corpo else 0) + len(s.shapes) / 100.0
        if nota > nota_max:
            melhor, nota_max = i, nota
    return melhor


def remover_geradas(prs):
    """Remove as telas geradas por este script, para a geração ser idempotente."""
    lst = prs.slides._sldIdLst
    removidas = 0
    for i in range(len(prs.slides) - 1, -1, -1):
        s = prs.slides[i]
        titulo = ''
        c = caixa(s, 0.80)
        if c is not None:
            titulo = c.text_frame.text.strip()
        if titulo.startswith('Roteiro —') or titulo.lower() == 'referências':
            rId = lst[i].rId
            prs.part.drop_rel(rId)
            lst.remove(lst[i])
            removidas += 1
    return removidas


def preencher(tf, linhas, tam=None, prefixo=''):
    modelo = copy.deepcopy(tf.paragraphs[0]._p)
    corpo = tf._txBody
    ps = corpo.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}p')
    for p in ps[1:]:
        corpo.remove(p)
    tf.paragraphs[0].text = ''
    for i, ln in enumerate(linhas or ['']):
        p = tf.paragraphs[0]._p if i == 0 else copy.deepcopy(modelo)
        if i > 0:
            corpo.append(p)
        par = _Paragraph(p, tf)
        par.text = (prefixo + ln) if ln else ''
        for r in par.runs:
            if tam:
                r.font.size = Pt(tam)


def preparar_tela(prs, template_idx):
    """Clona a tela-modelo e deixa apenas titulo, linha de acento e uma caixa
    de texto limpa de 10,3" de largura.

    Sem isto, decks com layout de cartoes trazem o cartao do slide clonado —
    e a referencia e escrita dentro de uma caixa de 2,5", onde nao cabe.
    """
    from pptx.util import Inches, Pt as _Pt
    from pptx.dml.color import RGBColor

    s = clonar(prs, template_idx)
    tit = caixa(s, 0.80)
    e_tit = tit._element if tit is not None else None

    # cor do texto: herda do titulo (deck escuro -> branco; deck claro -> tinta)
    cor = RGBColor(0x1F, 0x2A, 0x37)
    if tit is not None and tit.text_frame.paragraphs[0].runs:
        try:
            c = tit.text_frame.paragraphs[0].runs[0].font.color.rgb
            if c is not None and (c[0] + c[1] + c[2]) / 3 > 170:
                cor = RGBColor(0xFF, 0xFF, 0xFF)
        except Exception:
            pass

    for sh in list(s.shapes):
        y = sh.top / 914400
        h = sh.height / 914400
        manter = (sh._element is e_tit) or (1.25 < y < 1.75 and h < 0.25)
        if not manter:
            sh._element.getparent().remove(sh._element)

    box = s.shapes.add_textbox(Inches(1.5), Inches(2.0), Inches(10.3), Inches(4.4))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = ''
    r.font.size = _Pt(16)
    r.font.color.rgb = cor
    if tit is not None and tit.text_frame.paragraphs[0].runs:
        r.font.name = tit.text_frame.paragraphs[0].runs[0].font.name
    return s, tit, box


# -------------------------------------------------------------- montagem ----
def montar(numero, planos_dir, saida=None, verboso=True):
    cand = [x for x in glob.glob(os.path.join(planos_dir, f'Plano_Aula_{numero}_*.md'))
            if '_v1_' not in x]
    if not cand:
        raise SystemExit(f'plano da aula {numero} nao encontrado em {planos_dir}')
    plano = ler_plano(cand[0])

    deck = glob.glob(os.path.join(SLIDES, f'Aula_{numero}_*.pptx'))
    if not deck:
        return {'aula': numero, 'pulado': 'sem deck (aula de laboratorio)'}
    deck = deck[0]
    prs = Presentation(deck)
    remover_geradas(prs)
    template = escolher_template(prs)

    em_sala = sum(mn for _, _, mn in plano['roteiro'] if mn)
    s1, tit1, corpo1 = preparar_tela(prs, template)
    if tit1 is None or corpo1 is None:
        raise SystemExit(f'aula {numero}: deck sem estrutura de titulo/corpo')
    tit1.text_frame.text = f'Roteiro — {em_sala} min em sala'
    linhas = [f'{nom} — {mn} min' if mn else nom for _, nom, mn in plano['roteiro']]
    linhas.append(f'Total em sala: {em_sala} min')
    preencher(corpo1.text_frame, linhas, tam=16, prefixo='▸  ')

    if plano['bib']:
        s2, tit2, corpo2 = preparar_tela(prs, template)
        tit2.text_frame.text = 'Referências'
        preencher(corpo2.text_frame, plano['bib'], tam=9, prefixo='▸  ')

    if plano['matriz']:
        prs.slides[0].notes_slide.notes_text_frame.text = (
            'MATRIZ PEDAGÓGICA\n' +
            '\n'.join(f'{k}: {v}' for k, v in plano['matriz'].items()))

    destino = saida or deck
    prs.save(destino)
    saida_d = {'aula': numero, 'arquivo': os.path.basename(destino), 'telas': len(prs.slides),
               'bib': len(plano['bib']), 'blocos': len(plano['roteiro']), 'em_sala': em_sala}
    if verboso:
        print(f"  [{numero}] {saida_d['arquivo']}: {saida_d['telas']} telas "
              f"({saida_d['blocos']} blocos, {saida_d['em_sala']} min, {saida_d['bib']} refs)")
    return saida_d


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--aula')
    ap.add_argument('--todas', action='store_true')
    ap.add_argument('--planos', default=None,
                    help='pasta dos Plano_Aula_NN_*.md (padrao: professor/planos)')
    ap.add_argument('--out-dir', default=None, help='grava em outra pasta (teste)')
    a = ap.parse_args()

    planos = None
    for c in (a.planos, os.environ.get('IAI_PLANOS'),
              os.path.join(RAIZ, 'professor', 'planos'),
              os.path.join(RAIZ, '..', 'IAI_Aulas')):
        if c and os.path.isdir(c):
            planos = os.path.abspath(c)
            break
    if planos is None:
        raise SystemExit('pasta de planos nao encontrada: passe --planos ou defina IAI_PLANOS')

    aulas = [a.aula] if a.aula else [f'{i:02d}' for i in range(1, 31)]
    for n in aulas:
        saida = None
        if a.out_dir:
            alvo = glob.glob(os.path.join(SLIDES, f'Aula_{n}_*.pptx'))
            if alvo:
                os.makedirs(a.out_dir, exist_ok=True)
                saida = os.path.join(a.out_dir, os.path.basename(alvo[0]))
        try:
            r = montar(n, planos, saida)
            if r.get('pulado'):
                print(f'  [{n}] pulado: {r["pulado"]}')
        except SystemExit as e:
            print(f'  [{n}] ERRO: {e}')
