"""Junta index.html e a pasta modelo em um arquivo só: treino-de-ouvido.html (abre sem internet e sem servidor)."""
from pathlib import Path

raiz = Path(__file__).parent
modelo = raiz / "modelo"
partes = {"core": "tf-core.js", "webgl": "tf-webgl.js", "vocals": "vocals.txt",
          "drums": "drums.txt", "bass": "bass.txt", "other": "other.txt"}

pagina = (raiz / "index.html").read_text(encoding="utf-8")
extra = "<!-- Separador: Spleeter, licença MIT\n" + (modelo / "LICENCA.txt").read_text(encoding="utf-8") + "\n-->"
for nome, arquivo in partes.items():
    extra += f'<script type="text/plain" id="emb-{nome}">{(modelo / arquivo).read_text(encoding="utf-8")}</script>\n'
i = pagina.rindex("</body>")
saida = raiz / "treino-de-ouvido.html"
saida.write_text(pagina[:i] + extra + pagina[i:], encoding="utf-8")
print("Pronto:", saida, round(saida.stat().st_size / 1e6), "MB")
