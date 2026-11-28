#!/bin/sh
# Checks of one hidden-fix rebuild against its release (2026-11-26): page count, XMP title, decimal recount, pixels.
# usage: sh work/v211/hf_check.sh <name> <new.pdf> <release.pdf>
cd ./
n=$1; new=$2; old=$3; out=work/v211/hf_check_$n.txt
{
  echo "== $n: $new against $old"
  python -I -c "
import sys, re, pypdf
sys.stdout.reconfigure(encoding='utf-8')
for f in sys.argv[1:]:
    r = pypdf.PdfReader(f)
    x = r.trailer['/Root']['/Metadata'].get_object().get_data().decode('utf-8', 'ignore')
    t = re.findall(r'<rdf:li[^>]*>([^<]*)</rdf:li>', re.search(r'<dc:title>.*?</dc:title>', x, re.S).group(0))
    print(f, 'pages', len(r.pages), '| XMP dc:title', t, '| Info', r.metadata.get('/Title'))
" "$new" "$old"
  python -I tools/mathml_decimals.py "$new" | tail -3
  python -I tools/compare_pdf_pixels.py "$old" "$new" --dpi 100 | tail -6
  echo "pixel exit $?"
} > $out 2>&1
echo done >> $out
