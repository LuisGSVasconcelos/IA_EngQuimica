#!/usr/bin/env bash
# instalar-hook.sh — instala o verificador de sincronia como hook de pre-push.
#
# Depois disso, `git push` só passa se os decks estiverem de acordo com os
# planos. É o que garante que a correção feita no plano chegue ao deck — e que
# ninguém consiga publicar um deck editado à mão sem avisar.
#
#   ./ferramentas/instalar-hook.sh            # instala
#   ./ferramentas/instalar-hook.sh --remover  # desinstala
set -uo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HOOK="$RAIZ/.git/hooks/pre-push"

if [ "${1:-}" = "--remover" ]; then
    rm -f "$HOOK"; echo "hook removido"; exit 0
fi

cat > "$HOOK" <<'HOOKEOF'
#!/usr/bin/env bash
# Gerado por ferramentas/instalar-hook.sh
RAIZ="$(git rev-parse --show-toplevel)"
PLANOS="${IAI_PLANOS:-$(cd "$RAIZ/.." && pwd)/IAI_Aulas}"
# git-bash entrega caminho MSYS (/c/...); o python nativo precisa de C:\...
if command -v cygpath >/dev/null 2>&1; then
    PLANOS="$(cygpath -w "$PLANOS")"
fi

echo "== verificando sincronia plano -> deck =="

# escolhe um python que consiga importar python-pptx (teste real, nao caminho)
PY=""
for c in "${IAI_PYTHON:-}" \
         "$RAIZ/.venv/Scripts/python.exe" "$RAIZ/.venv/bin/python" \
         "/c/PIDs_local/.venv/Scripts/python.exe" \
         "C:/PIDs_local/.venv/Scripts/python.exe" \
         "$RAIZ/../PIDs_local/.venv/Scripts/python.exe" \
         "$(command -v python3 2>/dev/null)" "$(command -v python 2>/dev/null)"; do
    [ -z "$c" ] && continue
    if "$c" -c "import pptx" >/dev/null 2>&1; then PY="$c"; break; fi
done

if [ -z "$PY" ]; then
    echo "AVISO: nenhum python com python-pptx encontrado — verificacao IGNORADA."
    echo "Instale (pip install python-pptx) ou defina IAI_PYTHON=/caminho/python.exe"
    exit 0
fi

"$PY" "$RAIZ/ferramentas/verificar_sincronia.py" --planos "$PLANOS"
if [ $? -ne 0 ]; then
    echo
    echo "PUSH BLOQUEADO: o deck diverge do plano de aula."
    echo "Rode:  \"$PY\" ferramentas/compatibilizar_decks.py --todas --planos \"$PLANOS\""
    echo "Para publicar mesmo assim:  git push --no-verify"
    exit 1
fi
HOOKEOF

chmod +x "$HOOK"
echo "hook instalado em .git/hooks/pre-push"
echo "ele usa IAI_PLANOS se definido; padrao: $(cd "$RAIZ/.." && pwd)/IAI_Aulas"
