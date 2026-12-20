# Estúdio aberto • vídeo musical

Template de projeto para o Antigravity. Comece com uma música, uma ideia ou uma pasta de takes. A obra escolhe a técnica. Aqui ficam o método, as ferramentas de prova e [23 skills](docs/skills.md). Nenhuma identidade artística vem pré-aprovada.

## Abrir e começar

Extraia o ZIP inteiro, incluindo a pasta oculta .agents. Abra **a pasta que contém AGENTS.md** como projeto no Antigravity. Você pode anexar arquivos ao chat se a interface permitir ou arrastá-los para a pasta local. Cole este pedido.

> Leia AGENTS.md e docs/skills.md. Crie um projeto novo chamado faixa01, prepare o ambiente e me mostre onde colocar os arquivos. Se eu já tiver enviado anexos, organize os que puder acessar. Quero [lyric video / videoclipe / híbrido] para [destino]. Use [arquivos] na obra e [arquivos] só como referência de [traço, movimento, iluminação ou outro]. Desenvolva a direção a partir da faixa. Escolha as skills necessárias. Faça um piloto com áudio que teste a ideia mais difícil e revise o MP4. Não reaproveite a aparência da prova técnica.

Se preferir, crie a pasta projetos/faixa01 por comando antes de abrir o chat. Use outro nome por música. Cada projeto tem configuração, código, mídias e versões independentes. Para um repositório por lançamento, extraia uma nova cópia do ZIP ou clone o bundle.

## Instalação local

Python 3.10+ e FFmpeg com FFprobe, libx264 e AAC disponíveis no PATH. Não há API ou serviço pago obrigatório para o render básico. O uso do próprio agente depende do seu plano. O único pacote Python é Pillow. As demais tecnologias são opcionais.

Windows PowerShell, na raiz, com os pré-requisitos instalados:

~~~powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m studio doctor
.\.venv\Scripts\python.exe -m studio new faixa01
~~~

Nos comandos abaixo substitua python por .\.venv\Scripts\python.exe se não ativou o ambiente. Alternativa para Linux/macOS:

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m studio doctor
python -m studio new faixa01
~~~

Links oficiais de instalação: [Python](https://www.python.org/downloads/) e [FFmpeg](https://ffmpeg.org/download.html). O comando doctor verifica os binários e o encoder. O comando new não sobrescreve um projeto existente.

## Onde colocar as coisas

Todos os caminhos desta tabela são relativos a projetos/faixa01/.

| Pasta ou arquivo | O que colocar |
|---|---|
| audio/ | Master WAV, MP3 ou outro áudio aceito pelo FFmpeg |
| letra/letra.txt | Letra na grafia definitiva |
| usar/imagens/ | Fotografias, artes, desenhos, recortes PNG, WebP, JPEG |
| usar/videos/ | Takes de câmera, clipes, animações e planos de apoio |
| usar/fontes/ | Arquivos TTF ou OTF disponíveis para a obra |
| referencias/estilo/ | Exemplo visual que guia o trabalho |
| referencias/anatomia/ | Pose, proporções, ângulos e vestuário |
| referencias/movimento/ | Caminhada, dança, gesto ou câmera |
| roteiro/brief.md | Direção, como adaptar cada arquivo e o que preservar |
| projeto.json | Master, planos, letra e marcações |
| visual.py | Motor visual específico da obra, editável pelo agente |
| saidas/ e qa/ | Arquivos gerados e inspeções |

Por exemplo, para animar um personagem de uma ilustração anexada, coloque a arte em usar/imagens e um vídeo do gesto em referencias/movimento. Peça ao agente para projetar o rig, construir o que fica atrás das partes móveis e conferir as poses com a imagem fornecida. Se quiser apenas estudar o estilo da arte, guarde-a em referencias/estilo. Arquivos de referência não entram diretamente no render básico. O agente deve criar as camadas e a ação.

## Prova rápida independente de material pessoal

~~~sh
python -m studio demo prova
python -m studio render prova
python -m studio qa prova
python -m studio rig prova
python -m unittest discover -s tests -v
~~~

A demo usa tom sintético baixo, texto de teste e fundo neutro. Serve para testar exportação e marcações. A prancha do rig é separada do vídeo. Para o trabalho artístico siga o [guia de produção](docs/producao.md), o [protocolo anatômico](docs/anatomia.md) e a [revisão](docs/revisao.md).

## Git e privacidade

O ZIP é o conteúdo da árvore Git. Para começar um histórico novo rode git init -b main. Para restaurar o commit original, baixe também o bundle e rode em uma pasta vazia:

~~~sh
git clone estudio-musical.bundle meu-estudio
~~~

Por padrão o Git ignora projetos/ inteiro, inclusive código específico, letras, arquivos brutos e renders. **Faça backup privado de projetos/**. O Git desse template guarda só ferramentas compartilhadas. Para versionar um lançamento crie um repositório privado separado, examine os arquivos antes de subir e não inclua masters nem referências pessoais por engano. As ferramentas do template funcionam localmente. Um agente conectado pode processar contexto remotamente conforme suas configurações.

[Documentação de skills do Antigravity](https://antigravity.google/docs/skills/). Se o ambiente não descobrir skills automaticamente, peça a leitura direta de AGENTS.md e dos arquivos indicados no mapa.
