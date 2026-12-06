# Caster

**Caster** é um layout de teclado dividido para português e inglês, criado por [Rafael Romão](https://rafaelromao.github.io/). Seu objetivo é minimizar os movimentos dos dedos, reduzir os bigramas de um mesmo dedo e a dependência dos dedos mínimos e das colunas centrais, favorecendo a alternância das mãos e os rolls.

Caster compartilha os objetivos ergonômicos do [Romak](https://rafaelromao.github.io/romak/). Sua variante compacta, **Magic Caster**, preserva as 24 posições principais e utiliza teclas adaptativas, camadas aderentes, teclas de repetição e combos para disponibilizar os demais caracteres.

## Variantes do Caster

### Caster 34

A variante convencional utiliza 34 teclas, em um teclado dividido com colunas escalonadas (3×5+2 por mão). As 26 letras têm posições dedicadas. As 24 posições principais seguem a disposição do Magic Caster; as letras restantes e a pontuação ocupam as posições adicionais. H e V são letras literais.

```
  w  g  d  l  x    q  p  o  u  ;
  c  s  t  r  j    k  n  e  a  i
  v  f  m  h  '    z  b  ,  .  y
           ® ␣      · ⇧
```

`®` = Repetição; `␣` = Espaço; `⇧` = One Shot Shift (Shift aderente); `·` = Sem função atribuída neste diagrama. O One Shot Shift fica no polegar direito externo, na mesma posição do Magic Caster.

![Caster 34 — diagrama com o One Shot Shift corrigido](img/caster.svg)

### Magic Caster

Magic Caster é a variante de 24 teclas, projetada para o formato 1333+2: uma tecla por dedo mínimo, três por dedo anelar, médio e indicador, além de duas por polegar. Preserva a distribuição principal das letras e utiliza uma camada de alfas secundária para as letras menos frequentes e os acentos do português.

#### Alpha 1

```
     g  d  l          p  o  u
  c  s  t  r          n  e  a  i
     f  m  H*         b  ,  .
           ® ␣      ² ⇧
```

`H*` = Tecla Mágica; `®` = Repetição Alternativa; `␣` = Espaço (Números ao segurar); `²` = Alpha 2 aderente (Símbolos ao segurar); `⇧` = Shift aderente.

#### Alpha 2

```
     q  qu x          õ  ó  ú
  y  z  w  k          ã  é  á  í
     j  ç  V*         ô  ê  â
           '  _    ␣  ®
```

Alpha 2 é uma camada aderente. `V*` representa a Tecla Mágica Invertida; o polegar direito externo contém a repetição literal. `qu` é uma macro e as vogais acentuadas e o `ç` são acessíveis diretamente. O combo para `à` também está disponível.

#### Extensão do Ç (Alpha 3)

Digitar `ç` ativa outra camada aderente, na qual `õ` e `ã` ocupam as mesmas posições de Alpha 2. Algumas teclas da camada base permanecem acessíveis por meio de bindings transparentes, facilitando sequências como `ção` e `ções` sem reabrir Alpha 2. O firmware também permite reativar Alpha 2 a partir dessa camada.

#### Teclas mágicas

| Tecla | Resultado padrão | Após vogal |
|---|---|---|
| Tecla Mágica | h | v |
| Tecla Mágica Invertida | v | h |

#### Repetição alternativa

Magic Caster utiliza as regras conservadoras selecionadas no [benchmark](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/docs/magic-caster-alt-repeat-benchmark.md). A tecla principal normalmente repete o caractere anterior, com estas exceções selecionadas e regras compartilhadas para acentos:

| Entrada anterior | Resultado alternativo |
|---|---|
| a | h |
| y | c |
| I maiúsculo com Shift | ' |
| v, x, j | Alpha 2 aderente |

A repetição literal está disponível em Alpha 2 quando a ação alternativa não for desejada.

#### Combos de letras

Além de Alpha 2, os seguintes acionamentos simultâneos disponibilizam as letras restantes, conforme documentado no firmware do Magic Caster.

| Teclas | Resultado |
|---|---|
| d + l | x |
| t + r | j |
| m + H* | v |
| p + o | q |
| n + e | k |
| b + , | z |
| s + t | w |
| e + a | y |
| , + . | ; |

O [relatório de frequência de combos](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/docs/magic-caster-chords.md) discute sobreposições com a digitação natural e compromissos de temporização.

#### Números e símbolos

Segurar Espaço ativa Numbers; segurar Alpha 2 ativa Symbols. O teclado numérico fica na mão direita e a mão esquerda contém parênteses, colchetes e símbolos relacionados. Em Symbols, segurar `;` ativa Functions e segurar `:` ativa Macros.

![Magic Caster — diagrama das cinco camadas](img/magic-caster.svg)

## Análise de desempenho

Os resultados foram gerados com o [LayerBench](https://layerbench.github.io/), um analisador de layouts para keymaps complexos. Ambas as análises utilizam o corpus inglês Leipzig news 2023, métricas Layouts Doc, apenas letras e 100.000 símbolos.

| Métrica | Caster 34 | Magic Caster |
|---|---:|---:|
| Esforço | 418,09 | 345,90 |
| SFB | 0,82% | 0,65% |
| SFS | 6,75% | 6,76% |
| LSB | 0,70% | 0,00% |
| FSB | 0,15% | 0,12% |
| HSB | 2,33% | 2,06% |
| Alternância | 40,32% | 41,34% |
| Rolls | 48,39% | 49,08% |
| Onehand | 2,06% | 2,02% |
| Redirecionamentos | 6,87% | 5,55% |
| Dedo mínimo fora da home row | 4,63% | 0,00% |
| Desequilíbrio entre mãos | 5,98% | 1,06% |
| Layer taps | 0,00 | 5,63 |
| Extra keys | 0,00 | 0,06 |

Nesta análise, Magic Caster reduz o índice de esforço em aproximadamente 17,3%, elimina os bigramas com estiramento lateral e o uso do dedo mínimo fora da home row e melhora o equilíbrio entre as mãos. Em contrapartida, requer ativações adicionais de camadas. Alpha 1 responde por 94,4% dos acionamentos modelados, Alpha 2 por 5,3% e Symbols por 0,3% (valores arredondados).

Esses números são resultados do analisador para o corpus e as configurações indicadas, não medições de velocidade real de digitação, conclusões médicas sobre ergonomia ou uma classificação geral entre idiomas. Os layouts diferem nos comportamentos disponíveis e na geometria física. A posição do Shift aderente no Caster 34 foi corrigida; as métricas não foram recalculadas. Os diagramas são esquemáticos, não as imagens originais do LayerBench nem mapas de calor.

[Explore layouts no LayerBench](https://layerbench.github.io/). Os links diretos do Caster e Magic Caster serão adicionados quando disponíveis.

## Implementação

Magic Caster está implementado junto ao Magic Romak no [repositório keyboards](https://github.com/rafaelromao/keyboards/tree/feature/magic-caster), compartilhando os comportamentos do firmware de números, símbolos, atalhos e fluxos de trabalho com Vim. A implementação Caster é selecionada em tempo de compilação com `--layout caster`.

- [Definições do layout ZMK](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/zmk/definitions/layouts/caster.dtsi)
- [Definições do layout QMK](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/qmk/users/rafaelromao/definitions/layouts/caster.h)
- [Relatório de validação do firmware](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/docs/magic-caster-validation.md)

Para conhecer o layout original e seu contexto de criação, veja [Romak](https://rafaelromao.github.io/romak/).
