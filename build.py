"""Dựng trang tĩnh Tín Hiệu Từ 2099 / Signals From 2099 vào thư mục docs/.

Cách dùng:
    python3 covers.py   # vẽ lại ảnh minh họa (khi thêm bài mới)
    python3 build.py    # dựng toàn bộ trang vào docs/

Thêm bài mới: đặt phần thân bài (HTML) vào src/posts/<ma>.<vi|en>.html,
rồi khai báo một mục trong POSTS bên dưới.
"""
import datetime as dt
import html
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
DOMAIN = "https://signals2099.com"
FB = {"vi": "https://www.facebook.com/profile.php?id=61597063810132",
      "en": "https://www.facebook.com/profile.php?id=61597116548084"}

# ---------------------------------------------------------------- chữ giao diện
T = {
    "vi": dict(
        site="Tín Hiệu Từ 2099", other="en", other_label="English", locale="vi_VN",
        home="Trang chủ", stories="Tín hiệu giải mã", preds="Cổng thời gian", about="Qua bức tường thời gian",
        stories_dir="truyen", preds_dir="du-doan", about_dir="gioi-thieu",
        skip="Bỏ qua, tới nội dung chính",
        tagline="Những thông điệp gửi ngược dòng thời gian",
        kicker="Đang nhận tín hiệu · 2099 → 2026",
        lead="Mỗi đêm, trạm thu bắt được những tín hiệu rất yếu gửi ngược về từ năm 2099. Chúng tôi giải mã "
             "từng mảnh: truyện ngắn và dự đoán về một thế giới đã đổi khác từ ngày AI thức giấc. "
             "Tất cả là hư cấu, ít nhất là cho đến bây giờ.",
        read_latest="Đọc tín hiệu mới nhất", follow="Theo dõi trên Facebook",
        status="Đã giải mã {n} tín hiệu · Tín hiệu gần nhất {d}",
        latest="Tín hiệu mới nhất", others="Các tín hiệu khác", read="Đọc bài", see_all="Xem tất cả",
        station="Trạm thu", station_title="Trạm thu đang dò tám tần số",
        station_desc="Mỗi tần số là một mảng đời sống năm 2099. Tần số sáng là đã giải mã được tín hiệu, bấm vào để đọc.",
        decoded="Đã giải mã · {n} tín hiệu", scanning="Đang dò", unknown="Tần số lạ, chưa giải mã", reserve="Kho dự trữ · mở lần lượt",
        ask="Bạn muốn trạm thu giải mã tần số nào trước? Hãy bình luận trên fanpage.",
        writer="Người viết", about_author="Về tác giả",
        author_blurb="Sunny Kepler là bút danh của một người yêu văn chương, hội họa và có thói quen lắng nghe những điều chưa xảy ra. "
                     "Họ Kepler mượn từ nhà thiên văn đã viết một trong những truyện khoa học viễn tưởng đầu tiên.",
        portrait_alt="Tranh chân dung tác giả Sunny Kepler: khuôn mặt đeo kính viền xanh lá, nét cọ vàng, tím và xanh đậm",
        portrait_cap="Sunny Kepler qua nét cọ.",
        cta_title="Mỗi vài ngày, một tín hiệu mới",
        cta_text="Theo dõi trang để không bỏ lỡ truyện và dự đoán tiếp theo.",
        note_label="Lưu ý.",
        note="Truyện là hư cấu. Dự đoán là tưởng tượng cá nhân, không phải dự báo khoa học hay lời khuyên y tế, tài chính. "
             "Nội dung có sự hỗ trợ của AI; tác giả kiểm duyệt và chịu trách nhiệm.",
        footer="© {y} Sunny Kepler. Nội dung hư cấu và dự đoán viễn tưởng, không phải dự báo khoa học hay lời khuyên y tế, tài chính. "
               "Có sử dụng AI hỗ trợ soạn thảo, kể cả hình minh họa; tác giả kiểm duyệt và chịu trách nhiệm nội dung.",
        freq_label="Tần số", read_next="Đọc tiếp", share="Chia sẻ", copy="Sao chép liên kết", copied="Đã sao chép",
        stories_desc="Truyện ngắn viễn tưởng. Mỗi truyện là một tín hiệu gửi ngược từ năm 2099, đã được trạm thu giải mã.",
        preds_desc="Dự đoán viễn tưởng cá nhân về AI và đời sống con người. Mỗi mốc năm là một cánh cổng thời gian để bạn bước qua.",
        progress="Tiến độ đọc",
    ),
    "en": dict(
        site="Signals From 2099", other="vi", other_label="Tiếng Việt", locale="en_US",
        home="Home", stories="Decoded Signals", preds="Time Gates", about="Through the Wall of Time",
        stories_dir="stories", preds_dir="predictions", about_dir="about",
        skip="Skip to main content",
        tagline="Messages sent back against the current of time",
        kicker="Receiving signal · 2099 → 2026",
        lead="Every night, the receiver picks up faint signals sent back from 2099. We decode them one fragment "
             "at a time: stories and predictions about a world that changed the day AI woke up. "
             "It's all fiction. For now.",
        read_latest="Read the latest signal", follow="Follow on Facebook",
        status="{n} signals decoded · Latest signal {d}",
        latest="Latest signal", others="More signals", read="Read", see_all="See all",
        station="Receiver", station_title="The receiver is scanning eight frequencies",
        station_desc="Each frequency is one part of life in 2099. A lit frequency has a decoded signal: tap it to read.",
        decoded="Decoded · {n} signal(s)", scanning="Scanning", unknown="Strange frequency, not decoded yet", reserve="In reserve · opening in order",
        ask="Which frequency should the receiver decode next? Tell us in the comments on Facebook.",
        writer="The writer", about_author="About the author",
        author_blurb="Sunny Kepler is the pen name of someone who loves literature and painting and listens for things that haven't happened yet. "
                     "The surname comes from the astronomer who wrote one of the earliest works of science fiction.",
        portrait_alt="Painted portrait of the author Sunny Kepler: a face with green-rimmed glasses in strokes of ochre, violet and deep blue",
        portrait_cap="Sunny Kepler, in paint.",
        cta_title="A new signal every few days",
        cta_text="Follow the page so you don't miss the next story or prediction.",
        note_label="Note.",
        note="Stories are fiction. Predictions are personal imagination, not scientific forecasts or medical or financial advice. "
             "Written with help from AI; the author reviews and is responsible for the content.",
        footer="© {y} Sunny Kepler. Fiction and science fiction predictions, not scientific forecasts or medical or financial advice. "
               "Written with help from AI, illustrations included; the author reviews and is responsible for the content.",
        freq_label="Frequency", read_next="Read next", share="Share", copy="Copy link", copied="Copied",
        stories_desc="Short science fiction stories. Each one is a signal sent back from 2099, decoded by the receiver.",
        preds_desc="Personal science fiction predictions about AI and human life. Each milestone is a gate in time for you to step through.",
        progress="Reading progress",
    ),
}

# Trạm thu: 8 tần số. Thứ tự trong danh sách = thứ tự giải mã dự kiến (tần số đã có bài hiện thành ô sáng).
FREQS = [
    ("ai", {"vi": ("Siêu trí tuệ và Người máy", "AI và robot là nhân vật chính: có ý thức, có luật, có quyền, sống cạnh con người."),
            "en": ("Superintelligence and Robots", "AI and robots take the lead role: conscious, lawful, with rights, living alongside us.")}),
    ("body", {"vi": ("Y học và tuổi thọ", "Cơ thể được sửa chữa, tuổi già được chữa, người trăm tuổi vẫn chạy bộ."),
              "en": ("Medicine and Longevity", "Bodies get repaired, aging gets treated, and centenarians still go running.")}),
    ("money", {"vi": ("Tiền và việc làm", "Tiền mặt biến mất, máy làm gần hết việc, con người được trả công bằng gì."),
               "en": ("Money and Work", "Cash disappears, machines do most of the work, and people get paid in new ways.")}),
    ("mind", {"vi": ("Trí tuệ con người", "Não bộ, ký ức, học tập và thế giới ảo: học một ngoại ngữ trong một giấc ngủ."),
              "en": ("The Human Mind", "Brains, memory, learning and virtual worlds: a new language learned in one night's sleep.")}),
    ("space", {"vi": ("Vũ trụ", "Thiên văn và cuộc sống ngoài Trái Đất: em bé đầu tiên chào đời trên Sao Hỏa."),
               "en": ("The Cosmos", "Astronomy and life beyond Earth: the first baby born on Mars.")}),
    ("energy", {"vi": ("Năng lượng và khí hậu", "Điện hợp hạch gần như miễn phí, đồng bằng được cứu khỏi nước biển dâng."),
                "en": ("Energy and Climate", "Fusion power almost free, and river deltas saved from the rising sea.")}),
    ("transport", {"vi": ("Giao thông và đô thị", "Tàu trong ống chân không, phố không đèn đỏ, xe tự tìm đường và chỗ đậu."),
                   "en": ("Transport and Cities", "Vacuum-tube trains, streets without red lights, cars that find their own way.")}),
    ("war", {"vi": ("Chiến tranh và hòa bình", "Chiến tranh không người lính: máy đánh nhau, còn con người tìm cách giữ hòa bình."),
             "en": ("War and Peace", "War without soldiers: machines fight, and people search for ways to keep the peace.")}),
]
# Kho dự trữ: mở lần lượt theo thứ tự, khi đã có bài.
RESERVE = [
    ("arts", {"vi": ("Văn học và nghệ thuật", "Văn chương, âm nhạc, mỹ thuật, phim ảnh: bài hát tự sáng tác theo tâm trạng người nghe."),
              "en": ("Literature and the Arts", "Writing, music, painting and film: songs that compose themselves to fit your mood.")}),
    ("love", {"vi": ("Tình yêu và gia đình", "Máy mai mối biết hai người hợp nhau trước khi họ gặp; người thân đã mất trò chuyện lại với con cháu."),
              "en": ("Love and Family", "Matchmaking machines know two people belong together before they meet.")}),
    ("bio", {"vi": ("Sinh học và lương thực", "Loài đã tuyệt chủng sống lại, thịt nuôi từ tế bào, lúa tự chịu hạn mặn."),
             "en": ("Biology and Food", "Extinct species return, meat grows from cells, rice learns to survive drought and salt.")}),
    ("language", {"vi": ("Ngôn ngữ", "Khi máy dịch tức thì mọi thứ tiếng, tiếng mẹ đẻ còn giữ vai trò gì."),
                  "en": ("Language", "When machines translate every tongue instantly, what is a mother tongue for?")}),
    ("sport", {"vi": ("Thể thao", "Kỷ lục mới khi cơ thể được nâng cấp, và thế nào là thi đấu công bằng."),
               "en": ("Sports", "New records from upgraded bodies, and what a fair game means.")}),
]
FREQ = dict(FREQS)

# ---------------------------------------------------------------- bài viết
# kind: story | pred. Thân bài lấy từ src/posts/<code_file>.<lang>.html
POSTS = [
    dict(code="TH-2099/002", file="th-002", kind="story", date="2026-12-26", freq="body", img="th-002",
         vi=dict(slug="toi-da-thay-het-co-the-minh", read="5 phút đọc",
                 title="Tôi đã thay hết cơ thể mình",
                 desc="Lời kể của một nhà khoa học 115 tuổi gửi về từ năm 2099: khu vườn nội tạng, những người thợ "
                      "trong máu, và một vết thương ông không cho chữa.",
                 alt="Tranh màu nước: nhà khoa học đứng trước gương trong phòng thí nghiệm, bên trái tim nuôi trong bình kính và hai ngọn nến"),
         en=dict(slug="i-have-replaced-my-entire-body", read="5 min read",
                 title="I Have Replaced My Entire Body",
                 desc="A 115-year-old scientist sends word back from 2099: a garden of organs, a billion workers in his "
                      "blood, and the one injury he refused to have cured.",
                 alt="Watercolor of a scientist facing a mirror in his lab, beside a heart growing in a glass jar and two candles")),
    dict(code="TH-2099/DD-04", file="dd-04", kind="pred", date="2026-12-22", freq="mind", img="dd-04",
         vi=dict(slug="canh-cua-cuoi-cung-tri-oc-con-nguoi-2035-2099", read="4 phút đọc",
                 title="Cánh cửa cuối cùng: Trí óc con người, 2035 đến 2099",
                 desc="Bảy cánh cổng của trí óc: từ máy đọc lời nói thầm đến siêu trí tuệ hỏi vũ trụ. "
                      "Mỗi quyền năng mới phải đổi bằng một phần con người.",
                 alt="Tranh màu nước: người trẻ đeo dải thu tín hiệu quanh trán ngồi bên cửa sổ nhìn ra thành phố tương lai"),
         en=dict(slug="the-last-door-the-human-mind-2035-2099", read="4 min read",
                 title="The Last Door: The Human Mind, 2035 to 2099",
                 desc="Seven gates for the human mind, from a device that reads silent speech to a superintelligence "
                      "that questions the universe. Every new power has a price.",
                 alt="Watercolor of a young person wearing a signal band around the forehead, sitting by a window over a future city")),
    dict(code="TH-2099/DD-03", file="dd-03", kind="pred", date="2026-12-11", freq="transport", img="dd-03",
         vi=dict(slug="7-canh-cong-thoi-gian-cua-nhung-con-duong-2035-2099", read="4 phút đọc",
                 title="7 cánh cổng thời gian của những con đường, 2035 đến 2099",
                 desc="Bảy cánh cổng, mỗi mười năm một cánh, từ tấm bằng lái xe cuối cùng đến ngày "
                      "đôi chân trở thành phương tiện xa xỉ nhất hành tinh.",
                 alt="Tranh màu nước: thành phố xanh, bãi đỗ xe nhiều tầng phủ cây và thác nước, tàu chạy trong ống kính, nhà nổi trên biển"),
         en=dict(slug="7-time-gates-for-the-road-2035-2099", read="4 min read",
                 title="7 Time Gates for the Road, 2035 to 2099",
                 desc="Seven gates, one every ten years, from the last driver’s license ever issued to the day "
                      "your own two feet become the planet’s ultimate luxury.",
                 alt="Watercolor of a green city: a parking garage overgrown with trees and waterfalls, trains in glass tubes, floating houses on the sea")),
    dict(code="TH-2099/DD-02", file="dd-02", kind="pred", date="2026-12-10", freq="money", img="dd-02",
         vi=dict(slug="la-so-tram-nam-tien-va-viec-lam-2035-2099", read="5 phút đọc",
                 title="Một trăm năm nữa, ai còn phải đi làm? 7 cánh cổng thời gian của tiền và việc làm",
                 desc="Bảy cánh cổng, mỗi mười năm một cánh, từ người sếp không có nhịp tim đến ngày chữ "
                      "\u201cthất nghiệp\u201d bị xóa khỏi từ điển. Một mắt ngắm sao, một mắt nhìn số liệu.",
                 alt="Tranh màu nước: Kepler bên kính viễn vọng giữa trời sao, xung quanh là bảy cánh cổng thời gian dẫn tới những thế giới khác nhau"),
         en=dict(slug="hundred-year-horoscope-money-and-work-2035-2099", read="5 min read",
                 title="A Hundred Years From Now, Who Still Has to Work? 7 Time Gates for Money and Work",
                 desc="Seven gates, one every ten years, from a boss with no heartbeat to the day the word "
                      "\u201cunemployed\u201d is deleted from the dictionary. One eye on the stars, one eye on the data.",
                 alt="Watercolor: Kepler at his telescope beneath a starry sky, surrounded by seven time gates opening onto different worlds")),
    dict(code="TH-2099/DD-01", file="dd-01", kind="pred", date="2026-12-09", freq="body", img="dd-01",
         vi=dict(slug="10-du-doan-vien-tuong-ai-co-the-2030-2075", read="4 phút đọc",
                 title="10 dự đoán viễn tưởng của tôi về AI và cơ thể con người, 2030 đến 2075",
                 desc="Mười mốc, mỗi mốc năm năm một sự kiện, từ chiếc điện thoại biết bạn ốm trước khi bạn thấy mệt "
                      "đến một thế giới nơi cái chết là một lựa chọn.",
                 alt="Đường nhịp tim chuyển thành dòng thời gian từ năm 2030 đến 2075 giữa các tế bào"),
         en=dict(slug="10-sci-fi-predictions-ai-human-body-2030-2075", read="3 min read",
                 title="My 10 science fiction predictions for AI and the human body, 2030 to 2075",
                 desc="Ten milestones, one event every five years, from a phone that knows you are sick before you "
                      "feel tired to a world where death is a choice.",
                 alt="A heartbeat line turning into a timeline from 2030 to 2075, drawn among living cells")),
    dict(code="TH-2099/001", file="th-001", kind="story", date="2026-12-06", freq="ai", img="th-001", img_vi="th-001-vi",
         vi=dict(slug="tam-guong-duoi-chan-tam-dao", read="4 phút đọc", title="Tấm gương dưới chân Tam Đảo",
                 desc="Một kỹ sư bước vào trung tâm dữ liệu bỏ hoang và tìm thấy một xã hội của máy: có người tốt, "
                      "có kẻ xấu, có luật ngăn kẻ xấu, và có kẻ giỏi tìm kẽ hở của luật.",
                 alt="Kỹ sư ngồi trước chiếc máy tính cũ trong phòng máy chủ bỏ hoang, dây leo phủ kín các dãy máy còn sáng đèn"),
         en=dict(slug="the-mirror-beneath-mount-rainier", read="4 min read", title="The Mirror Beneath Mount Rainier",
                 desc="An engineer walks into an abandoned data center and finds a society built by machines, with good "
                      "ones and bad ones, laws to stop the bad ones, and clever ones who find the gaps in the laws.",
                 alt="A data center at the foot of a mountain, its server racks still lit and reflected in the floor like a mirror")),
    dict(code="TH-2099/000", file="th-000", kind="story", date="2026-12-06", freq=None, img="th-000",
         vi=dict(slug="tin-hieu-dau-tien", read="2 phút đọc", title="Tín hiệu đầu tiên",
                 desc="Đêm ấy, trạm thu bắt được một tín hiệu rất yếu, lặp lại đều đặn như ai đó đang cố nói chuyện "
                      "qua bức tường. Nó đến từ năm 2099.",
                 alt="Sóng tín hiệu từ năm 2099 đi xuyên qua vết nứt của bức tường thời gian về năm 2026"),
         en=dict(slug="first-signal", read="2 min read", title="First Signal",
                 desc="That night, the receiver caught a faint signal repeating at a steady rhythm, like someone trying "
                      "to talk through a wall. It came from 2099.",
                 alt="A signal wave from 2099 passing through a crack in the wall of time to reach 2026")),
]
POSTS.sort(key=lambda p: (p["date"], p["code"]), reverse=True)


# ---------------------------------------------------------------- tiện ích
def e(s):
    return html.escape(s, quote=True)


def fdate(iso, lang):
    d = dt.date.fromisoformat(iso)
    return d.strftime("%d/%m/%Y") if lang == "vi" else f"{d.strftime('%B')} {d.day}, {d.year}"


def section_dir(kind, lang):
    return T[lang]["stories_dir"] if kind == "story" else T[lang]["preds_dir"]


def post_path(p, lang):
    return f"{lang}/{section_dir(p['kind'], lang)}/{p[lang]['slug']}/index.html"


def rel(frm, to):
    """Liên kết tương đối từ tệp frm tới tệp to (chạy được cả khi mở từ ổ đĩa lẫn trên tên miền)."""
    r = os.path.relpath(to, os.path.dirname(frm) or ".")
    return r.replace(os.sep, "/")


def clean_url(path):
    return DOMAIN + "/" + re.sub(r"index\.html$", "", path)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


BRAND_SVG = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="14" fill="#0B1020"/>'
             '<g fill="none" stroke="#35E0C2" stroke-width="3.4" stroke-linecap="round"><path d="M18 24a20 20 0 0 1 28 0" opacity=".45"/>'
             '<path d="M23 29a13 13 0 0 1 18 0" opacity=".75"/></g><circle cx="32" cy="38" r="5.2" fill="#FFB454"/></svg>')


# ---------------------------------------------------------------- khung trang
def page(path, lang, title, desc, body, alt_path=None, og_type="website", og_img="assets/og.png", ld=None,
         current=None, extra_head=""):
    t = T[lang]
    a = lambda to: rel(path, to)
    other = t["other"]
    alt_path = alt_path or f"{other}/index.html"
    nav = []
    for key, to in (("home", f"{lang}/index.html"), ("preds", f"{lang}/{t['preds_dir']}/index.html"),
                    ("stories", f"{lang}/{t['stories_dir']}/index.html"), ("about", f"{lang}/{t['about_dir']}/index.html")):
        cur = ' aria-current="page"' if current == key else ""
        nav.append(f'<li><a href="{a(to)}"{cur}>{t[key]}</a></li>')
    full_title = title if title == t["site"] else f"{title} | {t['site']}"
    ld_json = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{clean_url(path)}">
<link rel="alternate" hreflang="{lang}" href="{clean_url(path)}"><link rel="alternate" hreflang="{other}" href="{clean_url(alt_path)}">
<meta name="theme-color" content="#0B1020">
<meta property="og:site_name" content="{e(t['site'])}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{clean_url(path)}">
<meta property="og:image" content="{DOMAIN}/{og_img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{a('assets/favicon.svg')}" type="image/svg+xml">
<link rel="alternate" type="application/atom+xml" title="{e(t['site'])}" href="{a(lang + '/feed.xml')}">
<link rel="preload" href="{a('assets/fonts/space-grotesk-latin-700-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a('assets/style.css')}">
{extra_head}{ld_json}
</head>
<body class="lang-{lang}">
<a class="skip" href="#main">{t['skip']}</a>
<header class="site"><div class="wrap">
<a class="brand" href="{a(lang + '/index.html')}">{BRAND_SVG}<span>{t['site']}</span></a>
<a class="lang" href="{a(alt_path)}" hreflang="{other}" lang="{other}" data-setlang="{other}">{t['other_label']}</a>
<nav aria-label="Menu"><ul>{''.join(nav)}</ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div class="f-brand">{BRAND_SVG}<div><strong>{t['site']}</strong><span>{t['tagline']}</span></div></div>
<p>{t['footer'].format(y=dt.date.today().year)}</p>
<p class="f-links"><a href="{FB[lang]}" rel="noopener" target="_blank">Facebook</a> · <a href="{a(lang + '/feed.xml')}">RSS</a> · <a href="{a(alt_path)}" hreflang="{other}" lang="{other}" data-setlang="{other}">{t['other_label']}</a></p>
</div></footer>
<script src="{a('assets/site.js')}" defer></script>
</body>
</html>
"""


def badge_row(p, lang, with_freq=True):
    t = T[lang]
    parts = [f'<span class="badge">{p["code"]}</span>', f"<span>{fdate(p['date'], lang)}</span>", f"<span>{p[lang]['read']}</span>"]
    if with_freq and p["freq"]:
        parts.append(f'<span class="fq">{FREQ[p["freq"]][lang][0]}</span>')
    return '<div class="tag">' + "".join(parts) + "</div>"


def card(p, lang, frm, featured=False):
    t = T[lang]
    href = rel(frm, post_path(p, lang))
    img = rel(frm, f"assets/img/{p.get('img_' + lang, p['img'])}.svg")
    cls = "card feat" if featured else "card"
    lazy = "" if featured else ' loading="lazy"'
    return (f'<article class="{cls}"><figure class="cover"><img src="{img}" width="1600" height="900" alt="{e(p[lang]["alt"])}"'
            f'{lazy} decoding="async"></figure><div class="c-body">{badge_row(p, lang)}'
            f'<h3><a href="{href}">{e(p[lang]["title"])}</a></h3><p>{e(p[lang]["desc"])}</p>'
            f'<span class="more">{t["read"]} <span aria-hidden="true">→</span></span></div></article>')


# ---------------------------------------------------------------- các trang
def home(lang):
    t = T[lang]
    path = f"{lang}/index.html"
    a = lambda to: rel(path, to)
    latest = POSTS[0]
    counts = {}
    for p in POSTS:
        if p["freq"]:
            counts[p["freq"]] = counts.get(p["freq"], 0) + 1
    on, off = [], []
    for key, names in FREQS:
        name, line = names[lang]
        if key in counts:
            target = next(p for p in POSTS if p["freq"] == key)
            on.append(f'<a class="freq on" href="{a(post_path(target, lang))}"><span class="st"><span class="bars" aria-hidden="true">'
                      f'<i></i><i></i><i></i></span>{t["decoded"].format(n=counts[key])}</span><h3>{name}</h3><p>{line}</p></a>')
        else:
            off.append(f'<li title="{e(line)}"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>{name}</li>')
    off.append(f'<li class="unk"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>{t["unknown"]}</li>')
    res = "".join(f'<li title="{e(v[lang][1])}"><span class="n">{i:02d}</span>{v[lang][0]}</li>' for i, (k, v) in enumerate(RESERVE, 1))
    status = t["status"].format(n=len(POSTS), d=fdate(latest["date"], lang))
    others = "".join(card(p, lang, path) for p in POSTS[1:])
    body = f"""<section class="hero">
<img class="hero-art" src="{a('assets/img/hero.svg')}" width="1600" height="900" alt="" fetchpriority="high">
<div class="wrap hero-in">
<p class="kicker"><span class="rec" aria-hidden="true"></span>{t['kicker']}</p>
<h1 data-decode>{t['site']}</h1>
<p class="lead">{t['lead']}</p>
<div class="btns"><a class="btn primary" href="{a(post_path(latest, lang))}">{t['read_latest']}</a><a class="btn" href="{FB[lang]}" rel="noopener" target="_blank">{t['follow']}</a></div>
<p class="status">{status}<span class="cur" aria-hidden="true">▍</span></p>
</div></section>
<div class="wrap">
<section class="block"><h2 class="sec">{t['latest']}</h2>{card(latest, lang, path, featured=True)}</section>
{f'<section class="block"><h2 class="sec">{t["others"]}</h2><div class="cards">{others}</div></section>' if others else ''}
<section class="block" id="tram-thu"><h2 class="sec">{t['station']}</h2><p class="radar-title">{t['station_title']}</p>
<p class="radar-desc">{t['station_desc']}</p>
<div class="radar">{''.join(on)}</div>
<div class="scan"><p class="scan-h"><span class="dot" aria-hidden="true"></span>{t['scanning']}</p><ul>{''.join(off)}</ul>
<p class="scan-h res-h"><span class="dot off" aria-hidden="true"></span>{t['reserve']}</p><ol class="reserve">{res}</ol>
<p class="scan-ask"><a href="{FB[lang]}" rel="noopener" target="_blank">{t['ask']}</a></p></div></section>
<section class="block two">
<a class="sect-link" href="{a(f"{lang}/{t['preds_dir']}/index.html")}"><span class="badge">{t['preds']}</span><h3>{t['preds']}</h3><p>{t['preds_desc']}</p><span class="more">{t['see_all']} →</span></a>
<a class="sect-link" href="{a(f"{lang}/{t['stories_dir']}/index.html")}"><span class="badge">{t['stories']}</span><h3>{t['stories']}</h3><p>{t['stories_desc']}</p><span class="more">{t['see_all']} →</span></a>
</section>
<section class="block"><h2 class="sec">{t['writer']}</h2><div class="author-card">
<figure class="thumb"><img src="{a('assets/sunny-kepler.jpg')}" width="720" height="1017" alt="{e(t['portrait_alt'])}" loading="lazy" decoding="async"></figure>
<div><h3>Sunny Kepler</h3><p>{t['author_blurb']}</p><a class="more" href="{a(f"{lang}/{t['about_dir']}/index.html")}">{t['about_author']} →</a></div>
</div></section>
{cta(lang)}
</div>"""
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": t["site"], "url": clean_url(path),
          "inLanguage": lang, "description": t["lead"]}
    return path, page(path, lang, t["site"], t["lead"], body, alt_path=f"{t['other']}/index.html", ld=ld, current="home")


def cta(lang):
    t = T[lang]
    return (f'<section class="cta"><div><h2>{t["cta_title"]}</h2><p>{t["cta_text"]}</p></div>'
            f'<a class="btn primary" href="{FB[lang]}" rel="noopener" target="_blank">{t["follow"]}</a></section>')


def listing(lang, kind):
    t = T[lang]
    key = "stories" if kind == "story" else "preds"
    d = section_dir(kind, lang)
    path = f"{lang}/{d}/index.html"
    other = t["other"]
    alt = f"{other}/{section_dir(kind, other)}/index.html"
    items = [p for p in POSTS if p["kind"] == kind]
    desc = t[key + "_desc"]
    body = (f'<div class="wrap"><section class="block page-head"><p class="crumbs"><a href="{rel(path, lang + "/index.html")}">{t["home"]}</a> / {t[key]}</p>'
            f'<h1>{t[key]}</h1><p class="sub">{desc}</p></section>'
            f'<section class="block"><div class="cards">{"".join(card(p, lang, path) for p in items)}</div></section>{cta(lang)}</div>')
    return path, page(path, lang, t[key], desc, body, alt_path=alt, current=key)


def article(p, lang):
    t = T[lang]
    path = post_path(p, lang)
    a = lambda to: rel(path, to)
    other = t["other"]
    key = "stories" if p["kind"] == "story" else "preds"
    d = section_dir(p["kind"], lang)
    m = p[lang]
    prose = read(os.path.join(ROOT, "src", "posts", f"{p['file']}.{lang}.html"))
    pcls = "prose timeline" if p["kind"] == "pred" else "prose"
    url = clean_url(path)
    share_fb = "https://www.facebook.com/sharer/sharer.php?u=" + html.escape(url, quote=True)
    nxt = [q for q in POSTS if q is not p][:2]
    og = f"assets/og/{p['img']}-{lang}.jpg"
    chip = (f' <a class="chip" href="{a(lang + "/index.html")}#tram-thu">{t["freq_label"]}: {FREQ[p["freq"]][lang][0]}</a>'
            if p["freq"] else "")
    body = f"""<div class="progress" aria-hidden="true"><i></i></div>
<div class="wrap">
<article class="post">
<p class="crumbs"><a href="{a(lang + '/index.html')}">{t['home']}</a> / <a href="{a(f'{lang}/{d}/index.html')}">{t[key]}</a></p>
<figure class="post-cover"><img src="{a('assets/img/' + p.get('img_' + lang, p['img']) + '.svg')}" width="1600" height="900" alt="{e(m['alt'])}" fetchpriority="high"></figure>
<div class="post-head"><span class="badge">{p['code']}</span>{chip}
<h1>{e(m['title'])}</h1>
<div class="meta"><span>Sunny Kepler</span><span>{fdate(p['date'], lang)}</span><span>{m['read']}</span></div></div>
<div class="{pcls}">
{prose.strip()}
</div>
<p class="signoff">Sunny Kepler</p>
<div class="share"><span>{t['share']}:</span><a class="btn sm" href="{share_fb}" rel="noopener" target="_blank">Facebook</a><button class="btn sm" type="button" data-copy="{url}" data-done="{t['copied']}">{t['copy']}</button></div>
<div class="after notice"><strong>{t['note_label']}</strong> {t['note']}</div>
</article>
{f'<section class="block"><h2 class="sec">{t["read_next"]}</h2><div class="cards">{"".join(card(q, lang, path) for q in nxt)}</div></section>' if nxt else ''}
{cta(lang)}
</div>"""
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": m["title"], "description": m["desc"],
          "datePublished": p["date"], "inLanguage": lang, "author": {"@type": "Person", "name": "Sunny Kepler"},
          "mainEntityOfPage": url, "image": f"{DOMAIN}/{og}"}
    return path, page(path, lang, m["title"], m["desc"], body, alt_path=post_path(p, other), og_type="article",
                      og_img=og, ld=ld, current=key)


def about(lang):
    t = T[lang]
    path = f"{lang}/{t['about_dir']}/index.html"
    other = t["other"]
    prose = read(os.path.join(ROOT, "src", "pages", f"about.{lang}.html"))
    body = f"""<div class="wrap"><article class="post">
<p class="crumbs"><a href="{rel(path, lang + '/index.html')}">{t['home']}</a> / {t['about']}</p>
<h1>{t['about']}</h1>
<div class="about-grid">
<div class="prose">
{prose.strip()}
</div>
<figure class="portrait"><img src="{rel(path, 'assets/sunny-kepler.jpg')}" width="720" height="1017" alt="{e(t['portrait_alt'])}" loading="lazy" decoding="async"><figcaption>{t['portrait_cap']}</figcaption></figure>
</div>
</article>{cta(lang)}</div>"""
    desc = t["author_blurb"]
    return path, page(path, lang, t["about"], desc, body, alt_path=f"{other}/{T[other]['about_dir']}/index.html", current="about")


def feed(lang):
    t = T[lang]
    upd = POSTS[0]["date"] + "T00:00:00+07:00"
    entries = []
    for p in POSTS:
        u = clean_url(post_path(p, lang))
        entries.append(f"<entry><title>{e(p[lang]['title'])}</title><link href=\"{u}\"/><id>{u}</id>"
                       f"<updated>{p['date']}T00:00:00+07:00</updated><summary>{e(p[lang]['desc'])}</summary></entry>")
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{lang}">'
            f"<title>{e(t['site'])}</title><link href=\"{clean_url(lang + '/index.html')}\"/>"
            f"<link rel=\"self\" href=\"{DOMAIN}/{lang}/feed.xml\"/><id>{clean_url(lang + '/index.html')}</id>"
            f"<updated>{upd}</updated><author><name>Sunny Kepler</name></author>{''.join(entries)}</feed>\n")


def root_index():
    """Trang gốc: tự chuyển vào bản tiếng Việt; trình duyệt dùng ngôn ngữ khác thì vào bản tiếng Anh."""
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tín Hiệu Từ 2099 | Signals From 2099</title>
<meta name="claude:search" content="Bản xem thử trang web song ngữ Việt Anh về truyện ngắn và dự đoán viễn tưởng về trí tuệ nhân tạo. Trang mở thẳng bản tiếng Việt, có nút chuyển sang tiếng Anh; người xem đọc truyện, dòng thời gian dự đoán, trạm thu các tần số và trang giới thiệu tác giả. Giao diện tối, ảnh minh họa ăng ten và trời sao, màu xanh ngọc và hổ phách, giống một tạp chí khoa học viễn tưởng trực tuyến.">
<meta name="description" content="Truyện và dự đoán viễn tưởng về thế giới đổi thay từ ngày AI xuất hiện. Science fiction stories and predictions about a world that changed the day AI showed up.">
<link rel="canonical" href="{DOMAIN}/">
<link rel="alternate" hreflang="vi" href="{DOMAIN}/vi/"><link rel="alternate" hreflang="en" href="{DOMAIN}/en/"><link rel="alternate" hreflang="x-default" href="{DOMAIN}/vi/">
<meta property="og:title" content="Tín Hiệu Từ 2099 | Signals From 2099">
<meta property="og:image" content="{DOMAIN}/assets/og.png">
<meta property="og:url" content="{DOMAIN}/">
<meta name="theme-color" content="#0B1020">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<script>
(function(){{var l=null;try{{l=localStorage.getItem("lang")}}catch(e){{}}
if(l!=="vi"&&l!=="en"){{var ls=(navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||"vi"]);
l="vi";var vi=false,other=false;for(var i=0;i<ls.length;i++){{var x=String(ls[i]).toLowerCase();if(x.indexOf("vi")===0){{vi=true;break}}other=true}}
if(!vi&&other)l="en"}}
location.replace(l+"/index.html")}})();
</script>
<noscript><meta http-equiv="refresh" content="0; url=vi/index.html"></noscript>
<style>body{{margin:0;background:#0B1020;color:#E8ECF4;font:16px/1.6 system-ui,sans-serif;display:grid;place-items:center;min-height:100vh}}a{{color:#35E0C2;margin:0 10px}}</style>
</head>
<body><p><a href="vi/index.html">Tín Hiệu Từ 2099</a> · <a href="en/index.html" lang="en">Signals From 2099</a></p></body>
</html>
"""


def not_found():
    return """<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mất tín hiệu | Signal lost</title><meta name="robots" content="noindex">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css"></head>
<body><main class="lost"><div>
<p class="kicker"><span class="rec" aria-hidden="true"></span>404 · Mất tín hiệu</p>
<h1>Trạm thu không bắt được tín hiệu này</h1>
<p>Trang bạn tìm có thể đã đổi địa chỉ, hoặc chưa được gửi về từ năm 2099.</p>
<p lang="en">Signal lost. This page may have moved, or it has not been sent back from 2099 yet.</p>
<div class="btns"><a class="btn primary" href="/vi/">Về trang chủ</a><a class="btn" href="/en/" lang="en">Go to the English home</a></div>
</div></main></body></html>
"""


def sitemap(paths):
    urls = "".join(f"<url><loc>{clean_url(p)}</loc></url>" for p in paths)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'


# ---------------------------------------------------------------- chạy
def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "static"), os.path.join(OUT, "assets"))
    pages = []
    for lang in ("vi", "en"):
        for fn in (home, about):
            pages.append(fn(lang))
        for kind in ("pred", "story"):
            pages.append(listing(lang, kind))
        for p in POSTS:
            pages.append(article(p, lang))
        write(f"{lang}/feed.xml", feed(lang))
    for path, text in pages:
        write(path, text)
    write("index.html", root_index())
    write("404.html", not_found())
    write("CNAME", "signals2099.com\n")
    write(".nojekyll", "")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    write("sitemap.xml", sitemap([p for p, _ in pages]))
    print(f"Đã dựng {len(pages)} trang vào {OUT}")


if __name__ == "__main__":
    main()
