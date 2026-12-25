# f93v · 24 red centers and word boundaries

[日本語の研究経過と出典](../README.md) · [Yale University Library, Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046)

![f93v 測定した赤い部分の中心位置と面積換算直径を示す模式図](centers.svg)

The figure plots detected centers, equivalent diameters and approximate RGB colors. It does not show the manuscript itself. Two touching peaks at the top center are counted separately. The number of objects depicted and the meaning of the text remain open questions.

## f93v の赤い丸

左右2点を1対とみなすと、3本の枝に各4対。中央先端では赤い部分がつながって見える。24は画像上の中心点の数で、実や種子の個数を確定したものではない。

|枝 / stem|対の中心間距離の平均 / mean spacing (px)|赤い領域の平均換算直径 (px)|
|---|---:|---:|
|左 / left|28.39|21.5|
|中央 / middle|21.27|19.3|
|右 / right|27.08|19.0|

中心座標から丸めずに距離を再計算すると、中央は左右両枝の平均より **23.3%** 狭い。初報の約24%は表示用に丸めた値から計算した概算。各枝4対で、意味や意図の検定はしていない。

- [rounds.csv](rounds.csv) は画像左上を原点とした座標（1151×1500 px）、上からの段、画面上の左右、近似色、手動で読んだ枝軸、段間距離。pair_distance は同じ対の両行に同じ値があり、小数1桁で丸めた。row_step の最上段は0。軸との水平距離は接触判定ではない。
- 赤領域の距離変換の極大点を利用。各中心に最も近い半径16px以内で、R−GとR−Bがともに36超（strict は48超）、Gが146未満の連結領域から面積換算直径を計算。RGBは検出半径の60%以内の中央値。色は未補正。

## Text and spacing

- [cheo.csv](cheo.csv) — Standalone cheo with adjacent tokens. With weak gaps split, ZL has 75 occurrences on 46 sides and TT has 65 on 42. With weak gaps joined, counts are 37 and 65. Do not pool these settings or the two readings of one manuscript. Index is 1-based and includes internal gap markers.
- [between.csv](between.csv) — All same-line oky / oty pairs in either order, including a ZL circular line. No wraparound. Both transcriptions agree on five running-text lines (type P). Only f93v.3 has exactly one intervening token in the forward direction, **oky cheodaiin oty**. This is a post hoc observation. It does not establish a change of state.
- [gaps.csv](gaps.csv) — 18 image locations, including spelling and segmentation disagreements. Both transcriptions give cheodaiin in 9 cases (median gap 4 px, range 1–6) and cheo daiin in 3 (median 6 px, range 5–11). Spacing overlaps. P denotes a local image index. Use folio.line in the line column for citations. f102v1.21 corresponds to TT .20.
- Gap width counts consecutive near-blank columns around the selected boundary in an 11-row band. Ink threshold is 42% from local light to dark (87th and 6th grayscale percentiles in a 50×24 px window). gap_low/high use 35% and 50%. Fewer than two ink pixels count as blank. f67v1 was rotated 16° counterclockwise. The stroke-width proxy is twice local ink area divided by contour length. Image scales vary and nearby strokes can inflate o_width.

## Reproduce / 再集計

Run with Python 3.10+ from the repository root, supplying the same ZL.txt and TT.txt as in [data/inputs.csv](../data/inputs.csv).

    python f93v/verify.py INPUT_DIR

This checks both text CSVs against local IVTFF inputs, then recomputes gap medians and center spacing from published measurements. It does not repeat image segmentation. Raw scans and full transcriptions are excluded.

次の検証では、f89v2.10 と .22 の語間を同じ面のほかの空白と比較し、f36v.13 と f93v.3 では挿絵との位置関係を照合する。
