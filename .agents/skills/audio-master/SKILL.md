---
name: audio-master
description: "Substituir master, preservar sincronia, mixar efeitos e verificar áudio em projetos audiovisuais. Use quando esse trabalho for solicitado."
---

# Substituir master, preservar sincronia, mixar efeitos e verificar áudio

## Preparar

Mantenha a master imutável. Antes de trocar compare duração, silêncio inicial e três ataques distantes. Offset constante pede deslocamento dos cues. Deriva ou estrutura diferente exigem realinhamento por seção.

## Executar

Use gravações originais para sincronizar performance. Ao usar FFmpeg mapeie as faixas explicitamente. Se só trocar áudio e a imagem estiver aprovada, prefira -c:v copy. Para áudio AAC compatível e idêntico use -c:a copy quando viável.

## Conferir e entregar

Compare áudio decodificado, picos e duração. Não declare identidade de bytes após recodificação. Verifique silêncio, clipe, duplicação de voz e início/fim. Efeitos e mudanças de loudness precisam estar previstos no pedido.
