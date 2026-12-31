# HYDRA-UMC-DOCS - readme_src/repos/HYDRA_UMC_IOS_CONTROL.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""What is specific to the README of HYDRA-UMC-IOS-CONTROL."""
from __future__ import annotations

from ... import readme_kit as K
from .. import service_kit as S

P = K.P

ICON = '🍎'
COMMENT = 'iOS and iPadOS operator console for a HYDRA-UMC server, written in SwiftUI'
BADGES = [('UI', 'SwiftUI', '0D96F6'), ('Language', 'Swift', 'F05138'), ('Platform', 'iOS', '000000')]
NO_UI = False

SPEC = {
    "stack": "swift",
    "req": "5.9",
    "quick": [
        ["swift test --package-path swiftui", "runs the unit tests of the rules (a Mac)"],
        ["cd swiftui && xcodegen generate", "makes the Xcode project from project.yml"],
        ["./build.sh", "builds the app for the iPhone simulator, unsigned"],
        ["./build-test.sh", "non-mutating check (build-test.bat on Windows)"],
    ],
    "test_cmd": "swift test --package-path swiftui",
    "alt": "HYDRA-UMC-IOS-CONTROL architecture",
    "role": P(
        "**HYDRA-UMC-IOS-CONTROL** is the operator console of HYDRA-UMC for iPhone and iPad, written in SwiftUI. It finds a HYDRA-UMC-SERVER on the local network, signs in, shows and moves the robots, watches their cameras and a 3D view, and stops everything with one tap, speaking the same remote contract as the SUITE and the Android app. It is not a safety device.",
        "**HYDRA-UMC-IOS-CONTROL** es la consola de operador de HYDRA-UMC para iPhone e iPad, escrita en SwiftUI. Encuentra un HYDRA-UMC-SERVER en la red local, inicia sesión, muestra y mueve los robots, mira sus cámaras y una vista 3D, y lo detiene todo con un toque, con el mismo contrato remoto que la SUITE y la app de Android. No es un dispositivo de seguridad.",
        "**HYDRA-UMC-IOS-CONTROL** ist die Bedienkonsole von HYDRA-UMC für iPhone und iPad, geschrieben in SwiftUI. Sie findet einen HYDRA-UMC-SERVER im lokalen Netz, meldet sich an, zeigt und bewegt die Roboter, zeigt ihre Kameras und eine 3D-Ansicht und stoppt alles mit einem Tippen, über denselben Fernvertrag wie die SUITE und die Android-App. Sie ist keine Sicherheitseinrichtung.",
        "**HYDRA-UMC-IOS-CONTROL** est la console d'opérateur de HYDRA-UMC pour iPhone et iPad, écrite en SwiftUI. Elle trouve un HYDRA-UMC-SERVER sur le réseau local, se connecte, affiche et déplace les robots, montre leurs caméras et une vue 3D, et arrête tout d'un seul geste, avec le même contrat distant que la SUITE et l'application Android. Ce n'est pas un dispositif de sécurité.",
        "**HYDRA-UMC-IOS-CONTROL** è la console operatore di HYDRA-UMC per iPhone e iPad, scritta in SwiftUI. Trova un HYDRA-UMC-SERVER sulla rete locale, accede, mostra e muove i robot, ne guarda le telecamere e una vista 3D, e ferma tutto con un tocco, con lo stesso contratto remoto della SUITE e dell'app Android. Non è un dispositivo di sicurezza.",
        "**HYDRA-UMC-IOS-CONTROL** は iPhone と iPad 向けの HYDRA-UMC オペレーターコンソールで、SwiftUI で書かれています。ローカルネットワークで HYDRA-UMC-SERVER を見つけてサインインし、ロボットの表示と操作、カメラと 3D ビューの表示を行い、1 回のタップですべてを停止します。SUITE や Android アプリと同じリモート契約を使います。安全装置ではありません。",
        "**HYDRA-UMC-IOS-CONTROL** 是 HYDRA-UMC 面向 iPhone 和 iPad 的操作员控制台，使用 SwiftUI 编写。它在本地网络中找到 HYDRA-UMC-SERVER，登录后显示并移动机器人，查看摄像头和 3D 视图，一次点击即可全部停止，使用与 SUITE 和 Android 应用相同的远程协议。它不是安全装置。",
        "A **HYDRA-UMC-IOS-CONTROL** é a consola de operador do HYDRA-UMC para iPhone e iPad, escrita em SwiftUI. Encontra um HYDRA-UMC-SERVER na rede local, inicia sessão, mostra e move os robôs, vê as câmaras e uma vista 3D, e para tudo com um toque, com o mesmo contrato remoto da SUITE e da app Android. Não é um dispositivo de segurança.",
    ),
    "quick_intro": P(
        "Requires a Mac with Xcode and XcodeGen (`brew install xcodegen`). The app has not been run on a real iPhone.",
        "Requiere un Mac con Xcode y XcodeGen (`brew install xcodegen`). La app no se ha ejecutado en un iPhone real.",
        "Benötigt einen Mac mit Xcode und XcodeGen (`brew install xcodegen`). Die App lief noch nie auf einem echten iPhone.",
        "Nécessite un Mac avec Xcode et XcodeGen (`brew install xcodegen`). L'application n'a pas été lancée sur un vrai iPhone.",
        "Richiede un Mac con Xcode e XcodeGen (`brew install xcodegen`). L'app non è stata eseguita su un iPhone reale.",
        "Xcode と XcodeGen（`brew install xcodegen`）を入れた Mac が必要です。実機の iPhone ではまだ動かしていません。",
        "需要装有 Xcode 和 XcodeGen（`brew install xcodegen`）的 Mac。该应用尚未在真实 iPhone 上运行过。",
        "Requer um Mac com Xcode e XcodeGen (`brew install xcodegen`). A app não foi executada num iPhone real.",
    ),
}

DOCS_EXTRA = [
    ['docs/SOURCE_MAP.md', P('every source file of the app with a line on what it does', 'cada fichero fuente de la aplicación con una línea sobre lo que hace', 'jede Quelldatei der App mit einer Zeile dazu, was sie tut',
                             "chaque fichier source de l'application avec une ligne sur son rôle", "ogni file sorgente dell'app con una riga su cosa fa", 'アプリの各ソースファイルとその役割を 1 行で', '应用的每个源文件及其作用说明', 'cada ficheiro fonte da aplicação com uma linha sobre o que faz')],
    ['docs/PUSH_NOTIFICATIONS.md', P('what push notifications need and what is missing', 'qué necesitan las notificaciones push y qué falta', 'was Push-Mitteilungen brauchen und was noch fehlt', 'ce que demandent les notifications push et ce qui manque',
                                     'cosa richiedono le notifiche push e cosa manca', 'プッシュ通知に必要なものと未整備のもの', '推送通知需要什么以及还缺什么', 'o que as notificações push exigem e o que falta')],
]
APPEND = {'build': 'versioning'}

EXTRAS = {
    'overview': P(
        "The bottom bar has **Home** (the state of the cell, the robots and the load of the server), **Control** (jog by steps and held, speed, valves and pumps, reservation, HOME/RESET, works), **Cameras** (the live picture), **Alerts** (what the phone saw and the fault record of the server) and **More** (account, administration, assistant, 3D view, help). The global **STOP** is drawn above every screen.",
        "La barra inferior tiene **Inicio** (el estado de la célula, los robots y la carga del servidor), **Control** (movimiento por pasos y mantenido, velocidad, válvulas y bombas, reserva, HOME/RESET, trabajos), **Cámaras** (la imagen en directo), **Avisos** (lo que vio el teléfono y el registro de fallos del servidor) y **Más** (cuenta, administración, asistente, vista 3D, ayuda). El **PARO** global se dibuja por encima de todas las pantallas.",
        "Die untere Leiste hat **Start** (Zustand der Zelle, Roboter, Last des Servers), **Steuerung** (Tippbetrieb in Schritten und gehalten, Geschwindigkeit, Ventile und Pumpen, Reservierung, HOME/RESET, Arbeiten), **Kameras** (Live-Bild), **Meldungen** (was das Telefon sah und das Fehlerprotokoll des Servers) und **Mehr** (Konto, Verwaltung, Assistent, 3D-Ansicht, Hilfe). Der globale **STOPP** liegt über jedem Bildschirm.",
        "La barre du bas propose **Accueil** (état de la cellule, robots, charge du serveur), **Contrôle** (déplacement par pas et maintenu, vitesse, vannes et pompes, réservation, HOME/RESET, travaux), **Caméras** (image en direct), **Alertes** (ce que le téléphone a vu et le journal des défauts du serveur) et **Plus** (compte, administration, assistant, vue 3D, aide). L'**ARRÊT** global s'affiche au-dessus de chaque écran.",
        "La barra in basso ha **Home** (stato della cella, robot, carico del server), **Controllo** (movimento a passi e mantenuto, velocità, valvole e pompe, prenotazione, HOME/RESET, lavori), **Telecamere** (immagine dal vivo), **Avvisi** (cosa ha visto il telefono e il registro dei guasti del server) e **Altro** (account, amministrazione, assistente, vista 3D, aiuto). Lo **STOP** globale è disegnato sopra ogni schermata.",
        "下部のバーには **ホーム**（セルの状態、ロボット、サーバー負荷）、**操作**（ステップ送りと長押し送り、速度、バルブとポンプ、予約、HOME/RESET、ワーク）、**カメラ**（ライブ映像）、**通知**（端末が検知した内容とサーバーの故障記録）、**その他**（アカウント、管理、アシスタント、3D ビュー、ヘルプ）があります。全体 **STOP** はどの画面でも最前面に表示されます。",
        "底部栏包括 **主页**（单元状态、机器人、服务器负载）、**控制**（步进与按住点动、速度、阀门和泵、预约、HOME/RESET、作业）、**摄像头**（实时画面）、**提醒**（手机观察到的情况和服务器故障记录）和 **更多**（账户、管理、助手、3D 视图、帮助）。全局 **停止** 按钮显示在所有界面之上。",
        "A barra inferior tem **Início** (o estado da célula, os robôs e a carga do servidor), **Controlo** (movimento por passos e mantido, velocidade, válvulas e bombas, reserva, HOME/RESET, trabalhos), **Câmaras** (a imagem em direto), **Alertas** (o que o telemóvel viu e o registo de falhas do servidor) e **Mais** (conta, administração, assistente, vista 3D, ajuda). O **STOP** global é desenhado por cima de todos os ecrãs.",
    ),
    'security': {'rows': [
        [P('A session stolen from the phone', 'Una sesión robada del teléfono', 'Eine vom Telefon gestohlene Sitzung', 'Une session volée sur le téléphone', 'Una sessione rubata dal telefono', '端末からのセッション盗難', '手机上的会话被窃取', 'Uma sessão roubada do telemóvel'),
         P('The session is kept in the Keychain only when "Remember me" is ticked; the password is never stored', 'La sesión solo se guarda en el llavero si se marca "Recordarme"; la contraseña nunca se guarda',
           'Die Sitzung liegt nur im Schlüsselbund, wenn "Angemeldet bleiben" gesetzt ist; das Passwort wird nie gespeichert', 'La session n\'est gardée dans le trousseau que si « Se souvenir de moi » est coché ; le mot de passe n\'est jamais enregistré',
           'La sessione resta nel portachiavi solo con "Ricordami"; la password non viene mai salvata', '「ログイン状態を保持」を選んだ場合のみセッションをキーチェーンに保存。パスワードは保存しません', '仅在勾选“记住我”时将会话存入钥匙串；从不保存密码', 'A sessão só fica no porta-chaves com "Lembrar-me"; a palavra-passe nunca é guardada'),
         '`Storage.swift`'],
        [P('A server that is not yours', 'Un servidor que no es el tuyo', 'Ein fremder Server', 'Un serveur qui n\'est pas le vôtre', 'Un server che non è il tuo', '偽のサーバー', '冒充的服务器', 'Um servidor que não é o seu'),
         P('HTTPS first, plain HTTP only when allowed, and certificate fingerprints kept per server', 'HTTPS primero, HTTP sin cifrar solo si se permite, y huellas de certificado por servidor', 'Zuerst HTTPS, reines HTTP nur mit Erlaubnis, Zertifikat-Fingerabdrücke je Server',
           'HTTPS d\'abord, HTTP simple seulement si autorisé, et empreintes de certificat par serveur', 'Prima HTTPS, HTTP semplice solo se consentito, e impronte dei certificati per server', 'まず HTTPS、平文 HTTP は許可時のみ、サーバーごとに証明書フィンガープリントを保持', '优先 HTTPS，仅在允许时使用明文 HTTP，并按服务器保存证书指纹', 'Primeiro HTTPS, HTTP simples só se permitido, e impressões de certificado por servidor'),
         '`Tls.swift`'],
        [P('A stop that does not arrive', 'Un paro que no llega', 'Ein Stopp, der nicht ankommt', 'Un arrêt qui n\'arrive pas', 'Uno stop che non arriva', '停止が届かない', '停止指令未送达', 'Uma paragem que não chega'),
         P('One tap with no confirmation, never disabled; while nothing answered the app says the STOP is not confirmed', 'Un toque sin confirmación, nunca desactivado; mientras nadie responde, la app dice que el paro no está confirmado',
           'Ein Tippen ohne Rückfrage, nie deaktiviert; solange nichts antwortet, meldet die App den Stopp als unbestätigt', 'Un seul geste sans confirmation, jamais désactivé ; tant que rien ne répond, l\'application dit que l\'arrêt n\'est pas confirmé',
           'Un tocco senza conferma, mai disattivato; finché nessuno risponde l\'app dice che lo stop non è confermato', '確認なしの 1 タップで無効化されません。応答がない間は「STOP 未確認」と表示します', '一次点击无需确认且从不禁用；未收到应答时应用提示停止未确认', 'Um toque sem confirmação, nunca desativado; enquanto nada responde, a app diz que a paragem não está confirmada'),
         '`Stop.swift`'],
    ], 'never': P("**What it never does:** replace a physical emergency stop. The STOP is the server's software stop.", "**Lo que nunca hace:** sustituir a una parada de emergencia física. El PARO es el paro por software del servidor.",
                  "**Was sie nie tut:** einen physischen Not-Aus ersetzen. Der STOPP ist der Software-Stopp des Servers.", "**Ce qu'elle ne fait jamais :** remplacer un arrêt d'urgence physique. L'ARRÊT est l'arrêt logiciel du serveur.",
                  "**Cosa non fa mai:** sostituire un arresto di emergenza fisico. Lo STOP è l'arresto software del server.", "**決してしないこと：** 物理的な非常停止の代わりにはなりません。STOP はサーバーのソフトウェア停止です。", "**它绝不做的事：** 取代物理急停。该停止按钮是服务器的软件停止。", "**O que nunca faz:** substituir uma paragem de emergência física. O STOP é a paragem por software do servidor.")},
    'troubleshooting': [
        [P('The search finds no server', 'La búsqueda no encuentra servidores', 'Die Suche findet keinen Server', 'La recherche ne trouve aucun serveur', 'La ricerca non trova server', '検索でサーバーが見つからない', '搜索不到服务器', 'A procura não encontra servidores'),
         P('The phone is on another network, or the local network permission was refused', 'El teléfono está en otra red o se denegó el permiso de red local', 'Das Telefon ist in einem anderen Netz oder der Zugriff aufs lokale Netz wurde abgelehnt', 'Le téléphone est sur un autre réseau ou l\'accès au réseau local a été refusé',
           'Il telefono è su un\'altra rete o il permesso di rete locale è stato negato', '端末が別のネットワークにあるか、ローカルネットワークの許可が拒否されています', '手机在其他网络，或拒绝了本地网络权限', 'O telemóvel está noutra rede ou a permissão de rede local foi recusada'),
         P('Join the same Wi-Fi, allow it in the settings of iOS, or type the address by hand', 'Conéctate a la misma wifi, permítelo en los ajustes de iOS o escribe la dirección a mano', 'Dasselbe WLAN nutzen, in den iOS-Einstellungen erlauben oder die Adresse eintippen', 'Rejoignez le même Wi-Fi, autorisez-le dans les réglages iOS ou saisissez l\'adresse',
           'Usa lo stesso Wi-Fi, consentilo nelle impostazioni iOS o scrivi l\'indirizzo', '同じ Wi-Fi に接続し、iOS の設定で許可するか、アドレスを手入力してください', '连接同一 Wi-Fi，在 iOS 设置中允许，或手动输入地址', 'Ligue-se à mesma rede Wi-Fi, permita-o nas definições do iOS ou escreva o endereço')],
        [P('"STOP not confirmed"', '"PARO no confirmado"', '„STOPP nicht bestätigt“', '« ARRÊT non confirmé »', '"STOP non confermato"', '「STOP 未確認」', '“停止未确认”', '"STOP não confirmado"'),
         P('Nothing answered the global STOP', 'Nada respondió al paro global', 'Nichts hat auf den globalen Stopp geantwortet', 'Rien n\'a répondu à l\'arrêt global', 'Nessuna risposta allo stop globale', '全体停止に応答がありません', '全局停止未收到任何应答', 'Nada respondeu à paragem global'),
         P('Press it again; if it stays, use the physical emergency stop', 'Púlsalo otra vez; si sigue, usa la parada de emergencia física', 'Erneut drücken; bleibt es, den physischen Not-Aus benutzen', 'Appuyez de nouveau ; si cela persiste, utilisez l\'arrêt d\'urgence physique',
           'Premilo di nuovo; se resta, usa l\'arresto di emergenza fisico', 'もう一度押し、解消しなければ物理的な非常停止を使ってください', '再按一次；若仍如此，请使用物理急停', 'Carregue novamente; se continuar, use a paragem de emergência física')],
    ],
    'roadmap': P(
        "The app has run in unit tests and on an iPhone simulator only: no real iPhone or iPad. The earlier app had things this one does not have yet: the Live Activity and the Apple Watch companion (their sources are in `swiftui/Extensions`, built by no target) and the Siri shortcut of the global stop.",
        "La app solo ha funcionado en pruebas unitarias y en un simulador de iPhone: nunca en un iPhone o iPad real. La app anterior tenía cosas que esta aún no tiene: la Live Activity y la app del Apple Watch (sus fuentes están en `swiftui/Extensions`, sin ningún destino que las compile) y el atajo de Siri del paro global.",
        "Die App lief nur in Unit-Tests und in einem iPhone-Simulator, nie auf einem echten iPhone oder iPad. Die frühere App hatte Dinge, die diese noch nicht hat: die Live Activity und die Apple-Watch-App (Quellen in `swiftui/Extensions`, von keinem Ziel gebaut) und den Siri-Kurzbefehl für den globalen Stopp.",
        "L'application n'a tourné qu'en tests unitaires et sur un simulateur d'iPhone, jamais sur un vrai iPhone ou iPad. L'ancienne application avait des fonctions qui manquent encore : la Live Activity et l'app Apple Watch (sources dans `swiftui/Extensions`, compilées par aucune cible) et le raccourci Siri de l'arrêt global.",
        "L'app ha funzionato solo nei test unitari e in un simulatore di iPhone, mai su un iPhone o iPad reale. L'app precedente aveva cose che questa non ha ancora: la Live Activity e l'app per Apple Watch (sorgenti in `swiftui/Extensions`, non compilate da nessun target) e il comando Siri dello stop globale.",
        "このアプリは単体テストと iPhone シミュレーターでのみ動作しており、実機の iPhone や iPad では未確認です。以前のアプリにあって未実装のもの：ライブアクティビティと Apple Watch アプリ（ソースは `swiftui/Extensions` にあり、どのターゲットもビルドしません）、全体停止の Siri ショートカット。",
        "该应用仅在单元测试和 iPhone 模拟器上运行过，从未在真实 iPhone 或 iPad 上运行。旧应用中的一些功能本应用尚未具备：实时活动和 Apple Watch 应用（源码在 `swiftui/Extensions`，没有任何目标构建它们），以及全局停止的 Siri 快捷指令。",
        "A app só funcionou em testes unitários e num simulador de iPhone, nunca num iPhone ou iPad real. A app anterior tinha coisas que esta ainda não tem: a Live Activity e a app do Apple Watch (as fontes estão em `swiftui/Extensions`, sem nenhum destino que as compile) e o atalho Siri da paragem global.",
    ),
    'interfaces': {'head': 'topic', 'rows': [
        ['`POST /api/login`, `/api/logout`, `/api/refresh`', P('sign in, sign out and renew the session', 'iniciar sesión, cerrarla y renovarla', 'anmelden, abmelden und Sitzung erneuern', 'se connecter, se déconnecter et renouveler la session', 'accedere, uscire e rinnovare la sessione', 'サインイン、サインアウト、セッション更新', '登录、登出和续期会话', 'iniciar sessão, terminar e renovar')],
        ['`GET /api/hydra-info`', P('tells a real server apart while searching', 'distingue un servidor real al buscar', 'erkennt bei der Suche einen echten Server', 'reconnaît un vrai serveur pendant la recherche', 'riconosce un server vero durante la ricerca', '検索時に本物のサーバーを判別', '搜索时识别真实服务器', 'reconhece um servidor verdadeiro na procura')],
        ['`POST /api/robot/{id}/command`, `/claim`, `/release`', P('one small command for one robot, and its reservation', 'una orden pequeña para un robot y su reserva', 'ein kleiner Befehl für einen Roboter und seine Reservierung', 'une petite commande pour un robot et sa réservation', 'un piccolo comando per un robot e la sua prenotazione', '1 台への個別コマンドと予約', '针对单台机器人的指令及其预约', 'um pequeno comando para um robô e a sua reserva')],
        ['`POST /api/stop-all`', P('the global STOP', 'el PARO global', 'der globale STOPP', "l'ARRÊT global", 'lo STOP globale', '全体 STOP', '全局停止', 'o STOP global')],
        ['`POST /api/stop-all/release`', P('lets the robots move again after a global STOP (administrators)', 'libera el PARO global para que los robots vuelvan a moverse (administradores)', 'hebt den globalen STOPP auf, damit sich die Roboter wieder bewegen (Administratoren)', "lève l'ARRÊT global pour que les robots puissent bouger (administrateurs)", 'rilascia lo STOP globale perché i robot tornino a muoversi (amministratori)', '全体 STOP を解除してロボットを再び動かせるようにする(管理者)', '解除全局停止,使机器人可再次移动(管理员)', 'liberta o STOP global para os robôs voltarem a mover-se (administradores)')],
        ['WebSocket `/ws`, Bonjour `_hydra._tcp`', P('live state changes and finding the server', 'cambios de estado en directo y localización del servidor', 'Live-Zustand und Auffinden des Servers', "état en direct et découverte du serveur", 'stato dal vivo e ricerca del server', '状態のライブ更新とサーバー探索', '实时状态与服务器发现', 'estado em direto e descoberta do servidor')],
    ]},
}


def EXTRA(lg):
    out = {}
    sec = EXTRAS["security"]
    out["security"] = K.table(lg, "threat", sec["rows"]) + "\n\n" + K.pick(sec["never"], lg)
    out["troubleshooting"] = K.table(lg, "trouble", EXTRAS["troubleshooting"])
    out["overview"] = K.pick(EXTRAS["overview"], lg)
    out["roadmap"] = K.pick(EXTRAS["roadmap"], lg)
    out["interfaces"] = K.table(lg, EXTRAS["interfaces"]["head"], EXTRAS["interfaces"]["rows"])
    return out


def DOCS(lg, ctx):
    return [f"[{path}]({path}) - {text[lg]}" for path, text in DOCS_EXTRA] + S.docs_items(lg, ctx)


def BODY(lg, ctx):
    body = S.make_body(lg, ctx, SPEC)
    for key, src in APPEND.items():
        if ctx.has(lg, src):
            body[key] = body[key] + "\n\n" + ctx.v(lg, src)
    if ctx.has(lg, "features"):
        body["features"] = ctx.v(lg, "features")
    body.update(EXTRA(lg))
    return body
