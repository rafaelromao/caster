# Caster

**Caster** is a split keyboard layout for Portuguese and English by [Rafael Romão](https://rafaelromao.github.io/). It aims to minimize finger movement, reduce single-finger bigrams and reliance on the pinkies and inner columns, while supporting natural hand alternation and rolls.

Caster shares the ergonomic goals of [Romak](https://rafaelromao.github.io/romak/). Its compact variant, **Magic Caster**, keeps the main 24 positions and uses adaptive keys, one-shot layers, repeat keys and chords to make the remaining characters available.

## Caster variants

### Caster 34

The conventional variant fits a 34-key column-staggered split keyboard (3×5+2 per hand). All 26 letters have dedicated positions. The main 24 positions are arranged like Magic Caster, with the remaining letters and punctuation on the extra finger keys. H and V are literal letters.

```
  w  g  d  l  x    q  p  o  u  ;
  c  s  t  r  j    k  n  e  a  i
  v  f  m  h  '    z  b  ,  .  y
           ® ␣      · ⇧
```

`®` = Repeat; `␣` = Space; `⇧` = One Shot Shift; `·` = Unassigned in this diagram. One Shot Shift is on the outer right thumb, in the same position as Magic Caster.

![Caster 34 — schematic with corrected One Shot Shift](img/caster.svg)

### Magic Caster

Magic Caster is the 24-key variant, designed for the 1333+2 split format: one key per pinky, three keys per ring, middle and index finger, and two thumb keys per hand. It retains the core letter arrangement and uses a secondary alpha layer for less frequent letters and Portuguese accents.

#### Alpha 1

```
     g  d  l          p  o  u
  c  s  t  r          n  e  a  i
     f  m  H*         b  ,  .
           ® ␣      ² ⇧
```

`H*` = Magic Key; `®` = Alternate Repeat; `␣` = Space (hold for Numbers); `²` = One Shot Alpha 2 (hold for Symbols); `⇧` = One Shot Shift.

#### Alpha 2

```
     q  qu x          õ  ó  ú
  y  z  w  k          ã  é  á  í
     j  ç  V*         ô  ê  â
           '  _    ␣  ®
```

Alpha 2 is a one-shot layer. `V*` is the Reversed Magic Key, and the outer right thumb is a literal repeat key. `qu` is a macro; accented vowels and `ç` are directly accessible. The `à` combination is also available.

#### Ç extension (Alpha 3)

Typing `ç` activates another one-shot layer, making `õ` and `ã` available on the same positions as in Alpha 2. Selected base keys remain accessible through transparent bindings, allowing sequences such as `ção` and `ções` without reopening Alpha 2. The firmware also allows Alpha 2 to be reactivated from this layer.

#### Magic keys

| Key | Default output | After a vowel |
|---|---|---|
| Magic Key | h | v |
| Reversed Magic Key | v | h |

#### Alternate Repeat

Magic Caster uses the conservative alternate-repeat rules selected in the [benchmark](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/docs/magic-caster-alt-repeat-benchmark.md). The main repeat key usually repeats the previous character, with these selected exceptions and shared accent-specific rules:

| Previous input | Alternate output |
|---|---|
| a | h |
| y | c |
| Shifted I | ' |
| v, x, j | One Shot Alpha 2 |

A literal repeat is available on Alpha 2 when the alternate action is not desired.

#### Letter chords

In addition to Alpha 2, the following simultaneous key presses provide the remaining letters, as documented in the Magic Caster firmware branch.

| Keys | Output |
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

The [chord-frequency report](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/docs/magic-caster-chords.md) discusses overlaps with natural typing and timing trade-offs.

#### Numbers and Symbols

Holding Space activates Numbers; holding One Shot Alpha 2 activates Symbols. The number pad is on the right hand and the left hand contains brackets and related symbols. In Symbols, holding `;` activates Functions and holding `:` activates Macros.

![Magic Caster — five-layer schematic](img/magic-caster.svg)

## Performance analysis

These results were generated with [LayerBench](https://layerbench.github.io/), a keyboard layout analyzer for complex keymaps. Both analyses use the English Leipzig news 2023 corpus, Layouts Doc metrics, letters only, and 100,000 symbols.

| Metric | Caster 34 | Magic Caster |
|---|---:|---:|
| Effort | 418.09 | 345.90 |
| Single-finger bigrams (SFB) | 0.82% | 0.65% |
| Same-finger skips (SFS) | 6.75% | 6.76% |
| Lateral stretch bigrams (LSB) | 0.70% | 0.00% |
| FSB | 0.15% | 0.12% |
| HSB | 2.33% | 2.06% |
| Alternation | 40.32% | 41.34% |
| Rolls | 48.39% | 49.08% |
| Onehand | 2.06% | 2.02% |
| Redirects | 6.87% | 5.55% |
| Off-home pinky | 4.63% | 0.00% |
| Hand imbalance | 5.98% | 1.06% |
| Layer taps | 0.00 | 5.63 |
| Extra keys | 0.00 | 0.06 |

In this analysis, Magic Caster reduces the effort score by approximately 17.3%, eliminates measured lateral stretch bigrams and off-home pinky presses, and improves hand balance. The trade-off is additional layer taps. Alpha 1 accounts for 94.4% of modeled presses, Alpha 2 for 5.3%, and Symbols for 0.3% (rounded).

These are analyzer results for the specified corpus and configurations, not measured typing speed, a medical ergonomic claim, or a general ranking across languages. The layouts differ in their available behaviors and physical geometry. Caster 34's displayed Shift position has been corrected; the metrics have not been recomputed. The diagrams are schematics, not original LayerBench screenshots or usage heatmaps.

[Explore layouts in LayerBench](https://layerbench.github.io/). Direct share links for Caster and Magic Caster will be added when available.

## Implementation

Magic Caster is implemented alongside Magic Romak in the [keyboards repository](https://github.com/rafaelromao/keyboards/tree/feature/magic-caster), with shared firmware behavior for numbers, symbols, shortcuts and Vim workflows. Select it at build time with `--layout caster`.

- [ZMK layout definitions](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/zmk/definitions/layouts/caster.dtsi)
- [QMK layout definitions](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/qmk/users/rafaelromao/definitions/layouts/caster.h)
- [Firmware validation report](https://github.com/rafaelromao/keyboards/blob/feature/magic-caster/docs/magic-caster-validation.md)

For the original layout and design background, see [Romak](https://rafaelromao.github.io/romak/).
