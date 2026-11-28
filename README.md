<p align="center"><img src="logo/mini-16x9-preto.png" alt="mini" width="640"></p>

# mini-brand

Arquivos oficiais da marca **mini**: wordmark em vetor, desenho de construção e o guia de marca.

- Guia de marca v0.1: [guia/GUIA-DE-MARCA.md](guia/GUIA-DE-MARCA.md) · [versão editável](https://claude.ai/artifact/EpriFWVeAotNXYmFvFUhkg)

## Regras rápidas

- Use sempre o arquivo do wordmark; nunca digite "mini" em uma fonte.
- Use apenas duas cores: preto `#000000` e off-white `#F2F2F2`. A versão principal é off-white sobre preto.
- Área de proteção: 2M em todos os lados (M = espessura da haste). *Proposta.*
- Tamanho mínimo: 72 px de largura em tela, 16 mm em impressão. *Proposta.*
- Não distorça, não gire, não arredonde os pingos e não mude o espaçamento.

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `logo/` | `mini-wordmark-claro` (off-white, para fundos escuros), `mini-wordmark-escuro` (preto, para fundos claros), ambos em SVG e PNG com fundo transparente; `mini-16x9-preto` (composição 1792 × 1008 igual à arte original) |
| `guia/` | Guia de marca em Markdown e suas imagens: construção (desenho de linhas), área de proteção, versões e usos incorretos, em SVG e PNG |
| `fonte/` | Scripts que geram todos os SVGs a partir das medidas |
| `referencia/` | Arte original gerada pelo Grok e a ficha "mini wordmark and typeface" |

## Como regenerar os arquivos

Os SVGs são gerados por código a partir das medidas em `fonte/build.py`. Para mudar uma medida, edite esse arquivo e rode:

```sh
python3 fonte/gen_svgs.py      # logo/ e guia/ (construção, área de proteção)
python3 fonte/gen_extra.py     # guia/ (versões, usos incorretos)
sh fonte/exportar-png.sh       # PNGs (requer rsvg-convert)
python3 fonte/verificar.py     # compara o vetor com a arte original (requer numpy e Pillow)
```

O vetor atual coincide em 97,5% da área com a arte original.
