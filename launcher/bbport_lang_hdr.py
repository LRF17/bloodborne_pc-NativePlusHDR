# SPDX-License-Identifier: GPL-2.0-or-later
"""The HDR build's own texts (Setup > Picture, and the note instead of release updates), in every language
besides English. Keyed by the English text like bbport_lang; merged into its tables on import."""
import bbport_lang

KEYS = [
    'This is an HDR test build: updates come from its own GitHub builds, not from the releases.',
    'HDR mode',
    "bbport HDR shows the game's own light above white (the sun, lamps, fire). Brightness, peak, tone mapper, "
    'color grading and presets are in the in-game menu (Insert or L3+R3), live.',
    'HDR diagnostic (collect shaders)',
    "Saves the game's shaders and analyses a frame every 20 s, in the saves folder under shader/dumps. Slower: "
    'turn it off afterwards.',
]
TEXTS = {
    'ru': ['Это тестовая HDR-сборка: обновления берутся из её собственных сборок на GitHub, а не из релизов.',
           'Режим HDR',
           'bbport HDR показывает собственный свет игры выше белого (солнце, лампы, огонь). Яркость, пик, '
           'тонмаппер, цвет и пресеты — в меню игры (Insert или L3+R3), на лету.',
           'Диагностика HDR (сбор шейдеров)',
           'Сохраняет шейдеры игры и анализирует кадр каждые 20 с (папка сохранений, shader/dumps). Медленнее: '
           'потом выключите.'],
    'ar': ['هذه نسخة HDR تجريبية: تأتي التحديثات من نسخها الخاصة على GitHub، لا من الإصدارات.',
           'وضع HDR',
           'يعرض bbport HDR ضوء اللعبة نفسه فوق الأبيض (الشمس والمصابيح والنار). السطوع والذروة ومُعيِّن الدرجات '
           'وتدرج الألوان والإعدادات المسبقة في قائمة اللعبة (Insert أو L3+R3)، مباشرةً.',
           'تشخيص HDR (جمع المظللات)',
           'يحفظ مظللات اللعبة ويحلل إطارًا كل 20 ثانية، في مجلد الحفظ ضمن shader/dumps. أبطأ: أوقفه بعد ذلك.'],
    'es': ['Esta es una versión de prueba HDR: las actualizaciones vienen de sus propias compilaciones en GitHub, '
           'no de las versiones publicadas.',
           'Modo HDR',
           'bbport HDR muestra la luz propia del juego por encima del blanco (el sol, las lámparas, el fuego). '
           'Brillo, pico, mapeador de tonos, corrección de color y preajustes están en el menú del juego (Insert o '
           'L3+R3), en directo.',
           'Diagnóstico HDR (recopilar shaders)',
           'Guarda los shaders del juego y analiza un fotograma cada 20 s, en la carpeta de partidas, en '
           'shader/dumps. Más lento: desactívalo después.'],
    'pt': ['Esta é uma versão de teste HDR: as atualizações vêm das suas próprias compilações no GitHub, não dos '
           'lançamentos.',
           'Modo HDR',
           'O bbport HDR mostra a própria luz do jogo acima do branco (o sol, as lâmpadas, o fogo). Brilho, pico, '
           'mapeador de tons, correção de cor e predefinições estão no menu do jogo (Insert ou L3+R3), ao vivo.',
           'Diagnóstico HDR (recolher shaders)',
           'Guarda os shaders do jogo e analisa um fotograma a cada 20 s, na pasta de gravações, em shader/dumps. '
           'Mais lento: desligue depois.'],
    'fr': ['Ceci est une version de test HDR : les mises à jour viennent de ses propres compilations sur GitHub, '
           'pas des versions publiées.',
           'Mode HDR',
           'bbport HDR affiche la lumière propre du jeu au-delà du blanc (le soleil, les lampes, le feu). '
           'Luminosité, pic, mappage tonal, étalonnage des couleurs et préréglages sont dans le menu du jeu (Insert '
           'ou L3+R3), en direct.',
           'Diagnostic HDR (collecte des shaders)',
           'Enregistre les shaders du jeu et analyse une image toutes les 20 s, dans le dossier des sauvegardes, '
           'sous shader/dumps. Plus lent : désactivez-le ensuite.'],
    'de': ['Dies ist ein HDR-Testbuild: Updates kommen aus seinen eigenen GitHub-Builds, nicht aus den Releases.',
           'HDR-Modus',
           'bbport HDR zeigt das eigene Licht des Spiels über Weiß (Sonne, Lampen, Feuer). Helligkeit, '
           'Spitzenwert, Tonemapper, Farbkorrektur und Voreinstellungen sind live im Spielmenü (Insert oder L3+R3).',
           'HDR-Diagnose (Shader sammeln)',
           'Speichert die Shader des Spiels und analysiert alle 20 s ein Bild, im Speicherstandordner unter '
           'shader/dumps. Langsamer: danach wieder ausschalten.'],
    'it': ['Questa è una versione di prova HDR: gli aggiornamenti arrivano dalle sue build su GitHub, non dalle '
           'release.',
           'Modalità HDR',
           'bbport HDR mostra la luce propria del gioco oltre il bianco (sole, lampade, fuoco). Luminosità, picco, '
           'tone mapper, correzione del colore e preset sono nel menu di gioco (Insert o L3+R3), in tempo reale.',
           'Diagnostica HDR (raccolta shader)',
           'Salva gli shader del gioco e analizza un fotogramma ogni 20 s, nella cartella dei salvataggi, in '
           'shader/dumps. Più lento: disattivala dopo.'],
    'pl': ['To testowa wersja HDR: aktualizacje pochodzą z jej własnych kompilacji na GitHubie, a nie z wydań.',
           'Tryb HDR',
           'bbport HDR pokazuje własne światło gry powyżej bieli (słońce, lampy, ogień). Jasność, szczyt, '
           'mapowanie tonów, korekcja barw i presety są w menu gry (Insert lub L3+R3), na żywo.',
           'Diagnostyka HDR (zbieranie shaderów)',
           'Zapisuje shadery gry i analizuje klatkę co 20 s, w folderze zapisów w shader/dumps. Wolniej: potem '
           'wyłącz.'],
    'tr': ['Bu bir HDR test sürümü: güncellemeler yayımlanan sürümlerden değil, kendi GitHub derlemelerinden gelir.',
           'HDR modu',
           'bbport HDR, oyunun beyazın üzerindeki kendi ışığını gösterir (güneş, lambalar, ateş). Parlaklık, tepe '
           'değeri, ton eşleyici, renk ayarı ve ön ayarlar oyun menüsünde (Insert veya L3+R3), anında.',
           'HDR tanılama (gölgelendiricileri topla)',
           'Oyunun gölgelendiricilerini kaydeder ve her 20 sn’de bir kareyi inceler; kayıt klasöründe shader/dumps '
           'altında. Daha yavaş: sonrasında kapatın.'],
    'zh': ['这是 HDR 测试版：更新来自它自己的 GitHub 构建，而不是正式发布版本。',
           'HDR 模式',
           'bbport HDR 显示游戏本身高于白色的光（太阳、灯、火）。亮度、峰值、色调映射、调色和预设可在游戏内菜单'
           '（Insert 或 L3+R3）中实时调整。',
           'HDR 诊断（收集着色器）',
           '保存游戏的着色器并每 20 秒分析一帧，位于存档文件夹的 shader/dumps 下。会变慢：之后请关闭。'],
    'ja': ['これは HDR テストビルドです。更新はリリースではなく、このビルド独自の GitHub ビルドから入手します。',
           'HDR モード',
           'bbport HDR は、白を超えるゲーム本来の光（太陽、ランプ、炎）を表示します。明るさ、ピーク、トーンマッパー、'
           'カラー調整、プリセットはゲーム内メニュー（Insert または L3+R3）でその場で変更できます。',
           'HDR 診断（シェーダー収集）',
           'ゲームのシェーダーを保存し、20 秒ごとに 1 フレームを解析します（セーブフォルダーの shader/dumps）。'
           '動作が遅くなるため、終わったらオフにしてください。'],
    'ko': ['HDR 테스트 빌드입니다. 업데이트는 정식 릴리스가 아니라 이 빌드의 GitHub 빌드에서 받습니다.',
           'HDR 모드',
           'bbport HDR은 흰색보다 밝은 게임 본연의 빛(태양, 등불, 불)을 표시합니다. 밝기, 최대 밝기, 톤 매퍼, '
           '색 보정, 프리셋은 게임 내 메뉴(Insert 또는 L3+R3)에서 바로 바꿀 수 있습니다.',
           'HDR 진단(셰이더 수집)',
           "게임의 셰이더를 저장하고 20초마다 한 프레임을 분석합니다(저장 폴더의 shader/dumps). 느려지므로 "
           '끝나면 끄세요.'],
}

for _language, _texts in TEXTS.items():
    assert len(_texts) == len(KEYS), (_language, len(_texts), len(KEYS))
    bbport_lang.EXTRA_TRANSLATIONS.setdefault(_language, {}).update(zip(KEYS, _texts))
