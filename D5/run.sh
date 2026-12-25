curl -fsSL https://arxiv.org/src/1601.07541v3 -o es.tgz
python3 audit.py es.tgz > register
sha256sum register
