with open("image.jpeg", "rb") as f:
    jpeg_real = f.read()

pos_sos = jpeg_real.find(b"\xff\xda")
tamanho_cabecalho_sos = int.from_bytes(jpeg_real[pos_sos + 2 : pos_sos + 4], "big")
cabecalho_valido = jpeg_real[: pos_sos + 2 + tamanho_cabecalho_sos]

with open("dia2.md", "rb") as f:
    dados_md = f.read()

with open("letsgo.jpeg", "wb") as f:
    f.write(cabecalho_valido + dados_md + b"\xff\xd9")
