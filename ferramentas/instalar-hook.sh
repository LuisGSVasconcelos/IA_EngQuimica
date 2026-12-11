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

echo "== verificando sincronia plano -> deck =="

PY=""
for c in "$RAIZ/.venv/Scripts/python.exe" "$RAIZ/.venv/bin/python" python; do
    command -v "$c" >/dev/null 2>&1 && { PY="$c"; break; }
    [ -x "$c" ] && { PY="$c"; break; }
done
[ -z "$PY" ] && { echo "python nao encontrado; hook ignorado"; exit 0; }

"$PY" "$RAIZ/ferramentas/verificar_sincronia.py" --planos "$PLANOS"
if [ $? -ne 0 ]; then
    echo
    echo "PUSH BLOQUEADO: o deck diverge do plano de aula."
    echo "Rode:  python ferramentas/compatibilizar_decks.py --todas --planos \"$PLANOS\""
    echo "Para publicar mesmo assim:  git push --no-verify"
    exit 1
fi
HOOKEOF

chmod +x "$HOOK"
echo "hook instalado em .git/hooks/pre-push"
echo "ele usa IAI_PLANOS se definido; padrao: $(cd "$RAIZ/.." && pwd)/IAI_Aulas"
