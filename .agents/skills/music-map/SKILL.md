---
name: music-map
description: "Analisar master, estrutura, groove, duração e acentos antes do storyboard em projetos audiovisuais. Use quando esse trabalho for solicitado."
---

# Analisar master, estrutura, groove, duração e acentos antes do storyboard

## Preparar

Use ffprobe para confirmar canais e duração. Marque primeiro pulso, anacruse, compassos, pausas, refrões e viradas. Valide o BPM no começo, meio e fim, incluindo alternativas em metade e dobro.

## Executar

Use beat = (t - beat_zero) * bpm / 60 apenas em andamento estável. Com rubato ou mudanças, anote eventos reais em roteiro/musica.csv e interpole entre marcas vizinhas. Separe instrumentação, eventos da voz e momentos de silêncio.

## Conferir e entregar

Entregue mapa em segundos absolutos da master. Confira pelo menos um ataque próximo de cada mudança. Se não puder ouvir, identifique a medição como estimativa.
