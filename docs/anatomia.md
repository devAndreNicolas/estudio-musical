# Protocolo de anatomia e movimento

## Antes do desenho
Faça uma prancha por personagem. Use como régua uma medida visível na referência, como distância entre ombro e cotovelo. Meça a vista atual, distinguindo comprimento real e projeção em perspectiva. Registre comprimento do pé, posição dos maléolos, larguras de joelho, panturrilha e tornozelo, ângulo do quadril e inclinação do chão. Não imponha um cânone à pessoa, ao estilo ou ao corpo.

1. Trace a linha de ação e as direções da caixa torácica e da bacia. Indique lados próximo e distante. No rosto use eixo central e arco dos olhos em perspectiva.
2. Marque articulações com pontos e ligue os ossos. Esboce mãos com palma em bloco, polegar em oposição e dedos em leque. Em punhos fechados confira onde cada dedo desaparece.
3. Modele volumes como sólidos com seções transversais. Na perna, diferencie o trecho mais retilíneo da tíbia e o arco posterior da panturrilha. Observe que o volume afina rumo ao tendão e ao tornozelo. Localize calcanhar, bola do pé e dedos. Construa calçado ao redor do mesmo pé.
4. Faça primeiro o corpo oculto. Vista a roupa por cima, com pontos de suspensão, compressão e folga. Se levantar uma manga, use o mesmo braço e preserve o punho. Nunca troque o desenho de uma parte visível no meio da cena sem transição intencional.

## Como usar o rig
Rode `python -m studio rig NOME`. A folha qa/apoios.png é um **estudo técnico em 2D**. O traço vermelho assinala apoio. A função joint em studio/rig.py resolve quadril → joelho → tornozelo ou ombro → cotovelo → pulso. Recebe as duas extremidades, comprimentos no plano e lado de flexão. Inverter side muda a solução. Escolha o lado com base na vista, mantenha-o estável. Um alvo fora do alcance dispara erro. Reposicione raiz ou alvo em vez de alongar o osso.

## Teste de movimento
| Sintoma | Verifique primeiro | Intervenção mínima |
|---|---|---|
| Pé escorregando | Contato no mundo depois de descontar a câmera | Trave a âncora e recalcule o joelho |
| Membro de borracha | Distâncias entre juntas e deformação da pele | Fixe comprimentos antes de refazer contorno |
| Perna quebra ao parar | Direção da dobra e velocidade das últimas poses | Redistribua o tempo e preserve a pose estável |
| Pernas idênticas e rígidas | Qual perna carrega o peso | Separe apoio e perna livre conforme referência |
| Sandália ou mão dupla | Resíduo da camada antiga e crossfade | Reconstrua o fundo e componha cada parte uma vez |
| Volume pulsa | Seções transversais e foreshortening | Compare silhuetas em poses adjacentes |
| Cabelo ou saia atravessa corpo | Profundidade e pontos fixos | Separe frente e costas e restrinja colisões |

Para uma parada, experimente mapear tempo normalizado u em 1−(1−u)² na chegada e u² na saída. Case a velocidade com o restante da passada. Em repouso respeite a pose. Movimento constante não é obrigação. Em ponta de pé, gire o calçado ao redor do apoio correto. Se o estilo pedir exagero deliberado, registre o desvio na ficha.

Compare quadros antes, durante e depois da oclusão. Estude a sequência em tamanho pequeno, depois no recorte da junta. Para realismo 3D, a verificação de comprimentos pertence ao espaço do rig, não aos pixels projetados.
