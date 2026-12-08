#!/usr/bin/env python3
"""Build the 28-candidate shortlist document for CCST5037 Assignment 2.

Each candidate: Chinese description, explicit CLO mapping with quoted evidence,
original URL, date/outlet/language and access notes.
"""

from __future__ import annotations

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.shared import Cm, Pt, RGBColor

ROOT = __import__("pathlib").Path(__file__).resolve().parent.parent
OUT = ROOT / "Assignment02 mathematical articles 备选新闻28则.docx"

CANDIDATES = [
    # code, theme, outlet, date, lang, title_zh, title_orig, url, desc_zh, clo list, access note
    ("A1", "AI 与数学", "BBC News", "2026-11-20", "EN",
     "Anthropic 或已解决重大数学难题：黎曼猜想",
     "Anthropic may have solved major maths problem Reimann hypothesis",
     "https://www.bbc.com/news/articles/c6pqr2g7w059o",
     "Anthropic 數學家 Levent Alpöge 稱用 Claude 在約六週內完成黎曼猜想的證明，以 Lean 寫成逾 25 萬頁程式碼；BBC 同時引述陶哲軒稱仍需時間消化，並回顧 OpenAI 先前證明的爭議。",
     ["CLO1：文中稱黎曼猜想是「the single most famous problem in maths」，又說素數是「the bedrock of higher maths」，把數學之美與基礎性具體化。",
      "CLO4：報道以 AI 公司介入 170 年難題、學者批評「detrimental to the science of mathematics」為線索，討論數學證明與驗證制度在文明中的位置。"],
     "可直接讀取（已實測 200）；與 A4/A5/A8/A9/A10 同事件，建議只選 1–2 則。"),

    ("A2", "AI 与数学", "NPR", "2026-10-21", "EN",
     "AI 正在撼动数学界，接下来会怎样？",
     "AI is shaking up the field of mathematics. But what comes next?",
     "https://www.npr.org/2026/10/21/nx-s1-5995392/ai-is-shaking-up-the-field-of-mathematics-but-what-comes-next",
     "NPR 報道 OpenAI 公布 370 多道長期難題結果後，數學界忙於核對 AI 證明；文中以 Dana Moshkovitz、Lean 與「raw mathematical data」呈現共同體的額外工作量。",
     ["CLO2：「AI-written mathematical proofs have saddled the community with a lot of extra homework」一句，把數學共同體的核查勞動、信用與規範寫得很具體。",
      "CLO4：報道說 OpenAI 發布 370+ 結果後，數學家要重新分工核對，顯示技術如何改變知識生產。"],
     "可直接讀取；與 A1 互補（A1 單一宣稱，A2 共同體反應）。"),

    ("A3", "AI 与数学", "BBC News", "2026-10-28", "EN",
     "数学界的争吵：AI 是否正在削弱科学？",
     "The maths bust-up fuelling fears that AI is undermining science",
     "https://www.bbc.com/news/articles/c6gelgxjwzdzo",
     "BBC 報道數學家 Tristan Buckmaster 與 Anthropic 的 Levent Alpöge 因同一問題的優先權與外洩爭執，帶出 AI 是否削弱科學誠信、期刊與同行評審是否失靈的討論。",
     ["CLO2：報道以優先權爭執、期刊與同行評審失靈為核心，呈現數學共同體的信用規範。",
      "CLO4：文中「Generative AI has basically disrupted the whole scientific process」把 AI 對科學制度的衝擊點明。"],
     "可直接讀取；偏「制度/爭議」，適合 CLO2 或 CLO4 的論證。"),

    ("A4", "AI 与数学", "NPR", "2026-11-21", "EN",
     "Anthropic 员工声称借 AI 解决数学「圣杯」难题",
     "Anthropic worker claims to have solved a Holy Grail of math problems with the help of AI",
     "https://www.npr.org/2026/11/21/g-s1-154922/anthropic-worker-claims-to-have-solved-a-holy-grail-of-math-problems-with-the-help-of-ai",
     "NPR 報道 Anthropic 員工聲稱用 Claude 解決「數學聖杯」黎曼猜想，並把它放進近月 AI 公司連環宣稱解決數學難題的脈絡。",
     ["CLO1：報道把黎曼猜想稱為「a Holy Grail of math problems」，直接呈現數學問題的經典地位與難度。",
      "CLO4：把單一宣稱放進 AI 公司連環破解數學難題的競賽脈絡，涉及數學知識生產的制度變化。"],
     "可直接讀取；與 A1/A5/A8/A9/A10 同事件。"),

    ("A5", "AI 与数学", "CNN Business", "2026-11-21", "EN",
     "Anthropic 员工声称借 AI 解决数学「圣杯」难题",
     "Anthropic worker claims to have solved a Holy Grail of math problems with the help of AI",
     "https://edition.cnn.com/2026/11/21/tech/anthropic-math-problem-ai",
     "CNN Business 報道同一項黎曼猜想宣稱，強調這是近月第二宗 AI 公司或相關人士破解著名數學難題的說法，並提到約 1,700 萬行 Lean 程式碼。",
     ["CLO1：文中以「a Holy Grail of math problems」定位黎曼猜想，並給出 Lean 證明的規模，呈現數學的嚴謹與難度。",
      "CLO4：報道把它與 OpenAI 之前的宣稱並列，討論 AI 公司進入數學的競賽與驗證問題。"],
     "可直接讀取；與 A1/A4/A8/A9/A10 同事件。"),

    ("A6", "AI 与数学", "明報", "2026-10-08", "ZH",
     "OpenAI 发布 722 篇数学成果，3 条千禧年难题获进展",
     "OpenAI發布722篇數學成果 3條「千禧年大獎難題」獲進展",
     "https://news.mingpao.com/pns/%E7%B6%93%E6%BF%9F/article/20261008/s00004/1791395932504",
     "明報報道 OpenAI 在 GitHub 發布 722 篇由內部模型撰寫的數學論文，涵蓋 372 組難題，並稱在 3 條千禧年大獎難題（包括黎曼猜想）取得進展；數學界對其驗證與炒作有保留。",
     ["CLO1：文中列舉幾何、代數、數學物理及 3 條千禧年難題（含黎曼猜想），呈現數學問題的難度與美。",
      "CLO4：以「AI 可能只需多個小時破解人類長年難題」為框架，討論 AI 對數學知識生產的衝擊。"],
     "可直接讀取；與 A12/A13 同屬「OpenAI 大規模發布」事件，可三選一。"),

    ("A7", "AI 与数学", "明報", "2026-10-13", "ZH",
     "加速数学 AI 研究：丘成桐召集实验室联盟",
     "加速數學AI研究 丘成桐召實驗室聯盟",
     "https://news.mingpao.com/pns/%E4%B8%AD%E5%9C%8B/article/20261013/s00013/1791824911019",
     "明報報道丘成桐牽頭的「丘成桐數學與人工智能實驗室聯盟」在清華成立，目標是以 AI 加速數學與交叉學科研究，並以數學理論支撐 AI 發展。",
     ["CLO4：報道說聯盟「以人工智能（AI）加速數學與交叉學科研究，以數學理論創新支撐人工智能發展」，直接談數學在科研文明中的組織方式。",
      "CLO2：聯盟的成立體現數學共同體如何回應技術變革、調整研究制度。"],
     "正文較短（約 780 字含導航）；可直接讀取。"),

    ("A8", "AI 与数学", "明報", "2026-11-22", "ZH",
     "Anthropic 数学家称用 AI 证明黎曼猜想",
     "Anthropic數學家 稱用AI證黎曼猜想",
     "https://news.mingpao.com/pns/%E5%9C%8B%E9%9A%9B/article/20261122/s00014/1795281799177",
     "明報國際版跟進黎曼猜想風波：Anthropic 數學家在上市翌日公布，約六週內用非公開版 Claude 完成證明，並以逾 25 萬頁 Lean 程式碼代替傳統論文。",
     ["CLO1：報道以黎曼猜想為「數學界最大難題」，並交代 25 萬頁 Lean 程式碼，呈現證明規模與數學的嚴謹。",
      "CLO4：以「上市翌日公布、沒有傳統論文」為細節，討論 AI 時代的證明、驗證與學術制度。"],
     "可直接讀取；與 A1/A4/A5/A9/A10 同事件，中文長文版。"),

    ("A9", "AI 与数学", "香港01", "2026-11-21", "ZH",
     "黎曼猜想迎突破：Anthropic 专家称凭 AI 破解，史丹福学者另抛证明",
     "黎曼猜想迎突破 Anthropic專家稱憑AI破解 史丹福學者另拋證明",
     "https://www.hk01.com/%E5%8D%B3%E6%99%82%E5%9C%8B%E9%9A%9B/60413420",
     "香港01 報道 Alpöge 以 Claude 證明黎曼猜想，同時提到史丹福數學家 Masullo 另提一份不靠 AI 的獨立證明，形成兩條路徑的對照。",
     ["CLO1：報道同時呈現 AI 證明與獨立證明，展示數學證明可以有多條路徑，體現數學之「道」。",
      "CLO2：獨立證明的出現說明數學共同體的競爭、複核與信用機制。"],
     "可直接讀取；與 A1/A4/A5/A8/A10 同事件，但多了「獨立證明」角度。"),

    ("A10", "AI 与数学", "香港01", "2026-11-22", "ZH",
     "黎曼猜想获 Lean 社群认证：Claude 协助破解 167 年难题",
     "黎曼猜想獲Lean社群認證 Claude AI協助破解167年難題",
     "https://www.hk01.com/%E5%8D%B3%E6%99%82%E5%9C%8B%E9%9A%9B/60413596",
     "香港01 報道 Lean FRO 與 Mathlib 社群確認該形式化證明正確：5 項主要定理只依賴 3 項標準公理，兩套獨立內核均接受完整證明。",
     ["CLO1：Lean 逐行核對、5 項定理僅依賴 3 項公理，具體展示形式化驗證的嚴謹與數學之美。",
      "CLO2：Lean FRO/Mathlib 的聯合聲明是數學共同體建立信任、分配credit的具體機制。"],
     "可直接讀取；同事件中「驗證」角度最強，適合 CLO2。"),

    ("A11", "AI 与数学", "明報", "2026-11-08", "ZH",
     "未来科学大奖得主：AI 对基础数学研究带来巨大冲击",
     "未來科學大獎得主﹕AI對基礎數學研究帶來巨大衝擊",
     "https://news.mingpao.com/ins/%E6%B8%AF%E8%81%9E/article/20261108/s00001/1794140704802",
     "明報報道未來科學大獎週期間，數學與計算機科學獎得主袁新意來港與近 200 名中學生對話，稱 AI 將打破應用數學的堡壘，同時給基礎數學研究帶來巨大衝擊。",
     ["CLO4：袁新意說 AI 將「打破科學與工程應用數學知識的堡壘」，同時「給基礎數學研究帶來巨大衝擊及挑戰」，直接談數學與文明。",
      "CLO2：未來科學大獎週把數學家帶到香港中學生面前，體現數學文化的公共傳播。"],
     "可直接讀取；與 C3 同屬「未來科學大獎」活動，二選一。"),

    ("A12", "AI 与数学", "The Independent", "2026-10-08", "EN",
     "AI 正引发一场可能「弄断互联网」的「数学末日」",
     "AI is causing a 'mathocalypse' that could break the internet",
     "https://www.independent.co.uk/tech/ai-mathematics-openai-cryptography-internet-b3063456.html",
     "Independent 科技版以「mathocalypse」形容 OpenAI 近月的數學突破，並指出其對互聯網與加密貨幣安全的潛在影響（密碼學依賴數論難題）。",
     ["CLO4：文章把 AI 解數學難題與互聯網、加密貨幣安全相連，說明數論與密碼學是數字文明的基石。",
      "CLO1：以「mathocalypse」形容數學的轉折點，呈現數學之用與影響力。"],
     "可直接讀取；與 A6/A13 同屬「OpenAI 發布」事件。"),

    ("A13", "AI 与数学", "The Independent", "2026-10-09", "EN",
     "数学家对 OpenAI 非常愤怒，原因如下",
     "Mathematicians are very, very angry at OpenAI. Here's why",
     "https://www.independent.co.uk/tech/mathematicians-are-very-very-angry-at-openai-here-s-why-b3064273.html",
     "Independent 報道數學家對 OpenAI 大規模發布 AI 數學成果的不滿，焦點包括信用、驗證、炒作，以及 AI 公司與數學社群的緊張關係。",
     ["CLO2：文中數學家稱 OpenAI 正在「undermining the field」，報道聚焦共同體的信用、驗證與情緒。",
      "CLO4：爭論涉及 AI 公司如何改變科學傳播與知識生產。"],
     "可直接讀取；與 A6/A12 同事件，偏「共同體反應」。"),

    ("B1", "数学教育", "BBC News", "2026-10-20", "EN",
     "GCSE 数学改革被指「抽走学生脚下的地毯」",
     "Changes to GCSE Maths 'pulling the rug out from under pupils'",
     "https://www.bbc.com/news/articles/cwj34rxmdz52o",
     "BBC 北愛教育報道：2027 年起 GCSE 數學 11 月考試只限重考，取消學生在 Year 11、Year 12 分段應考以逐級提升成績的安排；數學科主任與學生現身說法。",
     ["CLO2：報道以 GCSE 數學分段考試取消為核心，展示社會如何制度性地評價數學能力。",
      "CLO3：考試政策與學校、學生、教育部門的互動，是數學與制度的交織。"],
     "可直接讀取；與 B2 同為英文教育新聞，可互補。"),

    ("B2", "数学教育", "CBC News", "2026-10-03", "EN",
     "学生成绩下滑，加拿大重新审视数学教学",
     "Sliding student scores spark fresh calls to revisit how we're teaching math",
     "https://www.cbc.ca/news/canada/sliding-math-scores-9.7366473",
     "CBC 報道加拿大數學成績下滑，訪問教師、JUMP Math 創辦人 John Mighton 與學區數學主管，討論基礎訓練與探究式教學的張力。",
     ["CLO2：報道把成績下滑放進教學法爭論，呈現社會對「什麼叫會數學」的分歧。",
      "CLO4：Mighton 追問公民如何思考風險、概率與科學，連接數學與公民判斷。"],
     "可直接讀取；與 B3 同為加拿大教育，但主題層次不同。"),

    ("B3", "数学教育", "CBC News", "2026-09-28", "EN",
     "New Brunswick 青年基本数学能力「雪崩式」下滑",
     "N.B. youth have seen 'avalanche' of decline in basic math skills",
     "https://www.cbc.ca/news/canada/new-brunswick/math-skills-decline-9.7358080",
     "CBC 報道 New Brunswick 青年的基本數學能力在國際調查中持續下滑，研究者稱之為「雪崩式」下跌，並連結到知識經濟的挑戰。",
     ["CLO2：報道以國際調查與地方教育文化為線索，呈現一個社會如何理解數學能力。",
      "CLO4：把數學能力與「knowledge economy」相連，說明數學在文明/經濟中的角色。"],
     "可直接讀取；日期 09-28，靠近作業窗口下限，適合想用早段新聞的人。"),

    ("B4", "数学教育", "明報", "2026-11-06", "ZH",
     "TSA 小三数学达标率 23 年新低，找赎题近半答错",
     "TSA小三數學達標率23年低 找贖題近半答錯 有校長稱未反映STEAM能力",
     "https://news.mingpao.com/pns/%E6%95%99%E8%82%B2/article/20261106/s00011/1793902710478",
     "明報報道 2026 年 TSA 結果：小三數學達標率 84.7%，為 2004 年以來新低；找贖題近半答錯，校長從電子支付、減少操練、STEAM 評核錯位等角度分析。",
     ["CLO2：報道用 TSA 數據與校長訪談，呈現香港社會對數學能力的期待與焦慮。",
      "CLO4：把數學達標率與 STEAM、城市人力資本相連。"],
     "可直接讀取；與 B5 同屬 TSA 事件，建議二選一。"),

    ("B5", "数学教育", "明報", "2026-11-09", "ZH",
     "社评：学生数学水平应关注，加强培育扎实基本功",
     "社評：學生數學水平應關注 加強培育紮實基本功",
     "https://news.mingpao.com/pns/%E7%A4%BE%E8%A9%95/article/20261109/s00003/1794160668278",
     "明報社評跟進 TSA 與 PISA 數據，主張正視學生數學水平、加強紮實基本功，並討論 STEAM 與數學的關係。",
     ["CLO2：社評主張加強數學基本功，反映社會對數學教育目標的爭論。",
      "CLO4：把數學水平與香港競爭力、STEAM 人才相連。"],
     "可直接讀取；評論體裁，適合想展示「觀點」而非純新聞。"),

    ("B6", "数学教育", "明報", "2026-10-18", "ZH",
     "当 AI 能给出答案，我们为何还要学数学？——专访叶昊明",
     "什麼人訪問什麼人：當AI能給出答案，我們為何還要學數學？——專訪數學歷史與教育研究者葉昊明",
     "https://news.mingpao.com/pns/%E5%89%AF%E5%88%8A/article/20261018/s00005/1792254159091",
     "明報副刊專訪數學歷史與教育研究者葉昊明，追問「當 AI 能給出答案，我們為何還要學數學」，討論數學教育的目的與價值。",
     ["CLO2：專訪直接追問數學教育的文化目的，適合支撐「數學作為人類文化」的論點。",
      "CLO3：把數學學習與 AI 時代的知識/教育制度相連。"],
     "可直接讀取；與 B7 同屬「AI 時代數學教育」評論，二選一。"),

    ("B7", "数学教育", "明報", "2026-11-12", "ZH",
     "罗浩源：当 AI 夺走数学的「计算权」——中小学数学课如何培养「数学魅力」",
     "羅浩源：當AI奪走數學的「計算權」——中小學數學課如何培養「數學魅力」",
     "https://news.mingpao.com/pns/%E8%A7%80%E9%BB%9E/article/20261112/s00012/1794413802344",
     "明報觀點版刊出羅浩源評論：AI 奪走數學的「計算權」，中小學數學課應轉向培養提出好問題、跨學科聯想與敘事溝通的「數學魅力」。",
     ["CLO2：評論主張數學課從計算轉向「數學魅力」，是數學教育文化的討論。",
      "CLO3：把數學教育與 AI、跨學科能力相連。"],
     "可直接讀取；觀點文章，適合 CLO2/CLO3。"),

    ("C1", "人物 / 奖项", "明報", "2026-11-03", "ZH",
     "数学家王虹访中大，领「求是奖」并开讲",
     "【Emily】數學家王虹訪中大 領「求是獎」兼開講",
     "https://news.mingpao.com/pns/%E6%B8%AF%E8%81%9E/article/20261103/s00002/1793639812708",
     "明報 Emily 欄報道 2026 菲爾茲獎得主王虹訪中大，領取求是傑出科學家獎，並以手寫簡報講解三維掛谷猜想的破解；學生形容她只講最基礎概念、用生動例子。",
     ["CLO2：報道以菲爾茲獎得主訪港、手寫簡報講掛谷猜想為核心，呈現數學家作為文化人物。",
      "CLO3：大學、獎項與公眾講座構成數學與制度的交織。"],
     "可直接讀取；正文約 325 字短訊，若需長文可換 C3/C4。"),

    ("C2", "人物 / 奖项", "香港01", "2026-11-11", "ZH",
     "邵逸夫奖颁奖礼：数学科学奖表彰深刻数学分析的应用",
     "邵逸夫獎頒獎禮｜陳竺等7人奪獎白血病治癒率變高　明年設電腦獎",
     "https://www.hk01.com/%E5%B0%88%E4%B8%8A%E6%95%99%E8%82%B2/60409452",
     "香港01 報道 2026 邵逸夫獎頒獎禮：數學科學獎頒予 Emmanuel Candès 與 Camillo De Lellis，表彰他們把深刻數學分析用於信息論、信號處理、統計與幾何測度論等；2027 年起增設計算機科學獎。",
     ["CLO1：報道以「運用深刻數學分析技術解決重要應用」為表彰理由，展示數學之用。",
      "CLO2：邵逸夫獎作為公共榮譽，體現數學文化的制度性認可。"],
     "可直接讀取；獎項表中含多個獎項，引用時聚焦數學科學獎段落。"),

    ("C3", "人物 / 奖项", "明報", "2026-10-16", "ZH",
     "2026 未来科学大奖展览今起科学馆举行",
     "2026未來科學大獎展覽今起科學館舉行 介紹獲獎科學家成就及研究成果",
     "https://news.mingpao.com/ins/%E6%B8%AF%E8%81%9E/article/20261016/s00001/1792146703090",
     "明報報道香港科學館的 2026 未來科學大獎展覽（至 11 月 18 日），介紹袁新意在算術幾何的奠基性貢獻等獲獎者工作。",
     ["CLO2：展覽把袁新意的算術幾何貢獻介紹給公眾，體現數學文化的公共傳播。",
      "CLO1：報道點出算術幾何的奠基性貢獻，呈現數學之深與美。"],
     "可直接讀取；與 A11 同活動，二選一。"),

    ("C4", "人物 / 奖项", "星島日報", "2026-11-24", "ZH",
     "北大「韦神」获杰青奖，曾破解近 140 年数学难题",
     "北大「韋神」獲傑青獎 曾破解近140年數學難題",
     "https://www.stheadline.com/daily-china/3640454/%E5%8C%97%E5%A4%A7%E9%9F%8B%E7%A5%9E%E7%8D%B2%E5%82%91%E9%9D%92%E7%8D%8E-%E6%9B%BE%E7%A0%B4%E8%A7%A3%E8%BF%91140%E5%B9%B4%E6%95%B8%E5%AD%B8%E9%9B%A3%E9%A1%8C",
     "星島報道北京大學「韋神」韋東奕獲北京市傑出青年中關村獎；他曾連續兩屆國際數學奧林匹克滿分金牌，並破解近 140 年數學難題。",
     ["CLO2：報道以「韋神」的公眾形象、奧賽滿分金牌與傑青獎為線索，呈現數學家作為文化人物。",
      "CLO1：提到他「破解近 140 年數學難題」，呈現數學難度與美。"],
     "可直接讀取；正文約 400 字短訊，適合作為本地人物補充。"),

    ("D1", "日常文化 / 概率", "香港01", "2026-11-07", "ZH",
     "「最惨六合彩」：港女买中头奖 6 个号码却无法领头奖",
     "最慘六合彩｜港女買中頭獎6個號碼 卻1原因無法領頭獎崩潰：點解",
     "https://www.hk01.com/%E7%86%B1%E7%88%86%E8%A9%B1%E9%A1%8C/60407756",
     "香港01 熱話報道一名港女在同一張六合彩彩票上集齊頭獎 6 個號碼，但因分開兩注只中兩注七獎共 80 元；文章以「數學概率原理」解釋每注獨立、不能合併。",
     ["CLO1：文章用「數學概率原理」解釋每注獨立、不能合併，展示概率之用與「道」。",
      "CLO3：把數學放進六合彩與網民討論的日常文化。"],
     "可直接讀取；短篇（約 1,700 字），但數學解釋完整。"),

    ("D2", "日常文化 / 文学", "明報", "2026-11-15", "ZH",
     "无限趋近，终不可得——访黄碧云谈《Epsilon——并非零》",
     "什麼人訪問什麼人：無限趨近，終不可得——趁《Epsilon——並非零》訪黃碧雲（部分）",
     "https://news.mingpao.com/pns/%E5%89%AF%E5%88%8A/article/20261115/s00005/1794671473797",
     "明報副刊專訪黃碧雲談《Epsilon——並非零》：以 ε（無窮小量）串起芝諾悖論、第二次數學危機、極限、羅素悖論、哥德爾不完備定理與平行公設。",
     ["CLO3：訪談以 ε、芝諾、哥德爾、平行公設進入小說，直接展示數學與文學的交織。",
      "CLO2：黃碧雲談數學訓練如何影響寫作，呈現數學作為文化養分。"],
     "可直接讀取；長文（約 5,500 字），最強 CLO3 樣本。"),

    ("D3", "日常文化 / 谜题", "香港01", "2026-11-21", "ZH",
     "数学 IQ 题：3 人围坐自称较年轻，最多几人说真话？",
     "數學IQ題｜3人圍坐齊自稱較年輕　最多幾人講真話？答案出乎意料",
     "https://www.hk01.com/%E7%86%B1%E7%88%86%E8%A9%B1%E9%A1%8C/60412458",
     "香港01 熱話轉載《衛報》Daniel Griller 的圓桌年齡邏輯題：3 人版最多 2 人、最少 1 人說真話；7 人版最多 4 人；999 人版最多 993 人、最少 0 人。",
     ["CLO1：文章以 3/7/999 人邏輯題展示定義、排序與逐案檢查的數學之「道」。",
      "CLO3：把數學作為大眾媒體中的休閒/謎題文化。"],
     "可直接讀取；適合 CLO1 的「Way」與 CLO3 的日常文化。"),

    ("D4", "日常文化 / 随笔", "明報", "2026-11-15", "ZH",
     "编者话：动动数学脑",
     "編者話：動動數學腦",
     "https://news.mingpao.com/pns/%E5%89%AF%E5%88%8A/article/20261115/s00005/1794671473527",
     "明報副刊編者話《動動數學腦》：寫咖啡室裡年輕人討論物理，感慨 AI 年代仍有人願意動腦；同版引出黃碧雲的數學專訪。",
     ["CLO2：編者話把「動腦/思考」與當期數學專訪並置，呈現數學在日常生活與副刊文化中的位置。",
      "CLO3：將數學閱讀與文學/副刊文化相連。"],
     "可直接讀取；正文短、數學關聯較弱，建議作為「日常文化」的備用而非首選。"),
]

THEME_ORDER = ["AI 与数学", "数学教育", "人物 / 奖项", "日常文化 / 概率", "日常文化 / 文学",
               "日常文化 / 谜题", "日常文化 / 随笔"]


def set_font(run, size=10.5, bold=False, color=None, east="宋体"):
    run.font.name = "Times New Roman"
    rpr = run._element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    rf.set(qn("w:eastAsia"), east)
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)


def add_link(paragraph, url, text=None):
    part = paragraph.part
    rid = part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rf = OxmlElement("w:rFonts")
    rf.set(qn("w:ascii"), "Times New Roman")
    rf.set(qn("w:hAnsi"), "Times New Roman")
    rPr.append(rf)
    c = OxmlElement("w:color")
    c.set(qn("w:val"), "0563C1")
    rPr.append(c)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), "17")
    rPr.append(sz)
    r.append(rPr)
    t = OxmlElement("w:t")
    t.text = text or url
    t.set(qn("xml:space"), "preserve")
    r.append(t)
    hl.append(r)
    paragraph._p.append(hl)


def main():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.top_margin = sec.bottom_margin = Cm(2.2)
    sec.left_margin = sec.right_margin = Cm(2.3)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(10.5)
    normal.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "宋体")
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(3)
    for name, size in (("Heading 1", 15), ("Heading 2", 12)):
        st = doc.styles[name]
        st.font.name = "Arial"
        st.font.size = Pt(size)
        st.font.bold = True
        st.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "黑体")
        st.paragraph_format.space_before = Pt(8)
        st.paragraph_format.space_after = Pt(3)
        st.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)

    # footer
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = footer.add_run("CCST5037 Assignment 2 备选新闻 · 2026-11-26")
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    # title
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("CCST5037 Assignment 2")
    set_font(r, 20, True, (0x1F, 0x2A, 0x44), "黑体")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("数学剪报备选 28 则（供选择）")
    set_font(r, 14, True, (0x33, 0x33, 0x33), "黑体")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("每则含：中文描述 · CLO 对接（附文中引文）· 原始链接 · 日期/来源/语言 · 访问备注")
    set_font(r, 9.5, False, (0x55, 0x55, 0x55))

    h = doc.add_heading(level=1)
    set_font(h.add_run("怎么用这份清单"), 15, True, (0x1F, 0x2A, 0x44), "黑体")
    for t in [
        "全部 28 则的出版日都在 2026-09-19 或之后，来源为大众媒体，正文明确出现 mathematics / maths / 數學。",
        "先按主题挑 10 则；同一事件（例如黎曼猜想）只建议选 1–2 则，避免十则都在讲同一件事。",
        "每则的「CLO 对接」直接给出文中可引用的句子/短语；写英文说明时点名 CLO 并要求「文章如何体现」，不要只贴标签。",
        "中文条目记得在最终 PDF 附英文 description/translation；英文条目可在引文处附中译，方便批改者。",
        "标注「需人工」的条目要用浏览器打开并截图；其余均已实测可直接读取。",
    ]:
        p = doc.add_paragraph(style="List Bullet")
        set_font(p.add_run(t), 10)

    # index table
    doc.add_heading(level=1)
    h = doc.paragraphs[-1]
    set_font(h.add_run("快速索引"), 15, True, (0x1F, 0x2A, 0x44), "黑体")
    table = doc.add_table(rows=1, cols=6)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    heads = ["#", "主题", "来源 / 日期", "语", "标题（中文）", "CLO"]
    for i, htxt in enumerate(heads):
        set_font(table.rows[0].cells[i].paragraphs[0].add_run(htxt), 9, True)
    for code, theme, outlet, date, lang, tzh, torig, url, desc, clos, access in CANDIDATES:
        cells = table.add_row().cells
        vals = [code, theme, f"{outlet} / {date}", lang, tzh,
                "、".join(c.split("：")[0] for c in clos)]
        for i, v in enumerate(vals):
            set_font(cells[i].paragraphs[0].add_run(v), 8.5)
    widths = [1.1, 2.3, 3.0, 0.9, 7.2, 2.0]
    for row in table.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)

    # recommended sets
    doc.add_heading(level=1)
    set_font(doc.paragraphs[-1].add_run("推荐 10 则组合"), 15, True, (0x1F, 0x2A, 0x44), "黑体")
    for label, text in [
        ("方案 A（主题均衡，推荐）",
         "A1（BBC 黎曼）+ A2（NPR 共同體）+ B1（BBC GCSE）+ B2（CBC 加拿大）+ B4（明報 TSA）"
         "+ C1（王虹）+ C2（邵逸夫獎）+ D1（六合彩）+ D2（黃碧雲）+ D3（IQ 題）"
         " → 4 英文 + 6 中文；AI 2、教育 3、人物 2、日常 3；四條 CLO 全覆蓋。"),
        ("方案 B（英文較多）",
         "A1 + A3 + A5 + A12 + B1 + B2 + B3 + C2 + D1 + D3"
         " → 7 英文 + 3 中文；適合英文寫作較順、想展示國際視野。"),
        ("方案 C（本地／中文較多）",
         "A1 + B4 + B5 + B7 + C1 + C3 + C4 + D1 + D2 + D3"
         " → 1 英文 + 9 中文；適合想突出香港本地與中文媒體（A1 為英文主稿，其餘本地）。"), ]:
        p = doc.add_paragraph()
        set_font(p.add_run(label + "："), 10.5, True)
        set_font(p.add_run(text), 10)

    # details by theme
    for theme in ["AI 与数学", "数学教育", "人物 / 奖项", "日常文化 / 概率", "日常文化 / 文学", "日常文化 / 谜题", "日常文化 / 随笔"]:
        items = [c for c in CANDIDATES if c[1] == theme]
        if not items:
            continue
        doc.add_page_break()
        doc.add_heading(level=1)
        set_font(doc.paragraphs[-1].add_run(f"{theme}（{len(items)} 则）"), 15, True, (0x1F, 0x2A, 0x44), "黑体")
        for code, theme2, outlet, date, lang, tzh, torig, url, desc, clos, access in items:
            doc.add_heading(level=2)
            set_font(doc.paragraphs[-1].add_run(f"{code}｜{tzh}"), 12, True, (0x1F, 0x2A, 0x44), "黑体")
            p = doc.add_paragraph()
            set_font(p.add_run(torig), 9, False, (0x55, 0x55, 0x55))
            p = doc.add_paragraph()
            set_font(p.add_run(f"来源：{outlet}　日期：{date}　语言：{'英文' if lang == 'EN' else '中文'}"), 9.5)
            p = doc.add_paragraph()
            set_font(p.add_run("原始链接："), 9)
            add_link(p, url, url)

            p = doc.add_paragraph()
            set_font(p.add_run("中文描述："), 10, True)
            set_font(p.add_run(desc), 10)

            p = doc.add_paragraph()
            set_font(p.add_run("CLO 对接："), 10, True)
            for c in clos:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.6)
                set_font(p.add_run("• " + c), 10)

            p = doc.add_paragraph()
            set_font(p.add_run("门槛 / 访问：日期 ✓　大众媒体 ✓　显式数学 ✓　"), 9, False, (0x33, 0x66, 0x33))
            set_font(p.add_run(access), 9, False, (0x66, 0x66, 0x66))

    # same-event table
    doc.add_page_break()
    doc.add_heading(level=1)
    set_font(doc.paragraphs[-1].add_run("同一事件的重复报道（择一或择二）"), 15, True, (0x1F, 0x2A, 0x44), "黑体")
    groups = [
        ("黎曼猜想 / Anthropic 宣稱", "A1, A4, A5, A8, A9, A10"),
        ("OpenAI 大規模數學發布", "A6, A12, A13"),
        ("香港 TSA / 數學水平", "B4, B5"),
        ("未來科學大獎", "A11, C3"),
        ("AI 時代數學教育評論", "B6, B7"),
    ]
    table = doc.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    for i, htxt in enumerate(("事件", "可選條目")):
        set_font(table.rows[0].cells[i].paragraphs[0].add_run(htxt), 9, True)
    for ev, codes in groups:
        cells = table.add_row().cells
        set_font(cells[0].paragraphs[0].add_run(ev), 9)
        set_font(cells[1].paragraphs[0].add_run(codes), 9)

    # notes
    doc.add_heading(level=1)
    set_font(doc.paragraphs[-1].add_run("使用提醒"), 15, True, (0x1F, 0x2A, 0x44), "黑体")
    for t in [
        "本清单只做选材；每则的最終英文說明需你自己寫（或参考 A 系列條目的既有草稿），不要直接複製新聞句子。",
        "若選 SCMP / Guardian / Economist 等有付費牆或反爬的來源，需用瀏覽器打開並截全頁；本清單默認避開這些來源。",
        "日期以文章頁面顯示為準；A12/A13 為 10-08/10-09，B3 為 09-28，C4 為 11-24，仍在窗口內。",
        "同一事件只選 1–2 則，並在英文說明中說明「為何選這家媒體/這個角度」，這會直接影響 persuasion 分。",
        "最终仍需 name、UID、tutorial group；本清單不含個人資料。",
    ]:
        p = doc.add_paragraph(style="List Bullet")
        set_font(p.add_run(t), 9.5)

    doc.save(OUT)
    print("wrote", OUT, f"{OUT.stat().st_size/1024:.0f} KB")


if __name__ == "__main__":
    main()
