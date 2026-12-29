# BTTP Voynich research notes

[公開検索ツール](https://bttp.info/app/voynich-analysis/) · [P85・P200の照合](P85-P200.md) · [集計](data/summary.csv)

目的は、挿絵と周囲の文字から、別のページでも予測できる語義を１つ見つけること。EVAは字形を検索するための転写で、発音は未確定。これまでに確定した訳語はない。

## [f78r の筒と ldlo ｜ Research checkpoint](f78r/README.md)

2転写で一致するのは同じ1か所。語間を除いて初めて現れるもう1候補も原画像で検査した。数量・経路・状態の訳は保留し、新たな独立資料が得られるまで探索を休止。[調査の経過](f78r/history.md) · [全検索条件](f78r/summary.csv) · [再集計](f78r/audit.py)

## [f93v の赤い丸と語の区切り / New measurements](f93v/README.md)

赤い丸の中心24点、語間18か所、cheo の全用例と oky・oty の同一行での出現を公開。 [測定値](f93v/rounds.csv) · [再集計コード](f93v/verify.py)

## 調査の経過

1. P1〜6の既存の意訳を検証対象として、数字、反復、図像を照合。現製本のページ、葉の表裏、同一羊皮紙を区別した。意訳と行の対応は未確定。
2. P16とP91の chol ３連と近くの cthaiin、P110の隣接行の chol chol daiin、P201の qokl から、語順だけでなく行末・段落・図までの余白も記録するようにした。
3. ZLとTTの異読、k/tの張り出し、上部記号、インクの濃淡を原画像で比較。濃さだけで筆順や意味を決めない。
4. 植物片194枠で斜めの帯が３つ以上の11枠中３枠が ch 始まり。赤褐色の帯には模様も含む。明瞭な例が同じ面に集中し、choky の植物ラベルも少ないため「巻く」は候補。
5. 黄道図299ラベルのうち292件で距離を概算。獅子・蠍・射手の内周32枠を再確認し、判別できた24枠で各内周から１人ずつ選ぶ504通りを比較。単独の oky ３例以上の肩と手の距離合計は131通り、腕の直線度合計は297通り。「伸ばす」の対象が腕か、手の先の糸や花茎かを分けて検証する。線に沿う長さは未測定。
6. P85とP200で行末の一致を検証。過去の調査は要約で、この版の再現コードは今回の本文照合が対象。

## Reproduce the line-ending analysis

Use Python 3.10+ with local IVTFF files ZL.txt (ZL 3a, 04/02/2023) and TT.txt (Takahashi, LSI IVTFF v0a, 26/08/2017). Check file hashes in data/inputs.csv. Source scans and transcriptions are excluded.

    python check.py INPUT_DIR results

The first reading is used for alternatives. A weak gap (comma) is either split or joined. Only P text rows are counted in summary.csv. Repeated endings require three lowercase alphabetic tokens and at least two different folio sides. ZL paragraph positions require explicit start and end markers on one side. TT positions are unavailable. The triple occurs on line three of two four-line paragraphs only if the weak gap in ZL is split. This exploratory result does not establish a translation.

- matches.csv は円周文も含む２語の全候補。ends_in_dam は行末の語のみを示す。
- endings.csv は反復した行末３語、controls.csv は比較語。これらは弱い空白を分けた集計。ファイル名の先頭は転写名。
- 手稿は Yale University Library, Beinecke MS 408。転写資料は [Voynich.nu](https://www.voynich.nu/)。詳細な画像再配布条件やライセンスは同梱していない。

## Acknowledgements

[Alex Bouchard](https://github.com/alxbouchard/voynich-research) · [RemoteFox](https://voynich.rfox.eu/site/d/docs/FAKTA.html) · [Carlos](https://github.com/coforfe/voynich-decipherment-tests)

[初期の検証計画](NEXT.md) · [休止時点の記録と再開条件](f78r/history.md)
