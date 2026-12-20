cd /home/claude/site
python3 _src/build.py "/" . "index, follow, max-image-preview:large" | tail -1
python3 _src/redirections.py | tail -1
python3 _src/securite.py | tail -1
python3 _src/sitemap.py | tail -1
git diff -w --ignore-blank-lines --quiet -- projets/ && git checkout -- projets/
