"""淹れ方ガイドページ（Shopify固定ページ handle: brewing-guide）の本文HTMLを5言語で作る。

使い方：python3 build.py
出力：body.ja.html / body.en.html / body.fr.html / body.de.html / body.zh-TW.html（Shopifyに登録する本文）
      preview.html（全言語をタブで見比べる確認用）
数字（g・ml・℃・時間）は TEAS に1回だけ書き、°F・oz は自動計算する。文言は TEXT を直す。
"""
from pathlib import Path
import html

HERE = Path(__file__).parent

# ---- 数字（全言語共通） -------------------------------------------------
# 代表の淹れ方（2026-12）。key, 100 mlあたりの茶葉g, [(温度℃, 秒), ...] 煎ごと
TEAS = [
    ("sencha",      5, [(60, 50), (60, 20), (70, 45)]),
    ("kamairi",     4, [(70, 75), (70, 25), (80, 45)]),
    ("oolong",      4, [(80, 45), (90, 15), (90, 30)]),
    ("wakocha",     3, [(85, 180), (90, 240)]),
    ("genmai",      4, [(70, 120), (80, 30)]),
    ("hojigenmai",  4, [(80, 120), (85, 45)]),
    ("hojicha",     3, [(80, 120), (90, 45)]),
    ("sannen",      4, [(90, 120), (90, 30), (100, 60)]),
    ("tencha",      3, [(60, 60), (70, 20)]),
    ("hanabancha",  4, [(90, 120), (90, 45), (100, 120)]),
    ("kurobancha",  4, [(90, 60), (90, 120), (100, 180)]),
    ("akabancha",   3, [(85, 90), (90, 120)]),
]

def f(c):
    return round(c * 9 / 5 + 32)

def oz(ml):
    return f"{ml / 29.57:.1f}"

# ---- 文言 ---------------------------------------------------------------
TEXT = {
"ja": dict(
    font="Shippori+Mincho:wght@500;700", family="'Shippori Mincho',serif",
    kicker="BREWING GUIDE", h1="お茶の淹れ方", lead="茶葉の量、お湯の量、温度、時間。四つの数字を合わせるだけで、いつものお茶がぐっとおいしくなります。",
    chart_h="早見表", chart_note="お湯 100 ml あたりの茶葉の量です。急須の大きさに合わせて増やしてください（200 ml なら2倍）。2煎目以降は、同じ茶葉に表の温度と時間で淹れます。",
    cols=["お茶", "茶葉（100 mlあたり）", "1煎目", "2煎目", "3煎目"],
    sec="秒", minu="分",
    names=dict(sencha="煎茶", kamairi="釜炒り茶", oolong="烏龍茶", wakocha="和紅茶", genmai="玄米茶", hojigenmai="ほうじ玄米茶", hojicha="ほうじ茶", sannen="三年番茶", tencha="碾茶", hanabancha="はなばんちゃ", kurobancha="黒番茶", akabancha="赤番茶"),
    steps_h="急須で淹れる（煎茶）",
    steps=[("お湯を冷ます", "沸かしたお湯を湯冷ましや湯のみに移します。器を一度移すごとに、温度はおよそ10℃下がります。煎茶は約60℃まで冷まします。湯のみも温まります。"),
           ("茶葉を入れる", "急須に茶葉を入れます。お湯 100 ml に 5 g（2杯分 200 ml なら 10 g）。"),
           ("お湯を注ぐ", "冷ましたお湯を急須に注ぎ、ふたをして50秒待ちます。ゆすらず、静かに。"),
           ("注ぎ分ける", "2つの湯のみに少しずつ交互に注ぎ、濃さをそろえます。"),
           ("最後の一滴まで", "最後の一滴に旨味が詰まっています。注ぎきると、2煎目もおいしく淹れられます。")],
    second="2煎目は同じ60℃で20秒、3煎目は70℃に上げて45秒。茶葉がすでに開いているので、2煎目は短い時間で出ます。",
    nokyusu_h="急須がなくても", nokyusu=[("マグカップと茶こし", "マグに茶葉を入れ、時間が来たら茶こしでこして別の器へ。"), ("フレンチプレス", "コーヒー用のプレスでも同じ数字で淹れられます。時間が来たらすぐに押し下げて注ぎきります。"), ("ティーバッグ用の袋", "紙のフィルター袋に茶葉を入れれば、職場や旅先でも。")],
    matcha_h="抹茶を点てる（薄茶）",
    matcha=[("ふるう", "抹茶 2 g（茶杓2杯）を茶こしでふるって茶碗に入れます。ダマが残らず、なめらかに仕上がります。"), ("お湯を注ぐ", "75〜80 ℃のお湯 70 ml を注ぎます。"), ("点てる", "茶筅を底から少し浮かせ、手首で「M」の字を描くように 15 秒ほど素早く振ります。細かい泡が立てば完成です。")],
    matcha_note="ラテには抹茶 2 g を少量のお湯で溶いてから、温めた牛乳や植物性ミルク 150 ml を加えます。",
    cold_h="水出し", cold=[("ボトルに入れる", "茶葉 10 g と水 500 ml を入れます。"), ("冷蔵庫で待つ", "煎茶は約3時間、ほうじ茶・番茶は約6時間。"), ("茶葉を出す", "茶葉を取り出し、その日のうちに飲みきります。")],
    cold_note="水出しは苦みが出にくく、まろやかな甘みが楽しめます。お湯で淹れるよりカフェインも出にくくなります。",
    water_h="水のこと", water="日本茶には軟水が合います。硬水の地域では、浄水器を通した水か、硬度の低いミネラルウォーターを使うと、色と香りがきれいに出ます。お湯は一度しっかり沸かしてから冷まします。",
    store_h="保存のこと", store="茶葉は光・湿気・においが苦手です。封をしっかり閉じて冷暗所へ。開けたら1か月ほどで飲みきるのがおすすめです。冷蔵庫に入れた場合は、常温に戻してから開けてください。",
    cta_h="お茶を選ぶ", cta="煎茶、ほうじ茶、抹茶、紅茶。都祁の畑で育ったお茶から、お好みの一杯を見つけてください。", cta_btn="お茶の一覧を見る",
    close1="自然と人間に、やさしいお茶を。", close2="2015年から、農薬も肥料も使わずに育てています。", sign="奈良・都祁 ｜ 悠三堂"),
"en": dict(
    font="Shippori+Mincho:wght@500;700", family="'Shippori Mincho',Georgia,serif",
    kicker="BREWING GUIDE", h1="How to Brew Japanese Tea", lead="Leaf, water, temperature and time. Get these four numbers right and an everyday cup becomes a remarkable one.",
    chart_h="Quick Reference", chart_note="Leaf amounts are per 100 ml (3.4 fl oz) of water — scale up to fit your teapot (double it for 200 ml). For later infusions, reuse the same leaves at the temperature and time shown.",
    cols=["Tea", "Leaf (per 100 ml)", "1st infusion", "2nd infusion", "3rd infusion"],
    sec="s", minu="min",
    names=dict(sencha="Sencha", kamairi="Kamairicha (pan-fired)", oolong="Oolong", wakocha="Wakocha (Japanese black tea)", genmai="Genmaicha (with roasted rice)", hojigenmai="Houji-genmaicha", hojicha="Houjicha (roasted)", sannen="Sannenbancha (3-year bancha)", tencha="Tencha (unground matcha leaf)", hanabancha="Hana Bancha (with tea flowers)", kurobancha="Kuro Bancha", akabancha="Aka Bancha"),
    steps_h="With a Kyusu Teapot (Sencha)",
    steps=[("Cool the water", "Pour freshly boiled water into a cooling bowl or your cups. Each transfer cools it by about 10 °C (18 °F). For sencha, cool it to about 60 °C (140 °F) — your cups get warmed too."),
           ("Add the leaves", "Put the leaves into the teapot: 5 g per 100 ml of water (10 g for two cups, 200 ml)."),
           ("Pour and wait", "Pour the cooled water into the teapot, close the lid and wait 50 seconds. Don't shake it."),
           ("Share it evenly", "Pour a little into each cup in turn, so every cup has the same strength."),
           ("Every last drop", "The last drops hold the most umami. Pour the pot completely dry and the second infusion will be just as good.")],
    second="2nd infusion: same 60 °C (140 °F), 20 seconds. 3rd infusion: 70 °C (158 °F), 45 seconds. The leaves are already open, so the second cup comes quickly.",
    nokyusu_h="No Teapot? No Problem", nokyusu=[("Mug and strainer", "Steep the leaves in a mug, then strain into another cup when the time is up."), ("French press", "Use the same numbers. Press and pour out all the tea as soon as the time is up."), ("Paper tea filters", "Fill a paper filter bag with leaves — perfect for the office or travelling.")],
    matcha_h="Whisking Matcha (Usucha)",
    matcha=[("Sift", "Sift 2 g of matcha (2 bamboo scoops, about 1 tsp) into a bowl so it whisks up smooth, without lumps."), ("Add water", "Pour in 70 ml (2.4 fl oz) of water at 75–80 °C (167–176 °F)."), ("Whisk", "Hold the whisk just off the bottom and whisk briskly in an \"M\" shape from the wrist for about 15 seconds, until a fine foam forms.")],
    matcha_note="For a latte, dissolve 2 g of matcha in a little hot water, then add 150 ml (5 fl oz) of warm dairy or plant milk.",
    cold_h="Cold Brew", cold=[("Fill a bottle", "Add 10 g of leaves and 500 ml (17 fl oz) of cold water."), ("Chill", "About 3 hours for sencha, about 6 hours for hojicha or bancha, in the fridge."), ("Remove the leaves", "Take out the leaves and enjoy the same day.")],
    cold_note="Cold brewing brings out a mellow sweetness with very little bitterness, and extracts less caffeine than hot water.",
    water_h="About Water", water="Japanese tea loves soft water. If your tap water is hard (common in much of Europe and parts of the US), use filtered water or a low-mineral bottled water for a brighter color and aroma. Always bring water to a full boil, then let it cool.",
    store_h="Storing Your Tea", store="Tea leaves dislike light, moisture and strong smells. Keep the bag tightly sealed in a cool, dark place and enjoy within about a month of opening. If you keep it in the fridge, let it come to room temperature before opening.",
    cta_h="Find Your Tea", cta="Sencha, hojicha, matcha, black tea — find your cup among the teas grown on our fields in Tsuge.", cta_btn="Browse our teas",
    close1="Tea that is kind to nature and to people.", close2="Grown without pesticides or fertilizers since 2015.", sign="Tsuge, Nara ｜ Yusando"),
"fr": dict(
    font="Shippori+Mincho:wght@500;700", family="'Shippori Mincho',Georgia,serif",
    kicker="GUIDE DE PRÉPARATION", h1="Préparer le thé japonais", lead="Feuilles, eau, température, temps. Quatre chiffres justes suffisent à transformer une tasse ordinaire.",
    chart_h="Aide-mémoire", chart_note="Quantités de feuilles pour 100 ml d'eau : adaptez à votre théière (le double pour 200 ml). Pour les infusions suivantes, réutilisez les mêmes feuilles à la température et au temps indiqués.",
    cols=["Thé", "Feuilles (pour 100 ml)", "1re infusion", "2e infusion", "3e infusion"],
    sec="s", minu="min",
    names=dict(sencha="Sencha", kamairi="Kamairicha (torréfié à la poêle)", oolong="Oolong", wakocha="Wakocha (thé noir japonais)", genmai="Genmaicha (au riz grillé)", hojigenmai="Houji-genmaicha", hojicha="Houjicha (torréfié)", sannen="Sannenbancha (bancha de 3 ans)", tencha="Tencha (feuille de matcha non moulue)", hanabancha="Hana Bancha (aux fleurs de thé)", kurobancha="Kuro Bancha", akabancha="Aka Bancha"),
    steps_h="Avec une théière kyusu (Sencha)",
    steps=[("Refroidir l'eau", "Versez l'eau tout juste bouillie dans un bol ou dans les tasses. Chaque transvasement la refroidit d'environ 10 °C. Pour le sencha, descendez à environ 60 °C — les tasses se réchauffent au passage."),
           ("Ajouter les feuilles", "Mettez les feuilles dans la théière : 5 g pour 100 ml d'eau (10 g pour deux tasses, 200 ml)."),
           ("Verser et attendre", "Versez l'eau refroidie dans la théière, fermez et attendez 50 secondes, sans remuer."),
           ("Servir en alternance", "Versez un peu dans chaque tasse à tour de rôle pour une force égale."),
           ("Jusqu'à la dernière goutte", "Les dernières gouttes sont les plus riches en umami. Videz bien la théière : la deuxième infusion n'en sera que meilleure.")],
    second="2e infusion : 60 °C, 20 secondes. 3e infusion : 70 °C, 45 secondes. Les feuilles sont déjà ouvertes, la deuxième tasse vient vite.",
    nokyusu_h="Sans théière", nokyusu=[("Mug et passoire", "Infusez dans un mug, puis filtrez dans une autre tasse."), ("Cafetière à piston", "Mêmes chiffres. Pressez et versez tout dès que le temps est écoulé."), ("Filtres en papier", "Un sachet filtre rempli de feuilles, idéal au bureau ou en voyage.")],
    matcha_h="Fouetter le matcha (usucha)",
    matcha=[("Tamiser", "Tamisez 2 g de matcha (2 cuillères en bambou) dans un bol pour éviter les grumeaux."), ("Verser l'eau", "Ajoutez 70 ml d'eau à 75–80 °C."), ("Fouetter", "Fouettez vivement en « M » avec le poignet pendant environ 15 secondes, jusqu'à obtenir une mousse fine.")],
    matcha_note="Pour un latte, délayez 2 g de matcha dans un peu d'eau chaude, puis ajoutez 150 ml de lait ou de boisson végétale chaude.",
    cold_h="Infusion à froid", cold=[("Remplir une bouteille", "10 g de feuilles et 500 ml d'eau froide."), ("Au réfrigérateur", "Environ 3 h pour le sencha, environ 6 h pour le hojicha ou le bancha."), ("Retirer les feuilles", "Retirez les feuilles et buvez dans la journée.")],
    cold_note="L'infusion à froid révèle une douceur ronde, presque sans amertume, et extrait moins de caféine.",
    water_h="L'eau", water="Le thé japonais aime l'eau douce. Si votre eau est calcaire, utilisez une eau filtrée ou une eau minérale peu minéralisée : la couleur et l'arôme seront plus nets. Portez toujours l'eau à ébullition, puis laissez-la refroidir.",
    store_h="Conservation", store="Les feuilles craignent la lumière, l'humidité et les odeurs. Gardez le sachet bien fermé dans un endroit frais et sombre, et consommez dans le mois qui suit l'ouverture. Au réfrigérateur, laissez revenir à température ambiante avant d'ouvrir.",
    cta_h="Choisir son thé", cta="Sencha, hojicha, matcha, thé noir : trouvez votre tasse parmi les thés de nos champs de Tsuge.", cta_btn="Voir nos thés",
    close1="Un thé doux pour la nature et pour les hommes.", close2="Cultivé sans pesticides ni engrais depuis 2015.", sign="Tsuge, Nara ｜ Yusando"),
"de": dict(
    font="Shippori+Mincho:wght@500;700", family="'Shippori Mincho',Georgia,serif",
    kicker="ZUBEREITUNG", h1="Japanischen Tee zubereiten", lead="Blätter, Wasser, Temperatur, Zeit. Mit den richtigen vier Zahlen wird aus einer gewöhnlichen Tasse eine besondere.",
    chart_h="Auf einen Blick", chart_note="Blattmenge pro 100 ml Wasser – je nach Kanne anpassen (für 200 ml verdoppeln). Für weitere Aufgüsse dieselben Blätter mit der angegebenen Temperatur und Zeit verwenden.",
    cols=["Tee", "Blätter (pro 100 ml)", "1. Aufguss", "2. Aufguss", "3. Aufguss"],
    sec="s", minu="Min.",
    names=dict(sencha="Sencha", kamairi="Kamairicha (pfannengeröstet)", oolong="Oolong", wakocha="Wakocha (japanischer Schwarztee)", genmai="Genmaicha (mit geröstetem Reis)", hojigenmai="Houji-genmaicha", hojicha="Houjicha (geröstet)", sannen="Sannenbancha (3-jähriger Bancha)", tencha="Tencha (ungemahlenes Matcha-Blatt)", hanabancha="Hana Bancha (mit Teeblüten)", kurobancha="Kuro Bancha", akabancha="Aka Bancha"),
    steps_h="Mit der Kyusu-Kanne (Sencha)",
    steps=[("Wasser abkühlen", "Frisch gekochtes Wasser in eine Schale oder in die Tassen gießen. Jedes Umgießen kühlt es um etwa 10 °C ab. Für Sencha auf etwa 60 °C abkühlen – die Tassen werden dabei vorgewärmt."),
           ("Blätter hinein", "Die Blätter in die Kanne geben: 5 g pro 100 ml Wasser (10 g für zwei Tassen, 200 ml)."),
           ("Aufgießen und warten", "Das abgekühlte Wasser in die Kanne gießen, Deckel schließen, 50 Sekunden warten. Nicht schwenken."),
           ("Abwechselnd einschenken", "Abwechselnd in jede Tasse ein wenig gießen, damit alle gleich stark werden."),
           ("Bis zum letzten Tropfen", "In den letzten Tropfen steckt das meiste Umami. Die Kanne ganz leeren – dann gelingt auch der zweite Aufguss.")],
    second="2. Aufguss: ebenfalls 60 °C, 20 Sekunden. 3. Aufguss: 70 °C, 45 Sekunden. Die Blätter sind schon geöffnet, daher geht der zweite Aufguss schnell.",
    nokyusu_h="Ohne Teekanne", nokyusu=[("Becher und Sieb", "Im Becher ziehen lassen, dann durch ein Sieb in eine andere Tasse gießen."), ("French Press", "Gleiche Zahlen. Nach Ablauf der Zeit sofort herunterdrücken und vollständig ausgießen."), ("Papierfilter", "Blätter in einen Papierfilterbeutel – ideal fürs Büro oder unterwegs.")],
    matcha_h="Matcha aufschlagen (Usucha)",
    matcha=[("Sieben", "2 g Matcha (2 Bambuslöffel) in eine Schale sieben, damit keine Klümpchen bleiben."), ("Wasser zugeben", "70 ml Wasser mit 75–80 °C aufgießen."), ("Aufschlagen", "Den Besen knapp über dem Boden halten und aus dem Handgelenk etwa 15 Sekunden in „M“-Form zügig schlagen, bis feiner Schaum entsteht.")],
    matcha_note="Für einen Latte 2 g Matcha in wenig heißem Wasser auflösen, dann 150 ml warme Milch oder Pflanzendrink zugeben.",
    cold_h="Kaltaufguss", cold=[("Flasche füllen", "10 g Blätter und 500 ml kaltes Wasser."), ("Kühlen", "Etwa 3 Stunden für Sencha, etwa 6 Stunden für Hojicha oder Bancha im Kühlschrank."), ("Blätter entfernen", "Blätter herausnehmen und am selben Tag trinken.")],
    cold_note="Kalt aufgegossen schmeckt der Tee mild und süßlich, kaum bitter, und es löst sich weniger Koffein.",
    water_h="Das Wasser", water="Japanischer Tee mag weiches Wasser. In Regionen mit hartem Leitungswasser gefiltertes Wasser oder ein mineralarmes Wasser verwenden – Farbe und Duft werden klarer. Das Wasser immer sprudelnd aufkochen und dann abkühlen lassen.",
    store_h="Aufbewahrung", store="Teeblätter mögen kein Licht, keine Feuchtigkeit und keine fremden Gerüche. Den Beutel gut verschlossen, kühl und dunkel lagern und nach dem Öffnen innerhalb etwa eines Monats aufbrauchen. Aus dem Kühlschrank erst auf Raumtemperatur kommen lassen, dann öffnen.",
    cta_h="Den passenden Tee finden", cta="Sencha, Hojicha, Matcha, Schwarztee – finden Sie Ihre Tasse unter den Tees von unseren Feldern in Tsuge.", cta_btn="Unsere Tees ansehen",
    close1="Tee, der gut zur Natur und zu den Menschen ist.", close2="Seit 2015 ohne Pestizide und ohne Dünger angebaut.", sign="Tsuge, Nara ｜ Yusando"),
"zh-TW": dict(
    font="Noto+Serif+TC:wght@500;700", family="'Noto Serif TC',serif",
    kicker="BREWING GUIDE", h1="日本茶的沖泡方式", lead="茶葉量、水量、水溫、時間。只要掌握這四個數字，日常的一杯茶就會大不相同。",
    chart_h="速查表", chart_note="茶葉量以每 100 ml 熱水計算，請依茶壺大小增加（200 ml 則加倍）。第二泡之後，用同一份茶葉，依表中的水溫與時間沖泡。",
    cols=["茶", "茶葉（每100 ml）", "第一泡", "第二泡", "第三泡"],
    sec="秒", minu="分",
    names=dict(sencha="煎茶", kamairi="釜炒茶", oolong="烏龍茶", wakocha="和紅茶（日本紅茶）", genmai="玄米茶", hojigenmai="焙玄米茶", hojicha="焙茶", sannen="三年番茶", tencha="碾茶", hanabancha="花番茶", kurobancha="黑番茶", akabancha="赤番茶"),
    steps_h="用急須沖泡（煎茶）",
    steps=[("讓熱水降溫", "將煮沸的水倒入湯冷或茶杯中。每換一次容器，水溫約下降10℃。煎茶請降到約60℃，同時也溫了杯。"),
           ("放入茶葉", "在急須中放入茶葉：每 100 ml 熱水 5 g（兩杯 200 ml 則 10 g）。"),
           ("注水等待", "將降溫後的熱水倒入急須，蓋上蓋子靜置50秒，不要搖晃。"),
           ("輪流分倒", "少量輪流倒入每個杯子，讓濃淡一致。"),
           ("倒盡最後一滴", "最後一滴最富鮮味。完全倒盡，第二泡也會很好喝。")],
    second="第二泡同樣60℃、20秒；第三泡提高到70℃、45秒。茶葉已經舒展開，第二泡很快就能出味。",
    nokyusu_h="沒有急須也可以", nokyusu=[("馬克杯加濾網", "在杯中浸泡，時間到後用濾網倒入另一個杯子。"), ("法式濾壓壺", "使用相同的數字，時間到立即壓下並全部倒出。"), ("紙製茶包袋", "把茶葉裝進濾紙袋，辦公室或旅途中都方便。")],
    matcha_h="刷抹茶（薄茶）",
    matcha=[("過篩", "將抹茶 2 g（茶杓2匙）過篩到茶碗中，口感更滑順、不結塊。"), ("注入熱水", "倒入 75〜80 ℃ 的熱水 70 ml。"), ("刷茶", "茶筅稍微離開碗底，以手腕畫「M」字快速刷約15秒，起細緻泡沫即完成。")],
    matcha_note="做拿鐵時，先用少量熱水化開 2 g 抹茶，再加入 150 ml 溫熱的牛奶或植物奶。",
    cold_h="冷泡", cold=[("裝瓶", "放入茶葉 10 g 與冷水 500 ml。"), ("冷藏", "煎茶約3小時，焙茶・番茶約6小時。"), ("取出茶葉", "取出茶葉，當天喝完。")],
    cold_note="冷泡不易出苦味，能品嚐到圓潤的甘甜，咖啡因也比熱泡少。",
    water_h="關於水", water="日本茶適合軟水。水質偏硬的地區，建議使用過濾水或礦物質含量低的瓶裝水，茶色與香氣會更清透。水請先完全煮沸，再放涼使用。",
    store_h="保存方式", store="茶葉怕光、怕潮濕、怕異味。請密封存放於陰涼處，開封後約一個月內喝完。若放冰箱保存，請回到室溫後再開封。",
    cta_h="挑選茶葉", cta="煎茶、焙茶、抹茶、紅茶。從都祁茶園培育的茶中，找到屬於你的一杯。", cta_btn="查看所有茶品",
    close1="對自然、對人都溫柔的茶。", close2="自2015年起，不使用農藥與肥料栽培。", sign="奈良・都祁 ｜ 悠三堂"),
}

CSS = """
.ysd-brew{margin:0 calc(50% - 50vw);width:100vw;background:#faf7f0;color:#2b2a26;font-family:var(--ysd-f);line-height:1.8;overflow-x:hidden}
.ysd-brew *{box-sizing:border-box}
.ysd-brew .in{max-width:880px;margin:0 auto;padding:0 20px}
.ysd-brew h1,.ysd-brew h2,.ysd-brew h3{font-family:var(--ysd-f);color:#2b2a26;letter-spacing:.04em;line-height:1.4}
.ysd-brew .hero{background:#2b2a26;padding:72px 0 56px;text-align:center}
.ysd-brew .hero .in, .ysd-brew .hero h1, .ysd-brew .hero p{color:#fff !important}
.ysd-brew .hero .k{font-size:12px;letter-spacing:.3em;color:#b89a5a !important;margin:0 0 10px}
.ysd-brew .hero h1{font-size:clamp(28px,6vw,44px);margin:0 0 16px}
.ysd-brew .hero p.lead{max-width:560px;margin:0 auto;opacity:.9}
.ysd-brew section.s{padding:56px 0;border-bottom:1px solid #e3dccb}
.ysd-brew section.s:nth-of-type(even){background:#f2ede1}
.ysd-brew h2{font-size:clamp(22px,4.5vw,28px);margin:0 0 8px}
.ysd-brew h2::after{content:"";display:block;width:36px;height:2px;background:#b89a5a;margin-top:12px}
.ysd-brew .sub{font-size:14px;opacity:.75;margin:12px 0 20px}
.ysd-brew .tw{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid #e3dccb;border-radius:6px;background:#fff}
.ysd-brew table{border-collapse:collapse;width:100%;min-width:560px;font-size:14px}
.ysd-brew th,.ysd-brew td{padding:10px 12px;border-bottom:1px solid #e3dccb;text-align:left;vertical-align:top;white-space:nowrap}
.ysd-brew td:first-child{white-space:normal;font-weight:700;color:#4f5f3a;min-width:140px}
.ysd-brew thead th{background:#4f5f3a;color:#fff;font-weight:600;font-size:13px}
.ysd-brew td small{display:block;opacity:.65;font-size:12px}\n.ysd-brew td.na{opacity:.4}
.ysd-brew ol.steps{list-style:none;counter-reset:st;margin:24px 0 0;padding:0;display:grid;gap:14px}
.ysd-brew ol.steps li{counter-increment:st;display:grid;grid-template-columns:44px 1fr;gap:14px;background:#fff;border:1px solid #e3dccb;border-radius:6px;padding:16px}
.ysd-brew ol.steps li::before{content:counter(st);width:36px;height:36px;border-radius:50%;background:#4f5f3a;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}
.ysd-brew ol.steps h3{font-size:16px;margin:4px 0 4px}
.ysd-brew ol.steps p{margin:0;font-size:15px}
.ysd-brew .tip{margin:18px 0 0;padding:14px 16px;border-left:3px solid #b89a5a;background:#fff;font-size:15px}
.ysd-brew .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:20px}
.ysd-brew .card{background:#fff;border:1px solid #e3dccb;border-radius:6px;padding:16px}
.ysd-brew .card h3{font-size:16px;margin:0 0 6px;color:#4f5f3a}
.ysd-brew .card p{margin:0;font-size:15px}
.ysd-brew .two{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:28px}
.ysd-brew .two p{margin:12px 0 0}
.ysd-brew .cta{text-align:center}
.ysd-brew .btn{display:inline-block;margin-top:18px;background:#4f5f3a;color:#fff !important;text-decoration:none;padding:12px 28px;border-radius:4px;letter-spacing:.06em}
.ysd-brew .close{background:#2b2a26;text-align:center;padding:56px 0}
.ysd-brew .close p{color:#fff !important;margin:0}
.ysd-brew .close .c1{font-size:clamp(18px,4vw,22px);margin-bottom:8px}
.ysd-brew .close .c2{opacity:.8;font-size:14px}
.ysd-brew .close .sg{color:#b89a5a !important;margin-top:18px;font-size:13px;letter-spacing:.2em}
"""

def e(s):
    return html.escape(s, quote=False)

def time_txt(sec, lang):
    m, r = divmod(sec, 60)
    if lang in ("ja", "zh-TW"):
        return (f"{m}分" if m else "") + (f"{r}秒" if r else "")
    mu = "Min." if lang == "de" else "min"
    parts = ([f"{m} {mu}"] if m else []) + ([f"{r} s"] if r else [])
    return " ".join(parts)

def render(lang):
    T = TEXT[lang]
    rows = []
    for key, g, infs in TEAS:
        cells = []
        for i in range(3):
            if i < len(infs):
                c, sec = infs[i]
                cells.append(f"<td><b>{c} °C</b> · {e(time_txt(sec, lang))}<small>{f(c)} °F</small></td>")
            else:
                cells.append("<td class=\"na\">—</td>")
        rows.append(f"<tr><td>{e(T['names'][key])}</td><td>{g} g</td>{''.join(cells)}</tr>")
    steps = lambda items: "".join(f"<li><div><h3>{e(h)}</h3><p>{e(p)}</p></div></li>" for h, p in items)
    cards = "".join(f'<div class="card"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in T["nokyusu"])
    cols = "".join(f"<th>{e(c)}</th>" for c in T["cols"])
    return f"""<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={T['font']}&display=swap" rel="stylesheet">
<style>{CSS}</style>
<div class="ysd-brew" style="--ysd-f:{T['family']}">
<header class="hero"><div class="in"><p class="k">{e(T['kicker'])}</p><h1>{e(T['h1'])}</h1><p class="lead">{e(T['lead'])}</p></div></header>
<section class="s" id="chart"><div class="in"><h2>{e(T['chart_h'])}</h2><p class="sub">{e(T['chart_note'])}</p>
<div class="tw"><table><thead><tr>{cols}</tr></thead><tbody>{''.join(rows)}</tbody></table></div></div></section>
<section class="s" id="kyusu"><div class="in"><h2>{e(T['steps_h'])}</h2><ol class="steps">{steps(T['steps'])}</ol><p class="tip">{e(T['second'])}</p></div></section>
<section class="s" id="no-teapot"><div class="in"><h2>{e(T['nokyusu_h'])}</h2><div class="cards">{cards}</div></div></section>
<section class="s" id="matcha"><div class="in"><h2>{e(T['matcha_h'])}</h2><ol class="steps">{steps(T['matcha'])}</ol><p class="tip">{e(T['matcha_note'])}</p></div></section>
<section class="s" id="cold-brew"><div class="in"><h2>{e(T['cold_h'])}</h2><ol class="steps">{steps(T['cold'])}</ol><p class="tip">{e(T['cold_note'])}</p></div></section>
<section class="s" id="water"><div class="in two"><div><h2>{e(T['water_h'])}</h2><p>{e(T['water'])}</p></div><div><h2>{e(T['store_h'])}</h2><p>{e(T['store'])}</p></div></div></section>
<section class="s cta"><div class="in"><h2 style="display:inline-block">{e(T['cta_h'])}</h2><p>{e(T['cta'])}</p><a class="btn" href="../collections/all">{e(T['cta_btn'])}</a></div></section>
<footer class="close"><div class="in"><p class="c1">{e(T['close1'])}</p><p class="c2">{e(T['close2'])}</p><p class="sg">{e(T['sign'])}</p></div></footer>
</div>"""

def main():
    langs = list(TEXT)
    bodies = {l: render(l) for l in langs}
    for l, b in bodies.items():
        (HERE / f"body.{l}.html").write_text(b, encoding="utf-8")
    tabs = "".join(f'<button onclick="show(\'{l}\')" id="b-{l}">{l}</button>' for l in langs)
    panes = "".join(f'<div class="pane" id="p-{l}" lang="{l}" style="display:none">{bodies[l]}</div>' for l in langs)
    (HERE / "preview.html").write_text(f"""<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Brewing Guide Preview</title>
<style>body{{margin:0;background:#fff}}.bar{{position:sticky;top:0;z-index:9;display:flex;gap:6px;padding:8px 12px;background:#eee;flex-wrap:wrap}}
.bar button{{border:1px solid #999;background:#fff;padding:6px 12px;border-radius:4px;font-size:14px}}.bar button.on{{background:#2b2a26;color:#fff}}
.page{{max-width:100%;overflow-x:hidden}}</style></head><body>
<div class="bar">{tabs}</div><div class="page">{panes}</div>
<script>function show(l){{document.querySelectorAll('.pane').forEach(p=>p.style.display='none');document.getElementById('p-'+l).style.display='block';
document.querySelectorAll('.bar button').forEach(b=>b.classList.remove('on'));document.getElementById('b-'+l).classList.add('on')}}show('ja')</script>
</body></html>""", encoding="utf-8")
    print("written:", ", ".join(f"body.{l}.html" for l in langs), "+ preview.html")

if __name__ == "__main__":
    main()
