# Do material ao render

## Escolha um caminho

- **Lyric video** — valide letra, mapa vocal e tipografia, depois escreva as cenas e transições. Use a marcação por palavra para ataques precisos.
- **Clipe filmado** — coloque lyrics em false e deixe cues vazio. Monte takes, continuidade, mix e cor. O áudio da câmera fica fora da exportação básica.
- **Animação ou híbrido** — construa poses, storyboard e cenas no motor que servir à obra. Importe renders como takes ou escreva visual.py. É possível criar imagem e animação 100% procedurais sem um único take.
- **Vídeo abstrato ou instrumental** — defina eventos sonoros relevantes e regras visuais. Não invente personagem, letra ou história.
- **Entrega específica** — preserve o pedido. Um Canvas, uma introdução ou um corte vertical não exigem produzir o clipe inteiro.

## Configuração

Depois de new e de copiar os arquivos, rode python -m studio scan faixa01. Confira qa/inventario.json. Não atribua arquivos pelo nome apenas. Edite projeto.json. Este exemplo é ilustrativo e precisa dos arquivos citados e de uma master de pelo menos oito segundos.

~~~json
{
  "title": "Título da obra",
  "artist": "Artista",
  "audio": "audio/master.wav",
  "font": "",
  "bpm": null,
  "beat_zero": 0,
  "lyrics": true,
  "scenes": [
    {"start": 0, "end": 3, "file": "usar/imagens/arte.png", "focus": 0.5},
    {"start": 3, "end": 8, "file": "usar/videos/take.mp4", "in": 1, "focus": 0.25}
  ],
  "cues": [
    {"start": 0.3, "end": 2.7, "text": "Primeiro verso", "words": [0.3, 1.15]},
    {"start": 3.1, "end": 5.6, "text": "Outra frase"}
  ]
}
~~~

- Use segundos absolutos com ponto decimal. Ordene cada lista sem sobreposição. A entrada pertence ao intervalo, a saída já inicia o próximo. O SRT usa o tempo relativo do corte.
- in é o ponto de entrada do arquivo de vídeo. Garanta mídia suficiente. focus é o foco horizontal de 0 a 1 no recorte que preenche a tela. O recorte vertical é centralizado. Faça planos diferentes para reenquadramento criativo.
- Nas lacunas o motor usa art. PNG com transparência é composto por cima da arte. Composição com múltiplos vídeos simultâneos, rotoscopia, máscaras, transições e câmera 3D requerem implementação criativa, por exemplo em Blender, FFmpeg ou um módulo adicional.
- A fonte vazia usa a fonte de diagnóstico. Para arte final indique usar/fontes/nome.ttf. Use duas linhas curtas com a sequência JSON de quebra de linha. A marcação words é opcional, uma entrada para cada palavra separada por espaço.
- bpm nulo desativa a grade. beat_zero localiza a primeira batida em segundos. Não use BPM para deduzir vogais. Para andamento variável implemente o mapa da skill music-map.

## Marcar a letra

Abra tools/marcar.html no navegador local. Escolha a master, cole uma linha por cartão, selecione frases ou palavras e clique em Preparar. Use M no ataque, F para encerrar antes de um silêncio, Z para desfazer. Baixe cues.json e peça ao agente para substituir apenas o valor de cues em projeto.json pelo array baixado. O marcador não transcreve e não envia a faixa. Revise os tempos, pois sua reação e a latência do áudio afetam a captura.

## Produzir

~~~sh
python -m studio render faixa01 --start 0 --end 8 --name piloto
python -m studio qa faixa01 --name piloto --start 2.3
python -m studio render faixa01 --wide --final --name horizontal_v01
python -m studio render faixa01 --final --name vertical_v01
~~~

Omitir start e end usa a duração inteira. O modo de prova usa 360×640, o final 1080×1920, e wide troca as dimensões. Saída a 30 fps, H.264 e AAC. O arquivo fonte não é alterado. Para fluxos que exigem outra cadência, entregue com o motor adequado. qa usa o tempo relativo ao MP4, gera folha geral, 12 quadros consecutivos, onda e metadados. No fim de um clipe curto pode haver menos quadros. Não confunda essas verificações com audição.

## Desenvolver uma linguagem própria

Edite somente o visual.py da obra. É código executável local, revise alterações antes de rodar. O motor usa a ordem abaixo.

1. art(size,t,beat) retorna uma imagem RGB para planos vazios ou fundo de imagens transparentes.
2. O motor carrega foto ou vídeo, se o plano especificar.
3. A função opcional compose(im,t,beat,scene,cfg) recebe o quadro composto, scene pode ser None. Retorne uma imagem PIL RGB do mesmo tamanho. Aqui entram personagens, movimentos, efeitos e intervenções sobre os takes.
4. caption(im,cue,t,beat,path) desenha in-place apenas se houver letra visível. Para letras que passam por trás do sujeito faça a composição em compose e substitua caption por uma função vazia.

Exemplo de teste de contrato, sem prescrever aparência:

~~~python
def compose(im, t, beat, scene, cfg):
    assert im.mode == 'RGB'
    return im
~~~

Para cenas complexas crie módulos no projeto, mantenha funções determinísticas por tempo e teste planos curtos com --start e --end. Se precisar de trilhas simultâneas e cenas com fps próprios, troque o motor sem abandonar briefing, referências e revisão.
