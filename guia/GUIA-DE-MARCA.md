# mini — Guia de marca v0.1

28 nov 2026 · versão editável: [doc no Claude](https://claude.ai/artifact/EpriFWVeAotNXYmFvFUhkg)

## Sobre este guia

Este guia define como o wordmark **mini** é desenhado, aplicado e protegido. É a versão 0.1: o ponto de partida do manual de marca, montado a partir da arte original e da ficha "mini wordmark and typeface" (em `referencia/`).

Cada regra traz um status:

- **Decidido**: vem da ficha original ou da arte de referência.
- **Proposta**: definido neste guia para fechar uma lacuna; vale como padrão até ser aprovado ou trocado.

A arte de referência é a imagem gerada pelo Grok (1792 × 1008 px). O vetor oficial é o redesenho geométrico descrito em Construção.

## Arquitetura de marca

mini é o nome guarda-chuva (decidido). O wordmark desta arte pertence à direção pública e mais expressiva da marca; as outras frentes têm regras próprias.

```mermaid
flowchart TD
    mini["mini<br/>nome guarda-chuva"]
    pub["Marca pública<br/>usa este wordmark<br/>direção expressiva"]
    id["mini-ID<br/>serviço de identidade independente"]
    plat["Plataforma interna<br/>design claro e escuro atual"]
    reg["Registry"]
    ws["Workspace"]
    mini --> pub
    mini --> id
    mini --> plat
    plat --> reg
    plat --> ws
```

mini-ID continua como serviço de identidade independente. Registry e Workspace são seções da plataforma interna, que mantém o design claro e escuro que já existe.

## Wordmark

O wordmark é a palavra **mini** em caixa baixa, em uma sem serifa geométrica muito pesada, com pingos quadrados nos dois "i". Ele é o único símbolo da marca nesta versão; não há ícone separado.

**Origem (decidido).** O Grok gerou a arte a partir de prompts de texto: letras minúsculas, geométricas, espaçamento preciso e bordas nítidas. Nenhuma fonte foi carregada, e os pingos quadrados foram pedidos de propósito. Por isso o wordmark não é "Inter" nem "Gotham" digitado: é um desenho próprio.

**Como as letras se comportam (decidido).**

- O "m" largo e o "n" compacto têm a mesma haste reta à esquerda e ombros arredondados que nascem de um corte na haste.
- Todas as hastes e os pingos têm a mesma espessura: é o módulo M do sistema.
- Os pingos são retângulos de cantos vivos, quase quadrados.
- Os três espaços entre letras são iguais, o que dá um ritmo constante à palavra.

**Versões (decidido para a negativa, proposta para a positiva).** A versão principal é a negativa: off-white sobre preto, como na arte original. A positiva, preto sobre off-white, serve para fundos claros e impressão. Não há versão colorida.

![Versão negativa e versão positiva](mini-versoes.png)

**Escala em telas de abertura (decidido em D01).** Na tela de abertura do produto, o wordmark ocupa de 12% a 20% da menor dimensão da tela; o valor exato sai de testes em aparelhos reais. A arte original (61% da menor dimensão) define a silhueta e o peso, não a escala.

## Construção

O vetor oficial é um redesenho geométrico da arte original: hastes retas, pingos retangulares e arcos feitos de meias-elipses. Comparado pixel a pixel com a arte, ele coincide em 97,5% da área; as diferenças são bordas de 1 px. O único ajuste foi igualar os três espaços entre letras em 25 px (o último media 26).

Todas as medidas estão na escala de referência (wordmark com 612 px de largura). O módulo **M** é a espessura da haste, 49 px.

| Elemento | Medida (px) | Em módulos |
| --- | --- | --- |
| Largura total | 612 | 12,5 M |
| Altura total (topo do pingo até a linha de base) | 224 | 4,6 M |
| Altura-x (topo da haste até a linha de base) | 165 | 3,4 M |
| Overshoot dos arcos acima da altura-x | 3 | — |
| Haste e largura do pingo | 49 | 1 M |
| Altura do pingo | 42 | 0,86 M |
| Respiro entre pingo e haste | 17 | 0,35 M |
| Espaço entre letras | 25 | 0,5 M |
| Largura do m / i / n / i | 270 / 49 / 169 / 49 | — |
| Contraformas do m / n | 61 e 62 / 71 | — |

Os arcos são duas meias-elipses com o mesmo centro e raio vertical de 70 px. A metade esquerda é mais larga que a direita, por isso o ponto mais alto do arco fica um pouco à esquerda do centro da letra. As contraformas usam elipses menores, com o topo 44 px abaixo do topo dos arcos.

![Desenho de construção com linhas de guia, elipses e medidas](mini-construcao.png)

## Área de proteção e tamanho mínimo

**Área de proteção (proposta): 2M em todos os lados.** Nenhum texto, borda ou imagem entra nesse espaço. Na escala de referência são 98 px; em qualquer tamanho, são duas espessuras de haste. A medida vem do próprio desenho, então não precisa de régua.

![Área de proteção de 2M](mini-area-de-protecao.png)

**Tamanho mínimo (proposta).**

| Meio | Largura mínima | Haste resultante |
| --- | --- | --- |
| Tela | 72 px | cerca de 6 px |
| Impressão | 16 mm | cerca de 1,3 mm |

Com 72 px, o espaço entre letras já tem cerca de 3 px e o respiro do pingo cerca de 2 px; abaixo disso a palavra começa a empastar. O valor de tela precisa ser confirmado em aparelhos reais, junto com o teste de D01.

## Cores

A marca usa duas cores: preto e um off-white levemente acinzentado. Os valores foram medidos na arte original; a proposta é adotá-los como cores oficiais.

| Nome | HEX | RGB | Uso |
| --- | --- | --- | --- |
| Preto mini | #000000 | 0, 0, 0 | Fundo da versão negativa; letras da positiva |
| Off-white mini | #F2F2F2 | 242, 242, 242 | Letras da versão negativa; fundo da positiva |

O contraste entre as duas é de 18,8:1, bem acima do mínimo de 4,5:1 da WCAG para texto. O azul que aparece no desenho de construção é só cor técnica de guia, não é cor da marca.

Em aberto: valores CMYK e Pantone para impressão, a definir com a gráfica.

## Tipografia

O wordmark é sempre o arquivo vetorial, nunca a palavra digitada em uma fonte. As fontes abaixo servem de referência e para os textos que acompanham a marca.

| Fonte | Papel | Observação |
| --- | --- | --- |
| [Inter](https://rsms.me/inter/) ExtraBold (800) | Referência mais próxima do wordmark | Na mesma altura, fica cerca de 4% mais estreita e tem pingos redondos |
| [Gotham](https://jonathanhoefler.com/articles/history-of-the-gotham-font) Black | Referência de estilo: peso e ombro do n e do m | Fonte comercial; não é usada nos materiais |

**Fonte de texto (proposta): Inter.** É gratuita (licença SIL Open Font), tem muitos pesos e conversa com o desenho geométrico do wordmark. Sugestão de uso: ExtraBold (800) em títulos, Regular (400) e Medium (500) em texto corrido, sempre em caixa baixa ou normal, nunca só maiúsculas nos títulos da marca.

A plataforma interna (Registry e Workspace) mantém a tipografia do seu design claro e escuro atual.

## Usos incorretos

O wordmark só aparece como está no arquivo: mesma proporção, mesmo espaçamento, uma das duas cores, preenchido. Os erros mais comuns:

- Esticar ou achatar a palavra.
- Girar ou inclinar.
- Trocar os pingos quadrados por redondos, o que acontece ao digitar "mini" em Inter.
- Abrir ou fechar o espaço entre as letras.
- Usar só o contorno das letras.
- Aplicar sobre fundo de pouco contraste, como cinza sobre preto.
- Adicionar sombra, brilho, degradê ou outra cor.

![Seis exemplos de uso incorreto](mini-usos-incorretos.png)

## Arquivos e próximos passos

Os arquivos estão descritos no [README](../README.md).

Para chegar à v1.0:

- [ ] Aprovar ou trocar cada item marcado como proposta.
- [ ] Testar tamanho mínimo e escala de abertura (D01) em aparelhos reais.
- [ ] Definir CMYK e Pantone com a gráfica.
- [ ] Decidir se a marca precisa de um símbolo curto para ícone de app e favicon.
- [ ] Definir como mini-ID aparece ao lado do wordmark.
