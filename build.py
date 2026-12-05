"""data.py と template.html から index.html を作る。 python -I build.py"""
import html
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import data as D  # noqa: E402

ROOT = pathlib.Path(__file__).parent
esc = html.escape


def yen(n):
    return f"{n:,}"


def off(num, unit="%"):
    u = '<i class="p">%</i>' if unit == "%" else '<i class="y">円</i>'
    return f'<span class="off"><b>{num}</b><span class="off__u">{u}<i class="o">OFF</i></span></span>'


def url(item_id):
    return D.ITEM.format(item_id)


def deal_card(it, rate):
    img = f'<img src="images/{it["id"]}.jpg" alt="{esc(it["name"])}" loading="lazy" width="640" height="640">'
    if it.get("tfal"):
        price = ('<p class="deal__tfal">価格は商品ページでチェック</p>')
    else:
        price = (
            f'<p class="deal__ref">{esc(it["ref_label"])} <s>{yen(it["ref"])}円</s></p>'
            f'<p class="deal__price"><b>{yen(it["price"])}</b><span>円</span><small>(税込)</small></p>'
        )
    badge = ('<span class="deal__badge deal__badge--half">半額</span>' if rate == 50
             else f'<span class="deal__badge">{off(rate)}</span>')
    return (
        f'<a class="deal" href="{url(it["id"])}">'
        f'<span class="deal__img">{img}{badge}</span>'
        f'<span class="deal__body"><span class="deal__name">{esc(it["name"])}</span>'
        f'<span class="deal__note">{esc(it["note"])}</span>{price}'
        f'<span class="btn btn--gold">商品ページへ</span></span></a>'
    )


def bag_cover():
    """福袋の写真にかぶせる赤い紙袋(画面に入るとはじけて写真が出る)"""
    import random
    rnd = random.Random(7)
    quads = "".join(f'<i class="bag__q bag__q--{k}"></i>' for k in ("tl", "tr", "bl", "br"))
    bits = "".join(
        f'<i style="--a:{a}deg;--d:{rnd.uniform(110, 190):.0f}px;--c:{rnd.choice(["#ffe58f", "#e8b22e", "#fff", "#ff5a6a"])}"></i>'
        for a in range(0, 360, 24)
    )
    return (f'<span class="bag" aria-hidden="true">{quads}<span class="bag__hd"></span>'
            f'<span class="bag__sub"><em>Rakuten</em>スーパー<em>SALE</em></span><span class="bag__lb">福袋</span><span class="bag__bits">{bits}</span></span>')


def fuku_card(it):
    inner = "".join(f"<li>{esc(x)}</li>" for x in it["inner"])
    note = f'<span class="fk__note">{esc(it["note"])}</span>' if it["note"] else ""
    return (
        f'<a class="fk" href="{url(it["id"])}"><span class="fk__img">'
        f'<img src="images/{it["img"]}.jpg" alt="{esc(it["name"])}" loading="lazy" width="720" height="668">{bag_cover()}</span>'
        f'<span class="fk__body"><span class="fk__name">{esc(it["name"])}</span><ul class="fk__in">{inner}</ul>{note}'
        '<span class="fk__gift"><span>特典</span>T-fal ぷくぷくシール付き</span>'
        f'<span class="fk__price"><b>{yen(it["price"])}</b>円<small>(税込)</small></span>'
        '<span class="btn btn--gold">福袋の商品ページへ</span></span></a>'
    )


def item_card(it, tfal):
    img = f'<img src="images/{it["id"]}.jpg" alt="{esc(it["name"])}" loading="lazy" width="640" height="640">'
    if tfal:
        price = '<span class="it__tfal">価格は商品ページで</span>'
    else:
        price = f'<span class="it__price"><b>{yen(it["price"])}</b>円<small>(税込)</small></span>'
    return (
        f'<a class="it" href="{url(it["id"])}"><span class="it__img">{img}</span>'
        f'<span class="it__name">{esc(it["name"])}</span>{price}</a>'
    )


def cat_section(c):
    tfal = c.get("tfal", False)
    cards = "".join(item_card(it, tfal) for it in c["items"])
    extra = ""
    if tfal:
        imgs = "".join(f'<img src="images/{i}.jpg" alt="" loading="lazy" width="640" height="640">' for i in D.TFAL_PAN_IMGS)
        extra = (
            f'<a class="pan" href="{D.TFAL_PAN}"><span class="pan__imgs">{imgs}</span>'
            '<span class="pan__t">T-falフライパンは<br>こちらでチェック</span>'
            '<span class="pan__s">取っ手がとれるインジニオ・ネオのセットや単品を、IH・ガス火別に選べます</span>'
            '<span class="btn btn--red">フライパン売場へ</span></a>'
        )
    return (
        f'<section class="cat" id="{c["key"]}"><h3 class="cat__h">{esc(c["name"])}</h3>'
        f'<p class="cat__lead">{esc(c["lead"])}</p>{extra}<div class="grid">{cards}</div></section>'
    )


def sparks(n=22):
    """FVに降らせるキラキラ(控えめ・上品に。位置は固定の乱数)"""
    import random
    rnd = random.Random(2612)
    out = []
    for _ in range(n):
        kind = rnd.choice(["s", "s", "s", "d"])
        out.append(
            f'<i class="sp sp--{kind}" style="left:{rnd.uniform(3, 95):.1f}%;top:{rnd.uniform(0, 90):.1f}%;'
            f'--sz:{rnd.uniform(7, 14) if kind == "s" else rnd.uniform(3, 5):.0f}px;'
            f'animation-duration:{rnd.uniform(8, 13):.1f}s;animation-delay:-{rnd.uniform(0, 13):.1f}s"></i>'
        )
    return "".join(out)


def rank_board():
    rows = []
    for i, it in enumerate(D.RANK, 1):
        rows.append(
            f'<a class="bt__row" href="{url(it["id"])}" style="--i:{len(D.RANK) - i}">'
            f'<span class="bt__no"><b class="flap" data-n="{i}">{i}</b><small>位</small></span>'
            f'<span class="bt__img"><img src="images/{it["id"]}.jpg" alt="" loading="lazy" width="640" height="640"></span>'
            f'<span class="bt__txt"><span class="bt__name">{esc(it["name"])}</span>'
            f'<span class="bt__price"><b>{yen(it["price"])}</b>円<small>(税込)</small></span></span></a>'
        )
    return "".join(rows)


def coupon600():
    """期間限定600円OFFクーポン。アイコン画像があれば画像だけ(画像全体がクーポンへのリンク)"""
    c = D.COUPON600
    head = f'<section class="sec c6" id="coupon600" hidden data-start="{c["start"]}" data-end="{c["end"]}">'
    if c["icon"]:
        src = c["icon"] if c["icon"].startswith("http") else f'images/{c["icon"]}'
        img = f'<img class="c6__icon" src="{src}" alt="期間限定 600円OFFクーポン 4,500円以上のtower・tosca・RINで使える" width="1000" height="490">'
        top = ('<h2 class="c6__ttl">期間限定クーポン配布!</h2>'
               '<p class="c6__when"><span class="nw">12/5<i>土</i>20:00</span><span class="arr">→</span>'
               '<span class="nw">12/11<i>金</i>1:59</span></p>')
        if c["url"]:
            body = (f'<a class="c6__link" href="{c["url"]}">{img}</a>'
                    f'<a class="c6__btn" href="{c["url"]}">クーポンを獲得する</a>')
        else:
            body = img + '<span class="c6__btn c6__btn--wait">クーポン準備中</span>'
        return f'{head}{top}{body}</section>'
    ticket = (
        '<div class="c6__tk"><p class="c6__brand">tower・TOSCA・Rin</p>'
        '<p class="c6__amt"><b>600</b><span class="c6__u"><i>円OFF</i><i>クーポン</i></span></p></div>'
    )
    btn = (f'<a class="c6__btn" href="{c["url"]}">クーポンを獲得する</a>' if c["url"]
           else '<span class="c6__btn c6__btn--wait">クーポン準備中</span>')
    return (
        f'{head}<p class="c6__band">期間限定</p><p class="c6__date">12/5(土)20:00〜12/11(金)1:59</p>'
        f'{ticket}'
        '<p class="c6__cond">tower・TOSCA・Rinの<span class="nw">4,500円以上の商品に使える</span></p>'
        f'{btn}</section>'
    )


def main():
    tpl = (ROOT / "template.html").read_text(encoding="utf-8")
    nav = "".join(f'<a href="#{c["key"]}">{esc(c["name"])}</a>' for c in D.CATS)
    rail_nav = (
        '<a href="#fuku">スーパーSALE福袋</a><a href="#ranking">ヒットアイテムランキング</a><a href="#deal">超目玉 半額</a><a href="#deal20">超目玉 20%OFF</a>'
        + "".join(f'<a href="#{c["key"]}">{esc(c["name"])}</a>' for c in D.CATS)
    )
    out = (
        tpl.replace("{{HALF}}", "".join(deal_card(it, 50) for it in D.HALF))
        .replace("{{FUKU}}", "".join(fuku_card(it) for it in D.FUKU))
        .replace("{{OFF20}}", "".join(deal_card(it, 20) for it in D.OFF20))
        .replace("{{CATS}}", "".join(cat_section(c) for c in D.CATS if not c.get("hit")))
        .replace("{{HITS}}", "".join(cat_section(c) for c in D.CATS if c.get("hit")))
        .replace("{{SPARKS}}", sparks())
        .replace("{{RANK}}", rank_board())
        .replace("{{NAV}}", nav)
        .replace("{{RAIL_NAV}}", rail_nav)
        .replace("{{OFF50}}", off(50))
        .replace("{{SHOP}}", D.SHOP)
        .replace("{{TFAL_PAN}}", D.TFAL_PAN)
        .replace("{{COUPON600}}", coupon600())
        .replace("{{START}}", D.PERIOD["start"])
        .replace("{{END}}", D.PERIOD["end"])
    )
    missing = [p for p in ("{{",) if p in out]
    if missing:
        raise SystemExit("テンプレートの差し込み漏れがあります")
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print("index.html を作成しました", len(out), "bytes")


if __name__ == "__main__":
    main()
