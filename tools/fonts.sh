#!/usr/bin/env bash
# Arial is the drawing font (style ICS = arial.ttf). Where Arial is not installed (CI runners), alias the
# metric-compatible Liberation Sans under Arial's file names so ezdxf renders with Arial metrics instead of
# substituting DejaVu Sans (different metrics -> TXT-006 MEDIUM). Rebuilds ezdxf's font cache. No fallback.
set -euo pipefail
if fc-list : file | grep -qi '/arial\.ttf'; then echo "Arial installed"; else
  D="$HOME/.fonts"; mkdir -p "$D"
  for p in "arial.ttf:Regular" "arialbd.ttf:Bold" "ariali.ttf:Italic" "arialbi.ttf:Bold Italic"; do
    f=$(fc-match -f '%{file}' "Liberation Sans:style=${p#*:}")
    case "$f" in *LiberationSans*) ln -sf "$f" "$D/${p%%:*}";; *) echo "ERROR: Liberation Sans missing (apt-get install fonts-liberation)"; exit 1;; esac
  done
  echo "Arial aliased to Liberation Sans in $D"
fi
python -c "from ezdxf.fonts import fonts; fonts.build_system_font_cache()"
python -c "
from ezdxf.fonts import fonts
f = fonts.font_manager.get_font_face('arial.ttf')
assert fonts.font_manager.has_font('arial.ttf') and f.family in ('Arial', 'Liberation Sans'), f
print('ezdxf arial.ttf ->', f.family)"
