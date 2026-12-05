# 家具のソムリエ 楽天スーパーSALE 2612 の掲載データ
# 価格は 2026-11-29 時点の商品ページ(税込)。T-fal は価格を書かない。

SHOP = "https://www.rakuten.co.jp/sommelier/"
ITEM = "https://item.rakuten.co.jp/sommelier/{}/"
TFAL_PAN = "https://www.rakuten.co.jp/sommelier/contents/tfal_pan/"

# 期間限定600円OFFクーポン(メーカー規定で 12/5 20:00〜12/11 1:59 以外は表示NG。期間外はJSで非表示)
COUPON600 = dict(
    url="https://coupon.rakuten.co.jp/getCoupon?getkey=RUxRTC1EQjBULTA1UjItUEpZRg--&rt=",  # クーポン獲得URL(未着。空のあいだはボタンが「クーポン準備中」)
    icon="https://image.rakuten.co.jp/sommelier/cabinet/towercpn1205_sp.jpg",  # ユーザー作成のアイコン画像(images/ に置いてファイル名を入れると、HTMLの券の代わりに表示)
    start="2026-12-05T20:00:00+09:00",
    end="2026-12-11T01:59:59+09:00",
)
PERIOD = {"start": "2026-12-04T20:00:00+09:00", "end": "2026-12-11T01:59:59+09:00"}

# 超目玉 50%OFF (ref=比較価格, ref_label=比較価格の名称)
HALF = [
    dict(id="goods-013", name="リロ 無水調理鍋 ラウンド L 22cm", note="直火・電子レンジ・オーブン・食洗機OKの軽い陶器鍋", price=19800, ref=39600, ref_label="メーカー希望小売価格"),
    dict(id="goods-014", name="リロ 無水調理鍋 スクエア", note="四角いから、グラタンや焼き野菜もそのまま食卓へ", price=12100, ref=24200, ref_label="メーカー希望小売価格"),
    dict(id="goods-01519", name="リロ テーブルスキレット", note="焼いて、そのまま出せるテーブルフライパン", price=19250, ref=38500, ref_label="メーカー希望小売価格"),
    dict(id="t-fal-284", name="ティファール インジニオ 計量カップ 500mL", note="液体も粉もはかれる、見やすい目盛り", price=873, ref=1747, ref_label="当店通常価格"),
    dict(id="goods-01929", name="象印 阪神タイガース承認 ステンレスマグ 500ml", note="野球観戦にも。保温・保冷のマグボトル", price=3300, ref=6600, ref_label="当店通常価格"),
    dict(id="goods-01930", name="象印 阪神タイガース承認 ステンレスタンブラー 450ml", note="デスクでも観戦でも。阪神カラーのタンブラー", price=2750, ref=5500, ref_label="当店通常価格"),
    dict(id="goods-01359", name="ライフオンプロダクツ ミニクリアファン LEDライト付", note="首から下げても手に持っても使えるハンディファン", price=814, ref=1628, ref_label="当店通常価格"),
]

# 超目玉 20%OFF
OFF20 = [
    dict(id="goods-01086", name="モッズヘア ベースアップブラシ MHB-7040", note="静電気を抑えて地肌をやさしくケア。ポーチ付き", price=1200, ref=1500, ref_label="当店通常価格"),
]

# スーパーSALE福袋(ブラックフライデー福袋と同じ価格。画像はBF帯を切り落としたもの)
FUKU = [
    dict(id="t-fal-536", img="fuku01", name="T-fal 炊飯器＆片手圧力鍋 福袋", inner=["ティファール ザ・ライス 遠赤外線IH炊飯器エッセンシャル 5.5合", "セキュア トレンディ 6.2L"], note="炊飯器はブラック・ホワイト・アイボリーから選べます", price=21610),
    dict(id="t-fal-537", img="fuku02", name="T-fal 炊飯器＆ステンレスセット9 福袋", inner=["ティファール ザ・ライス 遠赤外線IH炊飯器エッセンシャル 5.5合", "インジニオ・ネオ IHステンレス・アンリミテッド セット9"], note="炊飯器はブラック・ホワイト・アイボリーから選べます", price=32130),
    dict(id="t-fal-538", img="fuku03", name="T-fal 朝食福袋 ワインレッド", inner=["ティファール メゾン コーヒーメーカー", "ポップアップトースター"], note="", price=8700),
    dict(id="t-fal-539", img="fuku04", name="T-fal 朝食福袋 スノーホワイト", inner=["ティファール メゾン コーヒーメーカー", "ポップアップトースター"], note="", price=8700),
]

# 強化商品(カテゴリ別)。tfal=True は価格を出さない
CATS = [
    dict(key="kaden", name="キッチン家電", lead="毎日の料理とコーヒー時間が楽しくなる家電", items=[
        dict(id="goods-01829", name="ラッセルホブス エアフライオーブン 1420JP", price=16500),
        dict(id="goods-01917", name="ラッセルホブス 全自動カフェドリップ コーヒーメーカー", price=29700),
        dict(id="goods-01480", name="ラッセルホブス アテンティブコーヒーバー 8000JP", price=33000),
        dict(id="goods-01649", name="ラッセルホブス 電動ミル ソルト＆ペッパー ミニ 2本セット", price=8800),
        dict(id="goods-659", name="ラッセルホブス クイックミニスチーマー 3000JP", price=5500),
        dict(id="goods-01715", name="ラッセルホブス ベーシックホットプレート 3100JP", price=6600),
        dict(id="goods-01093", name="アラジン グラファイト グリル＆トースター 4枚焼き", price=27752),
        dict(id="goods-01834", name="象印 スタン ホットプレート 焼肉・たこ焼きプレート付き", price=24750),
        dict(id="goods-01115", name="象印 スタン 電気ポット 1.2L", price=16830),
    ]),
    dict(key="tfal", name="ティファール", lead="炊飯器・圧力鍋・コーヒーまで。価格は商品ページでチェック", tfal=True, items=[
        dict(id="t-fal-342", name="ティファール ザ・ライス 遠赤外線3DIH炊飯器 5.5合"),
        dict(id="t-fal-220", name="ティファール 電気圧力鍋 ラクラ・クッカー コンパクト"),
        dict(id="t-fal-237", name="ティファール 圧力鍋 セキュア トレンディ 6.2L"),
        dict(id="t-fal-339", name="ティファール コーヒーメーカー クイックレマ"),
        dict(id="t-fal-100", name="ティファール ハンドブレンダー ベビー"),
        dict(id="t-fal-335", name="ティファール 衣類スチーマー ピュアポップ"),
    ]),
    dict(key="kitchen", hit=True, name="キッチン収納・鍋", lead="出しっぱなしでもすっきり。長く使える道具", items=[
        dict(id="ymj-01044", name="山崎実業 隠せる調味料ラック タワー 2段", price=15950),
        dict(id="ymj-01130", name="山崎実業 ツーウェイ キッチン家電下引き出し＆スライドテーブル タワー", price=12650),
        dict(id="ymj-01403", name="山崎実業 マグネットレンジガード タワー 4枚パネル", price=7920),
        dict(id="ymj-01218", name="山崎実業 マグネットキーフック＆トレイ スマート", price=2330),
        dict(id="wmf-083", name="WMF フュージョンテック ミネラルプロ ローキャセロール 20cm", price=31680),
        dict(id="goods-01199", name="野田琺瑯 アムケトル 2.0L", price=5779),
    ]),
    dict(key="laundry", hit=True, name="洗濯・洗面・バス", lead="干す・しまう・かける。水まわりの小さな困りごとに", items=[
        dict(id="ymj-01021", name="山崎実業 折り畳み室内物干し タワー", price=12100),
        dict(id="ymj-01650", name="山崎実業 折り畳み室内物干し タワー 2連", price=16500),
        dict(id="ymj-01447", name="山崎実業 ウォール折り畳み物干し竿ホルダー タワー 2個組", price=6820),
        dict(id="ymj-01050", name="山崎実業 伸縮収納力アップ2段ハンガー スマート", price=4110),
        dict(id="ymj-00845", name="山崎実業 替えブラシ収納付き流せるトイレブラシスタンド タワー", price=1760),
        dict(id="ymj-01099", name="山崎実業 目隠し歯ブラシ＆チューブスタンド タワー", price=2420),
        dict(id="ymj-00658", name="山崎実業 フィルムフック マグネットタンブラー タワー", price=1100),
        dict(id="ymj-00727", name="山崎実業 マグネットバスルームバスケット タワー", price=4510),
    ]),
    dict(key="living", hit=True, name="リビング・季節家電", lead="冬のおうち時間を快適に", items=[
        dict(id="cado-031", name="cado ふとん乾燥機 FOEHN 002", price=19800),
        dict(id="ymj-01209", name="山崎実業 ゲーム機収納ラック タワー", price=18700),
        dict(id="ymj-01390", name="山崎実業 目隠しワゴン タワー L", price=13750),
        dict(id="ymj-00632", name="山崎実業 テーブル下収納ラック タワー", price=2970),
        dict(id="ymj-01573", name="山崎実業 ウォールプリントスチールパネル タワー L", price=3850),
        dict(id="goods-373", name="メルシーユー リードディフューザー ノルディックコレクション", price=2860),
    ]),
]

# T-falフライパン売場への誘導に使う画像
TFAL_PAN_IMGS = ["t-fal-197", "t-fal-378", "t-fal-164", "t-fal-344"]

# ヒットアイテムランキング(ヒット売場3カテゴリの中で、10/27〜11/26の店全体売上が多い順)
RANK = [
    dict(id="ymj-01021", name="山崎実業 折り畳み室内物干し タワー", price=12100),
    dict(id="ymj-01447", name="山崎実業 ウォール折り畳み物干し竿ホルダー タワー 2個組", price=6820),
    dict(id="goods-01649", name="ラッセルホブス 電動ミル ソルト＆ペッパー ミニ 2本セット", price=8800),
    dict(id="ymj-01573", name="山崎実業 ウォールプリントスチールパネル タワー L", price=3850),
    dict(id="goods-01918", name="ラッセルホブス キュービックホットプレート ブラック 3200JP", price=13200),
]
