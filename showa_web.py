import streamlit as st
import random
import time
import urllib.request
import json

# ページ設定
st.set_page_config(
    page_title="昭和女子大学附属昭和中 4教科Web演習",
    page_icon="🌸",
    layout="wide"
)

# セッション状態の初期化
if "math_score" not in st.session_state:
    st.session_state.math_score = 0
    st.session_state.math_total = 0
    st.session_state.math_q_id = 0

if "jp_pool" not in st.session_state:
    st.session_state.jp_pool = [
        {"q": "【四字熟語】他人の意見や周りの状況にすぐ流され、自分の考えがないこと。（漢字4文字）", "a": "付和雷同", "exp": "「付和」は人の意見にすぐ賛成すること、「雷同」は雷が鳴ると万物が響き合うように同調することです。"},
        {"q": "【四字熟語】自分の言ったことと、実際の行動がぴったり一致していること。（漢字4文字）", "a": "言行一致", "exp": "口で言ったことと行動が矛盾しない、誠実な様子を表します。"},
        {"q": "【四字熟語】おたがいに励まし合い、競争しながら共に向上していくこと。（漢字4文字）", "a": "切磋琢磨", "exp": "玉や石を切ったりみがいたりするように、仲間と努力し合う意味です。"},
        {"q": "【四字熟語】最初は勢いがよいが、終わりになるにつれて勢いが衰えてしまうこと。（漢字4文字）", "a": "竜頭蛇尾", "exp": "頭は竜のように立派なのに、しっぽは蛇のように細いことから来ています。"},
        {"q": "【慣用句】これまでの努力や苦労がむだになってしまうこと。「〇〇の泡（あわ）」の〇〇に入る漢字1文字は？", "a": "水", "exp": "「水の泡（みずのあわ）」＝努力がむだになり、消えてしまうこと。"},
        {"q": "【慣用句】思いがけない出来事に非常に驚くこと。「〇〇を抜かす」の〇〇に入る漢字1文字は？", "a": "腰", "exp": "「腰を抜かす」＝あまりに驚いて立ち上がれなくなるほどの様子を表します。"},
        {"q": "【慣用句】物事の大切な急所や核心をズバリと突くこと。「〇〇を射る（いる）」の〇〇に入る漢字2文字は？", "a": "正鵠", "exp": "「正鵠を射る（せいこくをいる）」と読みます。弓の的の中心を射抜くことが由来です。"},
        {"q": "【ことわざ】失敗を恐れずに、まず思い切ってやってみること。「〇〇より産むが易し」の〇〇に入る漢字1文字は？", "a": "案", "exp": "「案ずるより産むが易し」＝始める前はあれこれ心配するが、実際にやってみると意外に簡単だという意味です。"},
        {"q": "【ことわざ】どんなに上手な人でも、ときには失敗することがある。「〇〇も木から落ちる」の〇〇に入るカタカナ2文字は？", "a": "サル", "exp": "「サルも木から落ちる」＝木登りが得意なサルでも落ちることがある、という意味です。"},
        {"q": "【ことわざ】急いで物事をしようとすると、かえって失敗して時間がかかること。「急がば〇〇」の〇〇に入る言葉は？（ひらがな3文字）", "a": "まわれ", "exp": "「急がば回れ」＝危険な近道よりも、安全な遠回りをした方が結局は早く着くという教えです。"},
        {"q": "【ことわざ】少しの利益を得ようとして、かえって大きな損をすること。「〇〇ほしさに肉を切る」の〇〇に入る漢字1文字は？", "a": "皮", "exp": "「皮ほしさに肉を切る」＝目先の小さな欲にとらわれて大切なものを失うたとえです。"},
        {"q": "【四字熟語】一人の力ではどうにもならず、孤立して助けがない状態。（漢字4文字）", "a": "孤立無援", "exp": "仲間が離れて一人ぼっちになり、助けてくれる人がいない様子です。"}
    ]
    st.session_state.jp_score = 0
    st.session_state.jp_total = 0
    st.session_state.jp_q_id = 0

if "sci_pool" not in st.session_state:
    st.session_state.sci_pool = [
        {"q": "植物が光のエネルギーを使って、水と二酸化炭素からデンプンと酸素をつくる働きは？", "a": "光合成", "exp": "葉の葉緑体で行われる大切なはたらきです。"},
        {"q": "ふりこが1往復する時間は、ふりこの「おもりの重さ」「ふれはば」「長さ」のうち何で決まる？", "a": "長さ", "exp": "ふりこの長さが長いほど、1往復する時間は長くなります。"},
        {"q": "二酸化炭素を石灰水に通すと、何色ににごりますか？（漢字1文字）", "a": "白", "exp": "石灰水は二酸化炭素と反応して白くにごります。"},
        {"q": "流れる水のはたらきで、川の外側の岸がけずられるはたらきは？（ひらがな可）", "a": "しん食", "exp": "カーブの外側は流れが速いため「しん食」、内側は「たい積」が起こります。"},
        {"q": "ヒトの血液中で、肺から全身へ酸素を運ぶはたらきをする成分は？", "a": "赤血球", "exp": "赤血球に含まれるヘモグロビンが酸素を運びます。"},
        {"q": "水よう液の性質を調べるとき、リトマス紙の「青色」を「赤色」に変えるのは何性？", "a": "酸性", "exp": "「あ（青）からあ（赤）へ変わったら酸性」と覚えましょう。"}
    ]
    st.session_state.sci_score = 0
    st.session_state.sci_total = 0
    st.session_state.sci_q_id = 0
    st.session_state.sci_times = []

if "soc_pool" not in st.session_state:
    st.session_state.soc_pool = [
        {"q": "夏に南東の季節風がふき、太平洋側で降水量が多くなる日本の気候区分は？", "a": "太平洋側の気候", "exp": "冬は北西の季節風が山脈にぶつかるため、太平洋側は乾燥します。"},
        {"q": "1192年（または1185年）に鎌倉幕府を開いた初代将軍は誰？", "a": "源頼朝", "exp": "朝廷から征夷大将軍に任命され、武士による政治を始めました。"},
        {"q": "日本国憲法の3つの基本原理は「国民主権」「平和主義」と、もう1つは何？", "a": "基本的人権の尊重", "exp": "すべての人が生まれながらに持つ権利を大切にする考え方です。"},
        {"q": "日本三景の1つで、京都府北部の宮津湾にある砂州（さす）は？", "a": "天橋立", "exp": "松島（宮城県）・天橋立（京都府）・厳島（広島県）が日本三景です。"},
        {"q": "1600年に徳川家康が石田三成らの西軍を破った、天下分け目の戦いは？", "a": "関ヶ原の戦い", "exp": "現在の岐阜県関ケ原町で行われた戦いです。"},
        {"q": "日本の都道府県の中で、面積が最も小さいのはどこ？", "a": "香川県", "exp": "四国地方にある香川県が日本で最も面積が小さい都道府県です。"}
    ]
    st.session_state.soc_score = 0
    st.session_state.soc_total = 0
    st.session_state.soc_q_id = 0
    st.session_state.soc_times = []

if "exam_history" not in st.session_state:
    st.session_state.exam_history = []

# ==========================================
# ご意見番（学習データ分析ロジック）
# ==========================================
def get_advisor_summary():
    m_tot, m_ok = st.session_state.math_total, st.session_state.math_score
    j_tot, j_ok = st.session_state.jp_total, st.session_state.jp_score
    s_tot, s_ok = st.session_state.sci_total, st.session_state.sci_score
    c_tot, c_ok = st.session_state.soc_total, st.session_state.soc_score

    all_tot = m_tot + j_tot + s_tot + c_tot
    all_ok = m_ok + j_ok + s_ok + c_ok

    if all_tot == 0:
        return "まだ演習データがありません。まずは各教科を3問ずつ、または「⏱️ 4科目総合テスト」を1回解いて実力を見せてください！"

    rates = {}
    if m_tot > 0: rates["算数"] = m_ok / m_tot
    if j_tot > 0: rates["国語（語彙）"] = j_ok / j_tot
    if s_tot > 0: rates["理科"] = s_ok / s_tot
    if c_tot > 0: rates["社会"] = c_ok / c_tot

    weakest = min(rates, key=rates.get)
    strongest = max(rates, key=rates.get)
    overall_rate = int((all_ok / all_tot) * 100)

    if overall_rate >= 85 and all_tot >= 10:
        return f"現在の全体正答率は {overall_rate}%。{strongest}が特に仕上がっています。この調子で「4科目総合テスト」のタイム短縮に挑みましょう！"
    elif rates[weakest] < 0.6:
        return f"全体正答率は {overall_rate}% です。今は「{weakest}」（正答率 {int(rates[weakest]*100)}%）が最大の伸びしろ！ここを重点的に固めましょう。"
    else:
        return f"全体正答率は {overall_rate}%。バランス良く解けていますが、「{weakest}」の精度をあと1割上げると合格圏がグッと近づきます。"

# ==========================================
# 問題生成ヘルパー関数
# ==========================================
def gen_math_item(selected_sub="全ジャンルミックス"):
    if selected_sub == "逆算（基本・カッコ付き）":
        mode = random.choice(["gyakusan1", "gyakusan2"])
    elif selected_sub == "速さ・割合の文章題":
        mode = random.choice(["speed", "percent"])
    else:
        mode = random.choice(["gyakusan1", "gyakusan2", "speed", "percent"])

    if mode == "gyakusan1":
        x, a, b = random.randint(3, 18), random.randint(2, 9), random.randint(4, 25)
        total = a * x + b
        return f"【逆算】 {a} × □ ＋ {b} ＝ {total} のとき、□に入る数は？（半角数字）", str(x), f"({total} － {b}) ÷ {a} ＝ {x}"
    elif mode == "gyakusan2":
        x, a, b, c = random.randint(3, 15), random.randint(2, 8), random.randint(3, 15), random.randint(2, 10)
        total = a * (x + b) - c
        return f"【応用逆算】 {a} × (□ ＋ {b}) － {c} ＝ {total} のとき、□に入る数は？（半角数字）", str(x), f"({total} ＋ {c}) ÷ {a} － {b} ＝ {x}"
    elif mode == "speed":
        spd = random.choice([40, 50, 60, 70, 80])
        hr = random.randint(2, 6)
        return f"【速さ】時速 {spd} kmで走る車が {spd * hr} km進むのに何時間かかりますか？（半角数字）", str(hr), f"{spd * hr} ÷ {spd} ＝ {hr} 時間"
    else:
        base = random.choice([200, 400, 500, 800, 1000, 2000])
        rate = random.choice([10, 20, 25, 30, 40])
        ans = int(base * rate / 100)
        return f"【割合】定価 {base} 円の品物の {rate}％ 引きの「値引き額」は何円ですか？（半角数字）", str(ans), f"{base} × {rate/100} ＝ {ans} 円"

def gen_sci_calc():
    w1 = random.choice([10, 20, 30, 40])
    d1 = random.randint(2, 6)
    d2 = random.choice([2, 5, 10])
    w2 = int((w1 * d1) / d2)
    return {
        "q": f"【てこの計算】支点から左に {d1}cm に {w1}g のおもりをつるしました。右に {d2}cm につるしてつり合わせるには何g？（半角数字）",
        "a": str(w2),
        "exp": f"({w1} × {d1}) ÷ {d2} ＝ {w2}g です。"
    }

def gen_soc_calc():
    lon = random.choice([15, 30, 45, 60, 75, 90, 120, 135])
    diff = int(lon / 15)
    return {
        "q": f"【時差の計算】日本の標準時子午線（東経135度）と、経度が {lon} 度ちがう都市との時差は何時間？（半角数字）",
        "a": str(diff),
        "exp": f"1時間に15度回転するため、{lon} ÷ 15 ＝ {diff}時間です。"
    }

# ==========================================
# AI連携用関数（Gemini API呼び出し）
# ==========================================
def ask_gemini_api(api_key, prompt_text):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key.strip()}"
    payload = {
        "contents": [{"parts": [{"text": prompt_text}]}]
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=20) as res:
        result = json.loads(res.read().decode("utf-8"))
        return result["candidates"][0]["content"]["parts"][0]["text"]

# ==========================================
# 左側サイドバー（目次・ナビゲーション・ご意見番）
# ==========================================
with st.sidebar:
    st.title("📚 学習目次")
    st.caption("昭和女子大学附属昭和中学校 対策")
    st.divider()

    menu = st.radio(
        "ページを選んでください：",
        [
            "🏠 0. トップ・学習の記録",
            "🎓 6. 受験のプロ・ご意見番",
            "⏱️ 5. 4科目総合テスト（10分）",
            "📐 1. 算数（計算・文章題）",
            "✍️ 2. 国語（100字作文・語彙）",
            "🔬 3. 理科（一問一答・計算）",
            "🌍 4. 社会（一問一答・計算）"
        ]
    )

    st.divider()
    st.markdown("**📊 現在の成績サマリー**")
    st.write(f"・算数：{st.session_state.math_score} / {st.session_state.math_total} 問")
    st.write(f"・国語語彙：{st.session_state.jp_score} / {st.session_state.jp_total} 問")
    st.write(f"・理科：{st.session_state.sci_score} / {st.session_state.sci_total} 問")
    st.write(f"・社会：{st.session_state.soc_score} / {st.session_state.soc_total} 問")

    st.divider()
    st.markdown("**🧐 ご意見番のひと言**")
    st.info(get_advisor_summary())

# ==========================================
# 0. トップ・学習の記録ページ
# ==========================================
if menu == "🏠 0. トップ・学習の記録":
    st.title("🌸 昭和女子大学附属昭和中学校 4教科対策サイト")
    st.write("左側の **「📚 学習目次」** から、勉強したい教科や「🎓 受験のプロ・ご意見番」「⏱️ 4科目総合テスト（10分）」を選んでスタートしよう！")
    st.divider()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("📐 算数", f"{st.session_state.math_score} 問正解", f"全 {st.session_state.math_total} 問")
    col2.metric("✍️ 国語（語彙）", f"{st.session_state.jp_score} 問正解", f"全 {st.session_state.jp_total} 問")
    col3.metric("🔬 理科", f"{st.session_state.sci_score} 問正解", f"全 {st.session_state.sci_total} 問")
    col4.metric("🌍 社会", f"{st.session_state.soc_score} 問正解", f"全 {st.session_state.soc_total} 問")

    st.subheader("📖 各教科の対策ガイド")
    st.markdown("""
    * **🎓 受験のプロ・ご意見番：** あなたの成績・解答スピードを自動分析し、合格に向けた学習戦略をアドバイスします。
    * **⏱️ 4科目総合テスト（10分）：** 算数3問・国語3問・理科3問・社会3問（計12問）を10分以内で解く実力診断テストです。
    * **1. 算数（50分・100点）：** 前半の計算・逆算をミスなく素早く解くことが最優先です。
    * **2. 国語（50分・100点）：** 読解と語彙（四字熟語・慣用句・ことわざ）に加え、自分の経験や考えを書く「100字作文」が重要です。
    * **3. 理科（2科目50分・50点）：** 実験の条件整理や基本用語を1問10秒以内で引き出せるようにします。
    * **4. 社会（2科目50分・50点）：** 地理・歴史・公民のつながりと、資料・計算問題をテンポよく解きます。
    """)

# ==========================================
# 6. 受験のプロ・ご意見番ページ
# ==========================================
elif menu == "🎓 6. 受験のプロ・ご意見番":
    st.title("🎓 受験のプロ・ご意見番（弱点分析 ＆ 作戦会議）")
    st.write("あなたの演習データと解答スピードをもとに、合格のために「今やるべきこと」をズバリ診断します。")
    st.divider()

    m_tot, m_ok = st.session_state.math_total, st.session_state.math_score
    j_tot, j_ok = st.session_state.jp_total, st.session_state.jp_score
    s_tot, s_ok = st.session_state.sci_total, st.session_state.sci_score
    c_tot, c_ok = st.session_state.soc_total, st.session_state.soc_score
    all_tot = m_tot + j_tot + s_tot + c_tot
    all_ok = m_ok + j_ok + s_ok + c_ok

    # 1. 総合診断レポート
    st.subheader("📋 1. 現在の仕上がり診断レポート")
    if all_tot == 0:
        st.warning("まだ問題を解いた記録がありません。まずは「⏱️ 4科目総合テスト（10分）」を1回受けてみると、正確な診断が出せます！")
    else:
        overall_rate = int((all_ok / all_tot) * 100)
        sci_avg = round(sum(st.session_state.sci_times) / len(st.session_state.sci_times), 1) if st.session_state.sci_times else None
        soc_avg = round(sum(st.session_state.soc_times) / len(st.session_state.soc_times), 1) if st.session_state.soc_times else None

        c1, c2, c3 = st.columns(3)
        c1.metric("総合正答率", f"{overall_rate} %", f"{all_ok} / {all_tot} 問正解")
        c2.metric("理科の平均解答タイム", f"{sci_avg} 秒" if sci_avg else "計測なし", "目標：10.0秒以内" if sci_avg else "")
        c3.metric("社会の平均解答タイム", f"{soc_avg} 秒" if soc_avg else "計測なし", "目標：10.0秒以内" if soc_avg else "")

        st.markdown("### 🗣️ ご意見番からの具体的アドバイス")
        # 算数診断
        if m_tot == 0:
            st.write("・**📐 算数：** まだ演習記録がありません。まずは逆算と割合を5問解いて計算感覚を確かめましょう。")
        elif (m_ok / m_tot) < 0.7:
            st.error(f"・**📐 算数（正答率 {int(m_ok/m_tot*100)}%）：** 計算・逆算の取りこぼしが目立ちます。本番では前半の計算ミスが命取りになるため、途中式をメモに書いて確実に合わせる練習をしましょう。")
        else:
            st.success(f"・**📐 算数（正答率 {int(m_ok/m_tot*100)}%）：** 安定した計算力です！この調子でスピードを保ちつつ、総合テストでも満点を狙いましょう。")

        # 国語診断
        if j_tot == 0:
            st.write("・**✍️ 国語：** 語彙クイズが未挑戦です。四字熟語・慣用句は知っていれば数秒で得点できる「貯金箱」なので毎日5問進めましょう。")
        elif (j_ok / j_tot) < 0.7:
            st.warning(f"・**✍️ 国語（正答率 {int(j_ok/j_tot*100)}%）：** 語彙の知識に少し穴があります。間違えた四字熟語やことわざは、意味とセットで声に出して覚えましょう。")
        else:
            st.success(f"・**✍️ 国語（正答率 {int(j_ok/j_tot*100)}%）：** 語彙力がしっかり身についています。次は「100字作文」で90〜100字に収める練習を重ねましょう。")

        # 理科・社会診断（2科目50分＝1科目25分のスピード判定）
        for name, tot, ok, avg_t in [("🔬 理科", s_tot, s_ok, sci_avg), ("🌍 社会", c_tot, c_ok, soc_avg)]:
            if tot == 0:
                st.write(f"・**{name}：** まだ演習記録がありません。2科目50分のスピード勝負に慣れるため、まずは5問挑戦しましょう。")
            else:
                rate = int(ok / tot * 100)
                if rate >= 80 and (avg_t is not None and avg_t <= 10.0):
                    st.success(f"・**{name}（正答率 {rate}% ／ 平均 {avg_t}秒）：** 知識の正確さも反射スピードも本番合格レベルです！")
                elif rate >= 80:
                    st.info(f"・**{name}（正答率 {rate}% ／ 平均 {avg_t}秒）：** 正確さは十分ですが、本番は2科目50分の時間勝負です。問題文を見たら10秒以内に答えが出るまで反復しましょう。")
                else:
                    st.warning(f"・**{name}（正答率 {rate}%）：** 基本用語と計算の定着が最優先です。解説を読んで「なぜそうなるか」を整理してから次の問題へ進みましょう。")

    # 総合テスト履歴がある場合の表示
    if st.session_state.exam_history:
        st.divider()
        st.subheader("⏱️ 2. 4科目総合テスト（10分）の成長記録")
        for idx_h, rec in enumerate(reversed(st.session_state.exam_history), start=1):
            st.write(f"・直近 #{idx_h}：**{rec['score']} / {rec['total']} 問正解**（タイム：{rec['time_str']} ／ 判定：{rec['rank']}）")

    # 3. AIご意見番への直接相談コーナー
    st.divider()
    st.subheader("🤖 3. AIご意見番に勉強の悩みを直接相談する")
    st.caption("Gemini APIキー（無料）を入力すると、あなたの現在の成績データを踏まえたうえで、AIプロ講師が個別に作戦を立ててくれます。")
    coach_api_key = st.text_input("Gemini APIキー（AIza...）を入力：", type="password", key="coach_gemini_key")
    user_question = st.text_area(
        "ご意見番に聞きたいこと（例：算数の逆算でよく間違えます。どう練習すればいい？／残り期間の4科目の時間配分を教えて）：",
        height=100
    )

    if st.button("ご意見番に作戦を聞く", type="primary"):
        if not coach_api_key.strip():
            st.warning("AIご意見番に質問するには、上の枠に Gemini APIキーを入力してください（国語ページのAPIキーと同じものが使えます）。")
        elif not user_question.strip():
            st.warning("質問内容を入力してください。")
        else:
            with st.spinner("ご意見番があなたの成績データを見ながら作戦を考えています..."):
                try:
                    stats_context = f"""
【生徒の現在の演習データ】
・算数：{m_ok}/{m_tot}問正解
・国語語彙：{j_ok}/{j_tot}問正解
・理科：{s_ok}/{s_tot}問正解
・社会：{c_ok}/{c_tot}問正解
・目標校：昭和女子大学附属昭和中学校（算50分・国50分・理社合わせて50分、国語に100字作文あり）
"""
                    full_prompt = f"""
あなたは昭和女子大学附属昭和中学校の受験指導に精通した、頼れる「受験のプロ・ご意見番」です。
小学生の受験生に対して、少し熱血で頼もしく、具体的で実践しやすいアドバイスをしてください。

{stats_context}

【受験生からの質問】
{user_question.strip()}
"""
                    reply = ask_gemini_api(coach_api_key, full_prompt)
                    st.info("🎓 **ご意見番からの回答**")
                    st.markdown(reply)
                except Exception as e:
                    st.error(f"通信エラーが発生しました（APIキーを確認してください）：{e}")

# ==========================================
# 5. 4科目総合テスト（10分実力診断）
# ==========================================
elif menu == "⏱️ 5. 4科目総合テスト（10分）":
    st.title("⏱️ 4科目総合テスト（全12問・制限時間10分）")
    st.write("算数3問・国語3問・理科3問・社会3問の合計12問を、**目標10分（600秒）以内**で解き切る総合ミニ模試です。")

    def build_exam_questions():
        exam_list = []
        for _ in range(3):
            q_txt, a_txt, exp_txt = gen_math_item("全ジャンルミックス")
            exam_list.append({"subj": "📐 算数", "q": q_txt, "a": a_txt, "exp": exp_txt})
        jp_picks = random.sample(st.session_state.jp_pool, min(3, len(st.session_state.jp_pool)))
        for item in jp_picks:
            exam_list.append({"subj": "✍️ 国語", "q": item["q"], "a": item["a"], "exp": item["exp"]})
        sci_picks = random.sample(st.session_state.sci_pool, min(2, len(st.session_state.sci_pool)))
        for item in sci_picks:
            exam_list.append({"subj": "🔬 理科", "q": item["q"], "a": item["a"], "exp": item["exp"]})
        sci_c = gen_sci_calc()
        exam_list.append({"subj": "🔬 理科", "q": sci_c["q"], "a": sci_c["a"], "exp": sci_c["exp"]})
        soc_picks = random.sample(st.session_state.soc_pool, min(2, len(st.session_state.soc_pool)))
        for item in soc_picks:
            exam_list.append({"subj": "🌍 社会", "q": item["q"], "a": item["a"], "exp": item["exp"]})
        soc_c = gen_soc_calc()
        exam_list.append({"subj": "🌍 社会", "q": soc_c["q"], "a": soc_c["a"], "exp": soc_c["exp"]})
        return exam_list

    if "exam_active" not in st.session_state:
        st.session_state.exam_active = False
        st.session_state.exam_finished = False
        st.session_state.exam_questions = []
        st.session_state.exam_answers = []
        st.session_state.exam_idx = 0
        st.session_state.exam_start_time = 0.0
        st.session_state.exam_end_time = 0.0
        st.session_state.exam_run_id = 0
        st.session_state.exam_saved = False

    if not st.session_state.exam_active and not st.session_state.exam_finished:
        st.info("準備ができたら下のボタンを押してください。押した瞬間から10分間のタイマーがスタートします！")
        if st.button("🚀 4科目総合テストを開始する（10分タイマー開始）", type="primary", use_container_width=True):
            st.session_state.exam_questions = build_exam_questions()
            st.session_state.exam_answers = []
            st.session_state.exam_idx = 0
            st.session_state.exam_start_time = time.time()
            st.session_state.exam_active = True
            st.session_state.exam_finished = False
            st.session_state.exam_saved = False
            st.session_state.exam_run_id += 1
            st.rerun()

    elif st.session_state.exam_active:
        idx = st.session_state.exam_idx
        total_q = len(st.session_state.exam_questions)
        elapsed = int(time.time() - st.session_state.exam_start_time)
        rem = max(0, 600 - elapsed)
        rem_min, rem_sec = divmod(rem, 60)
        el_min, el_sec = divmod(elapsed, 60)

        col_t1, col_t2, col_t3 = st.columns(3)
        col_t1.metric("進行状況", f"第 {idx + 1} 問 ／ 全 {total_q} 問")
        col_t2.metric("経過時間", f"{el_min}分 {el_sec:02d}秒")
        if rem > 0:
            col_t3.metric("10分までの残り目安", f"あと {rem_min}分 {rem_sec:02d}秒")
        else:
            col_t3.metric("10分までの残り目安", "10分経過！（最後まで解き切ろう）", delta_color="inverse")

        st.progress((idx) / total_q)

        q_obj = st.session_state.exam_questions[idx]
        st.subheader(f"問題 {idx + 1} 【{q_obj['subj']}】")
        st.info(q_obj["q"])

        form_key = f"exam_form_{st.session_state.exam_run_id}_{idx}"
        input_key = f"exam_in_{st.session_state.exam_run_id}_{idx}"

        with st.form(form_key):
            user_ans = st.text_input("答えを入力して次へ進んでください：", value="", key=input_key)
            btn_label = "次の問題へ ➡" if idx < total_q - 1 else "🏁 回答を完了して採点する"
            next_q_btn = st.form_submit_button(btn_label, type="primary", use_container_width=True)

            if next_q_btn:
                st.session_state.exam_answers.append(user_ans.strip())
                if idx + 1 < total_q:
                    st.session_state.exam_idx += 1
                else:
                    st.session_state.exam_active = False
                    st.session_state.exam_finished = True
                    st.session_state.exam_end_time = time.time()
                st.rerun()

    elif st.session_state.exam_finished:
        total_sec = round(st.session_state.exam_end_time - st.session_state.exam_start_time, 1)
        f_min = int(total_sec // 60)
        f_sec = round(total_sec % 60, 1)
        time_str = f"{f_min}分 {f_sec}秒"

        questions = st.session_state.exam_questions
        answers = st.session_state.exam_answers

        subj_stats = {
            "📐 算数": {"ok": 0, "all": 0},
            "✍️ 国語": {"ok": 0, "all": 0},
            "🔬 理科": {"ok": 0, "all": 0},
            "🌍 社会": {"ok": 0, "all": 0}
        }
        total_ok = 0

        for q_obj, u_ans in zip(questions, answers):
            s = q_obj["subj"]
            subj_stats[s]["all"] += 1
            if u_ans == q_obj["a"]:
                subj_stats[s]["ok"] += 1
                total_ok += 1

        rank = "S（合格圏バッチリ！）" if total_ok >= 10 and total_sec <= 600 else ("A（あと少しで満点レベル！）" if total_ok >= 8 else "B（間違えた単元を復習しよう！）")

        if not st.session_state.exam_saved:
            st.session_state.exam_history.append({
                "score": total_ok,
                "total": len(questions),
                "time_str": time_str,
                "rank": rank
            })
            st.session_state.exam_saved = True

        st.subheader("🎉 4科目総合テスト 結果発表")
        c1, c2, c3 = st.columns(3)
        c1.metric("総合得点", f"{total_ok} ／ {len(questions)} 問正解", f"正答率 {int(total_ok / len(questions) * 100)}%")
        c2.metric("かかった時間", time_str, "10分以内クリア！" if total_sec <= 600 else "10分オーバー", delta_color="normal" if total_sec <= 600 else "inverse")
        c3.metric("総合判定", rank)

        st.divider()
        st.markdown("### 📊 教科別の成績")
        sc1, sc2, sc3, sc4 = st.columns(4)
        sc1.metric("📐 算数", f"{subj_stats['📐 算数']['ok']} / 3 問")
        sc2.metric("✍️ 国語", f"{subj_stats['✍️ 国語']['ok']} / 3 問")
        sc3.metric("🔬 理科", f"{subj_stats['🔬 理科']['ok']} / 3 問")
        sc4.metric("🌍 社会", f"{subj_stats['🌍 社会']['ok']} / 3 問")

        st.divider()
        st.markdown("### 📝 全12問のふりかえり・解説")
        for i, (q_obj, u_ans) in enumerate(zip(questions, answers), start=1):
            is_correct = (u_ans == q_obj["a"])
            mark = "⭕" if is_correct else "❌"
            with st.expander(f"{mark} 第{i}問 【{q_obj['subj']}】 あなたの答え：{u_ans or '（未回答）'} ／ 正解：{q_obj['a']}", expanded=not is_correct):
                st.write(f"**問題：** {q_obj['q']}")
                st.write(f"**解説：** {q_obj['exp']}")

        if st.button("🔄 新しい問題でもう一度挑戦する", type="primary", use_container_width=True):
            st.session_state.exam_questions = build_exam_questions()
            st.session_state.exam_answers = []
            st.session_state.exam_idx = 0
            st.session_state.exam_start_time = time.time()
            st.session_state.exam_active = True
            st.session_state.exam_finished = False
            st.session_state.exam_saved = False
            st.session_state.exam_run_id += 1
            st.rerun()

# ==========================================
# 1. 算数ページ
# ==========================================
elif menu == "📐 1. 算数（計算・文章題）":
    st.title("📐 1. 算数（無限自動生成トレーニング）")

    sub_math = st.selectbox("◆ 練習する単元（小目次）を選択：", ["全ジャンルミックス", "逆算（基本・カッコ付き）", "速さ・割合の文章題"])

    if "math_q" not in st.session_state:
        q_t, a_t, e_t = gen_math_item(sub_math)
        st.session_state.math_q, st.session_state.math_ans, st.session_state.math_exp = q_t, int(a_t), e_t

    st.info(st.session_state.math_q)

    with st.form(f"math_form_{st.session_state.math_q_id}"):
        user_math = st.number_input("答え（半角整数）を入力：", step=1, value=None, placeholder="ここに数字を入力", key=f"math_input_{st.session_state.math_q_id}")
        c1, c2 = st.columns(2)
        submitted = c1.form_submit_button("答え合わせ", use_container_width=True, type="primary")
        next_btn = c2.form_submit_button("次の問題へ ➡", use_container_width=True)

        if submitted:
            if user_math is None:
                st.warning("答えの数字を入力してから「答え合わせ」を押してください。")
            else:
                st.session_state.math_total += 1
                if int(user_math) == st.session_state.math_ans:
                    st.session_state.math_score += 1
                    st.success(f"⭕ 大正解！（答え：{st.session_state.math_ans}）\n\n解説：{st.session_state.math_exp}")
                else:
                    st.error(f"❌ おしい！ 正解は「{st.session_state.math_ans}」です。\n\n解説：{st.session_state.math_exp}")

        if next_btn:
            st.session_state.math_q_id += 1
            q_t, a_t, e_t = gen_math_item(sub_math)
            st.session_state.math_q, st.session_state.math_ans, st.session_state.math_exp = q_t, int(a_t), e_t
            st.rerun()

# ==========================================
# 2. 国語ページ（100字作文AI添削 ＋ 四字熟語・慣用句・ことわざ）
# ==========================================
elif menu == "✍️ 2. 国語（100字作文・語彙）":
    st.title("✍️ 2. 国語（100字作文AI添削 ＆ 語彙クイズ）")

    jp_mode = st.radio(
        "◆ 学習メニューを選んでください：",
        ["📝 100字作文（リアルタイム文字数 ＆ AI添削）", "📖 四字熟語・慣用句・ことわざ クイズ"],
        horizontal=True
    )
    st.divider()

    if jp_mode == "📝 100字作文（リアルタイム文字数 ＆ AI添削）":
        themes = [
            "最近「努力してよかった」と感じた出来事を、理由も含めて100字以内で書きなさい。",
            "「約束を守ること」がなぜ大切なのか、あなたの考えを100字以内で書きなさい。",
            "周りの人と協力して何かを成し遂げた経験を、学んだことと共に100字以内で書きなさい。",
            "あなたが大切にしている言葉やモットーについて、理由も含めて100字以内で書きなさい。",
            "【自由題】過去問のお題に合わせて自分でテーマを決めて書く"
        ]
        selected_theme = st.selectbox("◆ 練習するお題を選んでください：", themes)
        if selected_theme.startswith("【自由題】"):
            selected_theme = st.text_input("過去問のお題を入力してください：", placeholder="例：あなたが学校生活で一番大切にしていることを100字以内で書きなさい。")

        essay = st.text_area(
            "ここに作文を入力してください（入力後、枠の外をクリックまたはCtrl+Enterで文字数が即時更新されます）：",
            height=130,
            key="realtime_essay"
        )

        clean_text = essay.replace("\n", "")
        length = len(clean_text)

        col_cnt1, col_cnt2 = st.columns([1, 2])
        with col_cnt1:
            if 90 <= length <= 100:
                st.metric("現在の文字数", f"{length} / 100 文字", "ぴったり合格圏内！")
            elif length > 100:
                st.metric("現在の文字数", f"{length} / 100 文字", f"{length - 100} 文字オーバー", delta_color="inverse")
            else:
                st.metric("現在の文字数", f"{length} / 100 文字", f"目標90字まであと {90 - length} 字", delta_color="off")

        with col_cnt2:
            progress_val = min(length / 100.0, 1.0)
            st.write("文字数ゲージ（緑色の満タン近くがベスト！）")
            st.progress(progress_val)

        with st.expander("🤖 AIの先生による本格添削を使う（Gemini APIキー設定）"):
            st.caption("Google AI Studio で取得した無料APIキーを入れると、AIが内容や表現まで詳しく添削してくれます。未入力でも基本ルール添削が使えます。")
            api_key = st.text_input("Gemini APIキー（AIza...）を入力：", type="password", key="gemini_api_key")

        if st.button("先生に添削してもらう", type="primary", use_container_width=True):
            trimmed = clean_text.strip()
            n = len(trimmed)
            if n == 0:
                st.warning("作文を入力してからボタンを押してください。")
            else:
                st.subheader("📋 添削結果")
                if 90 <= n <= 100:
                    st.success(f"⭕ 【文字数：{n}字】 9割以上しっかり書けています！")
                elif n < 90:
                    st.warning(f"△ 【文字数：{n}字】 少し短いです。あと {90 - n} 字ほど理由や気持ちをくわしく書きましょう。")
                else:
                    st.error(f"❌ 【文字数：{n}字】 {n - 100} 字オーバーしています。削りましょう。")

                if trimmed.endswith("。"):
                    st.success("⭕ 【文末の記号】 句点「。」で正しく終わっています。")
                else:
                    st.warning("△ 【文末の記号】 最後は句点「。」で終わるようにしましょう。")

                has_desu = ("です。" in trimmed) or ("ます。" in trimmed)
                has_da = ("だ。" in trimmed) or ("である。" in trimmed)
                if has_desu and has_da:
                    st.error("❌ 【文体の統一】 「です・ます」と「だ・である」が混ざっています。")
                else:
                    st.success("⭕ 【文体の統一】 文末の表現がきれいに統一されています。")

                if api_key.strip():
                    with st.spinner("AIの先生が作文を読んで添削しています..."):
                        try:
                            prompt_essay = f"""
あなたは中学受験の国語専門の優しい先生です。小学6年生の受験生が書いた「100字作文」を添削してください。

【お題】
{selected_theme}

【生徒の作文（{len(trimmed)}文字）】
{trimmed}

以下の4つの項目で、小学生にもわかりやすく丁寧にアドバイスをしてください。
1. **総合評価（100点満点中 何点か）**：一言でほめるポイントも添えてください。
2. **良かった点**：お題への答え方や表現で良いところを1〜2つ。
3. **改善アドバイス**：文字数（90〜100字が理想）や、理由・具体例の書き方で直すとさらに良くなる点。
4. **お手本（リライト例）**：生徒の元の文章の良さを活かしつつ、90〜100字に整えた模範解答例を1つ（文字数も明記）。
"""
                            ai_feedback = ask_gemini_api(api_key, prompt_essay)
                            st.info("🤖 **AIの先生からのくわしい添削アドバイス**")
                            st.markdown(ai_feedback)
                        except Exception as e:
                            st.error(f"AI添削の通信でエラーが出ました（APIキーを確認してください）：{e}")

    else:
        jp_filter = st.selectbox("◆ ジャンルを選択：", ["すべてミックス", "【四字熟語】", "【慣用句】", "【ことわざ】"])

        def pick_jp_q():
            if jp_filter == "すべてミックス":
                return random.choice(st.session_state.jp_pool)
            filtered = [item for item in st.session_state.jp_pool if item["q"].startswith(jp_filter)]
            return random.choice(filtered) if filtered else random.choice(st.session_state.jp_pool)

        if "jp_current" not in st.session_state:
            st.session_state.jp_current = pick_jp_q()

        curr_jp = st.session_state.jp_current
        st.info(curr_jp["q"])

        with st.form(f"jp_quiz_form_{st.session_state.jp_q_id}"):
            jp_ans = st.text_input("答えを入力してください：", value="", key=f"jp_input_{st.session_state.jp_q_id}")
            c1, c2 = st.columns(2)
            sub_jp = c1.form_submit_button("答え合わせ", use_container_width=True, type="primary")
            nxt_jp = c2.form_submit_button("次の問題へ ➡", use_container_width=True)

            if sub_jp:
                st.session_state.jp_total += 1
                if jp_ans.strip() == curr_jp["a"]:
                    st.session_state.jp_score += 1
                    st.success(f"⭕ 大正解！（答え：{curr_jp['a']}）\n\n【解説】{curr_jp['exp']}")
                else:
                    st.error(f"❌ おしい！ 正解は「{curr_jp['a']}」です。\n\n【解説】{curr_jp['exp']}")

            if nxt_jp:
                st.session_state.jp_q_id += 1
                st.session_state.jp_current = pick_jp_q()
                st.rerun()

        with st.expander("＋ 四字熟語・慣用句・ことわざの問題を追加する"):
            cat_tag = st.selectbox("種類", ["【四字熟語】", "【慣用句】", "【ことわざ】"])
            nq = st.text_input("問題文（意味や穴埋め）", key="jp_nq")
            na = st.text_input("正解", key="jp_na")
            nexp = st.text_input("解説メモ（任意）", key="jp_nexp")
            if st.button("語彙リストに追加", key="jp_addbtn"):
                if nq.strip() and na.strip():
                    st.session_state.jp_pool.append({
                        "q": f"{cat_tag}{nq.strip()}",
                        "a": na.strip(),
                        "exp": nexp.strip() or "自分で追加した語彙問題です。"
                    })
                    st.success("追加しました！次の問題から出題されます。")

# ==========================================
# 理科・社会 共通のクイズ表示関数
# ==========================================
def render_quiz_page(key_prefix, title_str, pool_key, score_key, total_key, times_key, calc_func):
    st.title(title_str)
    sub_mode = st.selectbox("◆ 出題パターン（小目次）を選択：", ["用語＋計算ミックス", "用語一問一答のみ", "計算問題のみ（無限生成）"], key=f"{key_prefix}_sub")

    q_state_key = f"{key_prefix}_current"
    time_state_key = f"{key_prefix}_start"
    id_state_key = f"{key_prefix}_q_id"

    if id_state_key not in st.session_state:
        st.session_state[id_state_key] = 0

    def pick_new_q():
        if sub_mode == "計算問題のみ（無限生成）":
            return calc_func()
        elif sub_mode == "用語一問一答のみ":
            return random.choice(st.session_state[pool_key])
        else:
            return calc_func() if random.random() < 0.35 else random.choice(st.session_state[pool_key])

    if q_state_key not in st.session_state:
        st.session_state[q_state_key] = pick_new_q()
        st.session_state[time_state_key] = time.time()

    current_item = st.session_state[q_state_key]
    st.info(current_item["q"])

    q_id = st.session_state[id_state_key]
    with st.form(f"{key_prefix}_form_{q_id}"):
        ans_input = st.text_input("あなたの答えを入力：", value="", key=f"{key_prefix}_input_{q_id}")
        c1, c2 = st.columns(2)
        sub = c1.form_submit_button("答え合わせ", use_container_width=True, type="primary")
        nxt = c2.form_submit_button("次の問題へ ➡", use_container_width=True)

        if sub:
            sec = round(time.time() - st.session_state[time_state_key], 1)
            st.session_state[total_key] += 1
            st.session_state[times_key].append(sec)
            if ans_input.strip() == current_item["a"]:
                st.session_state[score_key] += 1
                spd = "10秒以内クリア！" if sec <= 10.0 else "次は10秒以内を目指そう！"
                st.success(f"⭕ 大正解！（{sec}秒 ／ {spd}）\n\n【解説】{current_item['exp']}")
            else:
                st.error(f"❌ おしい！ 正解は「{current_item['a']}」です。（{sec}秒）\n\n【解説】{current_item['exp']}")

        if nxt:
            st.session_state[id_state_key] += 1
            st.session_state[q_state_key] = pick_new_q()
            st.session_state[time_state_key] = time.time()
            st.rerun()

    with st.expander("＋ 過去問から新しい問題を追加する"):
        new_q = st.text_input("問題文", key=f"{key_prefix}_nq")
        new_a = st.text_input("正解（完全一致）", key=f"{key_prefix}_na")
        new_exp = st.text_input("解説メモ（任意）", key=f"{key_prefix}_nexp")
        if st.button("リストに追加", key=f"{key_prefix}_addbtn"):
            if new_q.strip() and new_a.strip():
                st.session_state[pool_key].append({
                    "q": new_q.strip(),
                    "a": new_a.strip(),
                    "exp": new_exp.strip() or "自分で追加した過去問です。"
                })
                st.success("追加しました！次の問題から出題されます。")

# ==========================================
# 3. 理科ページ
# ==========================================
if menu == "🔬 3. 理科（一問一答・計算）":
    render_quiz_page("sci", "🔬 3. 理科（一問一答・計算）", "sci_pool", "sci_score", "sci_total", "sci_times", gen_sci_calc)

# ==========================================
# 4. 社会ページ
# ==========================================
elif menu == "🌍 4. 社会（一問一答・計算）":
    render_quiz_page("soc", "🌍 4. 社会（一問一答・計算）", "soc_pool", "soc_score", "soc_total", "soc_times", gen_soc_calc)
