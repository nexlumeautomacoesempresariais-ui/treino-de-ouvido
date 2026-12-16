# Treino de ouvido

Site em português para aprender som: aulas, gincana de ligar equipamentos, equalizador, mesa digital, medição e testes. Roda inteiro no navegador, sem servidor próprio.

## Abas

- **Início**: abre uma música ou multipista (arquivos soltos ou ZIP) e separa voz, bateria, baixo e outros.
- **Aulas**: 83 aulas e 14 desafios de montagem.
- **Equalizador**: seis faixas, com gráfico ao vivo.
- **Mesa**: 16 canais, fones dos músicos, microfones e o treino de bagunçar e consertar.
- **Medir**: espectro, espectrograma, função de transferência, atraso, eco e nível.
- **Testes**: ouvido, conhecimento e prova de 20 perguntas.

## Como abrir

Abrir `index.html` direto funciona, menos a separação de músicas, que precisa de servidor:

```
python -m http.server 8000
```

Depois, acesse `http://localhost:8000` no Chrome.

Para gerar um arquivo único, que funciona com dois cliques:

```
python montar.py
```

O `treino-de-ouvido.html` gerado tem cerca de 53 MB e fica fora do Git.

## Arquivos

- `index.html`: o site todo (HTML, CSS e JavaScript).
- `modelo/`: pesos do separador, convertidos para 8 bits, e o TensorFlow.js.
- `montar.py`: gera o arquivo único.

## Limites

- A separação precisa de WebGL e aceita até 8 minutos.
- Microfone só funciona em `https`, `localhost` ou no arquivo aberto no computador.
- O progresso fica salvo só no navegador de cada pessoa.

## Créditos

- Separação: [Spleeter](https://github.com/deezer/spleeter), da Deezer, licença MIT (`modelo/LICENCA.txt`).
- [TensorFlow.js](https://github.com/tensorflow/tfjs) 4.22.0, licença Apache 2.0.
