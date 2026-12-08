import os, json, hashlib, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
key = open(os.path.expanduser("~/.secrets/chitalnya_key")).read().strip()
k = hashlib.sha256((key + "|chitalnya-books").encode()).digest()
a = AESGCM(k)
os.makedirs('out/books', exist_ok=True)
def enc(data: bytes, path):
    iv = os.urandom(12); open(path, 'w').write(base64.b64encode(iv + a.encrypt(iv, data, None)).decode())
for f in sorted(os.listdir('private')):
    enc(open('private/' + f, 'rb').read(), 'out/books/' + f[:-3] + '.enc')
seed = json.load(open('private/_seed.json'))  # personal data, never committed
enc(json.dumps(seed, ensure_ascii=False).encode(), 'out/books/_seed.enc')
print(os.listdir('out/books'))
