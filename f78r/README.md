# f78r の筒と ldlo ｜ A test of the “multiple tubes” hypothesis

**結論**　1語内の `ldlo` は両転写で同じ1か所だけ。比較可能な別の用例がなく、「4」「複数」「経路」「状態変化」のいずれも語義に採用しない。今回の成果は、語間を無視した検索が生む別候補を特定し、原画像で間隔を検査したこと。

**English.** Only one written locus contains contiguous `ldlo` in ZL and TT. On [f78r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006214), four separate cylinders on the left and one on the right precede a shared opening when traced from the fans. Direction, length, position and count covary. Removing all ordinary word spaces within uninterrupted stretches of a line adds just [f86v6.33](https://collections.library.yale.edu/catalog/2002046?child_oid=1006229), crossing a visible gap in running text. Both transcriptions mark the gap. No independent replication or translation follows.

## 何を比較したか

1. 左の `okchdldlo` と右の `okchdy` の共通先頭は `okchd`。残る部分は `ldlo` と `y`。一方、左を `okch + dl + dl + o` とも切れる。どちらの分割も未証明。後者の反復は2回、合流前の筒は4個。右には dl がなく筒は1個。反復1回＝筒1個には合わない。
2. [f78r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006214) で共通の赤い口とその下の筒を除き、独立した外郭を持つ筒だけを数えた。左は長い横経路、右は短い斜めの経路。双方に青みのある線があり、帯は重なる。矢印や流れの時系列は読み取れない。ラベルは扇にも近く、指示対象自体が未確定。
3. `Xldlo` と `Xy` の両方がある組は写本全体でこの1組。ZLのL型ラベル内1,203語、TTの1,046語でそれぞれ1語だけが ldlo を含む。弱い空白を詰めるとZL分母は1,153。両転写は同一写本の読みで合算しない。
4. [f83v.34](https://collections.library.yale.edu/catalog/2002046?child_oid=1006225) の okchdy は人物と管口の上。[折込図](https://collections.library.yale.edu/catalog/2002046?child_oid=1006231)の fRos.90 と125は円の間や外周の区画。いずれも「1個の筒」の再現例とは判定できない。fRos.11 の okchdarar は内周の帯にある。近くの5つの口は並列で、f78rの直列の筒とは違う。TTの使用版には fRos 本文がない。
5. 近似形は f39r.15 の dld、f111v.37 の行末 ldl、TTのみ f68r3.7 の otgoldl。どれも ldlo ではない。原寸の位置は [regions.csv](regions.csv) を参照。

## f86v6 の境界を確かめる

同じ行内の強い空白まで詰めると、ZL `dl.ld.lo,l` とTT `dl.ld.lol` に一致が生じる。図を挟む箇所や改行は連結していない。この段落は折り込みの右側の文字欄で、隣の区画の円を33行目の図像とは扱わない。2行前の31行目には ZL `okar,al`、TT `okaral` がある。f78r.47の okaral と重なるが、検索後に気付いた類似で、2枚の意味の一致は検定していない。

|観察箇所|閾値130|140|150|
|---|---:|---:|---:|
|f78r.1 内部の l と d の間|8|8|7|
|f78r.1 末尾の l と o の間|9|7|7|
|f86v6.33 の ld と lo の間|23|20|11|

幅は原画像のピクセル数。事前に目視で選んだ窓内で、グレースケール値が閾値未満の画素が3個未満の列の最長連続幅。窓の高さ、地色、解像度、文字の傾きが異なる。閾値への感度を示した概算で、一般的な単語境界の判定器ではない。座標は右下を含まない。両転写ともこの位置を強い空白とし、画像も分離と整合する。

## Reproduction

Use the exact local IVTFF inputs in [inputs.csv](inputs.csv), ZL 3a and Takahashi TT v0a. See [Voynich.nu](https://www.voynich.nu/). For gaps, obtain the two original Yale IIIF JPEGs using the image identifiers in [gaps.csv](gaps.csv) and the full/full/0/default.jpg request. Name them 1006214.jpg (2793 × 3761) and 1006229.jpg (7754 × 3890). Python 3.10+ and Pillow for the second command.

    python audit.py INPUT_DIR OUT_DIR
    python gaps.py IMAGE_DIR OUT_DIR

- [checks.csv](checks.csv) counts exact tokens, L-type label tokens and suffix pairs. [family.csv](family.csv) counts forms containing okchd with first readings and split weak spaces. The earlier literal ZL count of 25 okchdy becomes 28 with three ok[ch:ee]dy first readings. TT has 21.
- [summary.csv](summary.csv) and [hits.csv](hits.csv) count **substrings**, including longer forms such as qokchdy. Reading 0 selects the first alternative, 1 the second where available. These are two global settings. split separates ordinary and weak spaces, join_weak removes commas, ignore_gaps removes both. Only short contexts are shown for merged hits.
- [Research record / 調査経過](history.md). No new image files or private pilot scores are included in this update.
