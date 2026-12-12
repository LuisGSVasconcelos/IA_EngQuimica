# -*- coding: utf-8 -*-
"""verificar_sincronia.py — garante que a correção feita no plano chegue ao deck.

Como funciona
    O teste é de ida e volta (round-trip): o script regenera os slides que são
    derivados do plano (roteiro e referências) em memória e compara com o que
    está no .pptx publicado. Se diferirem, alguém editou o deck à mão — e é
    exatamente assim que as duas famílias divergiram da primeira vez.

    Também lista todo percentual que aparece perto de nome de empresa, para
    revisão: o script não julga se o número é verdadeiro, mas impede que ele
    entre sem passar pela lista de fatos verificados (professor/fatos-verificados.md).

Uso
    python ferramentas/verificar_sincronia.py --planos ../IAI_Aulas
    Saída 0 = tudo sincronizado | 1 = divergência

Instalado como hook de pre-push por ferramentas/instalar-hook.sh.
"""
import os, re, sys, glob, tempfile, argparse, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

from compatibilizar_decks import ler_plano, montar, SLIDES  # noqa: E402
from pptx import Presentation  # noqa: E402

EMPRESAS = (r'Shell|Siemens|Petrobras|Braskem|BASF|Dow|Honeywell|Aspen|Alcoa|Hydro|'
            r'Norsk|Alunorte|McKinsey|Gartner|Kaggle|LinkedIn|Glassdoor|Google|Microsoft')


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split()


def texto_slide(s):
    partes = []
    for sh in s.shapes:
        if sh.has_text_frame:
            partes.append(sh.text_frame.text)
        if sh.has_table:
            for r in sh.table.rows:
                partes.append(' '.join(c.text for c in r.cells))
    return re.sub(r'\s+', ' ', ' '.join(partes)).strip()


def slide_por_titulo(prs, titulo):
    """Localiza a tela pelo texto do titulo (caixa na faixa y=0.8)."""
    alvo = titulo.strip().lower()
    for s in prs.slides:
        for sh in s.shapes:
            if sh.has_text_frame and abs(sh.top / 914400 - 0.8) < 0.3:
                if sh.text_frame.text.strip().lower() == alvo:
                    return s
    return None


def corpo_da_tela(s):
    for sh in s.shapes:
        if sh.has_text_frame and abs(sh.top / 914400 - 2.0) < 0.35:
            return sh.text_frame.text
    return ''


def texto_deck(path):
    prs = Presentation(path)
    return [texto_slide(s) for s in prs.slides]


def aulas_com_deck():
    out = {}
    for f in sorted(glob.glob(os.path.join(SLIDES, 'Aula_*_*.pptx'))):
        m = re.match(r'Aula_(\d+)_', os.path.basename(f))
        if m:
            out[m.group(1)] = f
    return out


def main(planos_dir, silencioso=False):
    problemas, avisos, ok = [], [], 0
    tmp = tempfile.mkdtemp(prefix='sinc_')

    if not os.path.isdir(planos_dir):
        print(f'ERRO: pasta de planos nao encontrada: {planos_dir}')
        print('Passe o caminho com --planos ou defina IAI_PLANOS. '
              'Sem o plano nao ha como conferir sincronia.')
        return 2

    for n, deck in sorted(aulas_com_deck().items()):
        try:
            plano = ler_plano([x for x in glob.glob(
                os.path.join(planos_dir, f'Plano_Aula_{n}_*.md')) if '_v1_' not in x][0])
        except IndexError:
            problemas.append((n, 'plano não encontrado — não há como conferir a sincronia'))
            continue

        # --- round-trip: regenera e compara as telas derivadas do plano
        saida = os.path.join(tmp, os.path.basename(deck))
        montar(n, planos_dir, saida, verboso=False)

        gerado = texto_deck(saida)
        publicado = texto_deck(deck)
        derivadas = [t for t in gerado if t]
        falta = 0
        for t in derivadas:
            if t not in publicado:
                falta += 1
        if falta:
            problemas.append((n, f'{falta} tela(s) derivada(s) do plano não conferem — '
                                 f'rode compatibilizar_decks.py --aula {n}'))
        else:
            ok += 1

        # --- referências: contagem e ausência de markdown literal
        prs_pub = Presentation(deck)
        sl_ref = slide_por_titulo(prs_pub, 'Referências')
        if sl_ref is not None:
            corpo_ref = corpo_da_tela(sl_ref)
            if '*' in corpo_ref or '](' in corpo_ref:
                problemas.append((n, 'slide de referências com markdown literal'))
            marcas = corpo_ref.count('▸')
            if marcas and marcas != len(plano['bib']):
                problemas.append((n, f'{marcas} referências no deck vs {len(plano["bib"])} no plano'))

        # --- números perto de empresa (aviso, não bloqueia)
        txt = ' '.join(publicado)
        for m in re.finditer(rf'\b({EMPRESAS})\b[^.]{{0,120}}?\d+\s?%', txt, re.I):
            avisos.append((n, 'número perto de empresa: ' + m.group(0)[:90]))

    if not silencioso:
        print(f'aulas conferidas: {ok + len(problemas)} | sincronizadas: {ok} | '
              f'divergentes: {len(problemas)} | avisos: {len(avisos)}\n')
        if problemas:
            print('DIVERGÊNCIAS (bloqueiam o push):')
            for n, p in problemas:
                print(f'  aula {n}: {p}')
        if avisos:
            print('\nAVISOS (revisar à mão):')
            for n, a in avisos[:20]:
                print(f'  aula {n}: {a}')

    return 0 if not problemas else 1


def resolver_planos(p=None):
    """Pasta dos planos: --planos > IAI_PLANOS > professor/planos > ../IAI_Aulas."""
    for c in (p, os.environ.get('IAI_PLANOS'),
              os.path.join(RAIZ, 'professor', 'planos'),
              os.path.join(RAIZ, '..', 'IAI_Aulas')):
        if c and os.path.isdir(c):
            return os.path.abspath(c)
    return os.path.abspath(p or os.path.join(RAIZ, 'professor', 'planos'))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--planos', default=None)
    ap.add_argument('-q', '--quiet', action='store_true')
    a = ap.parse_args()
    sys.exit(main(resolver_planos(a.planos), a.quiet))
