# HYDRA-UMC-DOCS - readme_src/repos/HYDRA_UMC.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""What is specific to the README of HYDRA-UMC."""
from __future__ import annotations

from .. import service_kit as S

ICON = '🚀'
COMMENT = 'Universal Machines Controller: board design, bootloaders and the SPI bridge'
BADGES = [('Hardware', 'CERN%20OHL--S', 'orange'), ('Language', 'C11', '00599C'), ('Platform', 'STM32H757', '003551')]
NO_UI = True

SPEC = {
    "stack": "firmware",
    "req": "",
    "quick": [
        [
            "python3 tools/build_firmware.py",
            "builds every MCU target and runs the host tests (step 1b)"
        ],
        [
            "python3 tools/build_firmware.py g474",
            "only the Robot Controller Board; h745 builds only the Kinematic Brain"
        ],
        [
            "python tools/verify_firmware_inventory.py",
            "read-only check of the committed six-component firmware inventory"
        ],
        [
            "python -m unittest discover -s tests -p 'test_*.py'",
            "the Python tests of the firmware sources, the image header and the CAN identifiers"
        ]
    ],
    "test_cmd": "python -m unittest discover -s tests -p 'test_*.py'",
    "alt": "HYDRA-UMC architecture",
    "role": {
        "en": "**HYDRA-UMC** is the design of the Universal Machines Controller: an NVIDIA Jetson Orin NX 16 GB host, an STM32H757 dual-core real-time controller that is the SPI master towards the Jetson, and up to eight Robot Controller Boards on one CAN bus, meant to run robot cells and micro-factories. The Raspberry Pi Compute Module 5 stays as the pilot development bench. What exists today is the three bootloaders (signed images, anti-rollback), the communication applications of the brain core and of the G474, and the SPI bridge written for the Compute Module 5 bench, where the board is still the SPI slave; the master role towards the Jetson, the new peripherals of the H757 and every validation on real hardware are still to be done, and no board has been built.",
        "es": "**HYDRA-UMC** es el diseño del Universal Machines Controller: un host NVIDIA Jetson Orin NX de 16 GB, un controlador de tiempo real STM32H757 de doble núcleo que es el maestro SPI hacia el Jetson y hasta ocho Robot Controller Boards en un solo bus CAN, pensado para manejar celdas de robots y microfábricas. La Raspberry Pi Compute Module 5 queda como banco piloto de desarrollo. Lo que existe hoy son los tres cargadores de arranque (imágenes firmadas, antirretroceso), las aplicaciones de comunicación del núcleo del cerebro y de la G474 y el puente SPI escrito para el banco con la Compute Module 5, donde la placa sigue siendo esclava SPI; el papel de maestro hacia el Jetson, los periféricos nuevos del H757 y toda validación en hardware real siguen por hacer, y no se ha construido ninguna placa.",
        "de": "**HYDRA-UMC** ist der Entwurf des Universal Machines Controller: ein NVIDIA-Jetson-Orin-NX-Host mit 16 GB, ein Dual-Core-Echtzeitcontroller STM32H757, der SPI-Master gegenüber dem Jetson ist, und bis zu acht Robot Controller Boards an einem CAN-Bus, gedacht für Roboterzellen und Mikrofabriken. Das Raspberry Pi Compute Module 5 bleibt als Pilot-Entwicklungsprüfstand. Heute gibt es die drei Bootloader (signierte Images, Anti-Rollback), die Kommunikationsanwendungen des Gehirn-Kerns und des G474 sowie die SPI-Brücke, die für den Prüfstand mit dem Compute Module 5 geschrieben wurde, an dem die Platine noch SPI-Slave ist; die Master-Rolle gegenüber dem Jetson, die neuen Peripheriegeräte des H757 und jede Validierung auf echter Hardware stehen noch aus, und keine Platine wurde gebaut.",
        "fr": "**HYDRA-UMC** est la conception de l'Universal Machines Controller : un hôte NVIDIA Jetson Orin NX de 16 Go, un contrôleur temps réel STM32H757 double cœur qui est le maître SPI vis-à-vis du Jetson, et jusqu'à huit Robot Controller Boards sur un seul bus CAN, destiné à piloter des cellules robotiques et des micro-usines. Le Raspberry Pi Compute Module 5 reste le banc pilote de développement. Ce qui existe aujourd'hui, ce sont les trois chargeurs d'amorçage (images signées, anti-retour en arrière), les applications de communication du cœur du cerveau et du G474 et le pont SPI écrit pour le banc avec le Compute Module 5, où la carte est encore esclave SPI ; le rôle de maître vis-à-vis du Jetson, les nouveaux périphériques du H757 et toute validation sur du matériel réel restent à faire, et aucune carte n'a été construite.",
        "it": "**HYDRA-UMC** è il progetto dell'Universal Machines Controller: un host NVIDIA Jetson Orin NX da 16 GB, un controllore real-time STM32H757 dual-core che è il master SPI verso il Jetson, e fino a otto Robot Controller Board su un unico bus CAN, pensato per gestire celle robotiche e micro-fabbriche. Il Raspberry Pi Compute Module 5 resta il banco pilota di sviluppo. Oggi esistono i tre bootloader (immagini firmate, anti-rollback), le applicazioni di comunicazione del nucleo del cervello e del G474 e il bridge SPI scritto per il banco con il Compute Module 5, dove la scheda è ancora slave SPI; il ruolo di master verso il Jetson, le nuove periferiche dell'H757 e ogni validazione su hardware reale sono ancora da fare, e nessuna scheda è stata costruita.",
        "ja": "**HYDRA-UMC** は Universal Machines Controller の設計です。16 GB の NVIDIA Jetson Orin NX ホスト、Jetson に対して SPI マスターとなるデュアルコアのリアルタイムコントローラー STM32H757、1 本の CAN バス上の最大 8 枚の Robot Controller Board で、ロボットセルやマイクロファクトリーを動かすことを目指しています。Raspberry Pi Compute Module 5 はパイロット開発用の試験台として残ります。現時点で存在するのは、3 つのブートローダー（署名付きイメージ、ロールバック防止）、ブレインのコアと G474 の通信アプリケーション、そして Compute Module 5 の試験台向けに書かれた SPI ブリッジ（そこでは基板はまだ SPI スレーブ）だけです。Jetson に対するマスターの役割、H757 の新しい周辺機器、実機でのあらゆる検証はこれからで、基板はまだ作られていません。",
        "zh": "**HYDRA-UMC** 是 Universal Machines Controller 的设计：一台 16 GB 的 NVIDIA Jetson Orin NX 主机、一个相对 Jetson 充当 SPI 主设备的双核实时控制器 STM32H757，以及同一 CAN 总线上最多八块 Robot Controller Board，用来运行机器人单元和微型工厂。Raspberry Pi Compute Module 5 保留为试点开发试验台。目前已有的是三个引导程序（签名镜像、防回滚）、大脑核心和 G474 的通信应用，以及为 Compute Module 5 试验台编写的 SPI 桥（在那里主板仍是 SPI 从设备）；相对 Jetson 的主设备角色、H757 的新外设以及所有真实硬件上的验证都还有待完成，尚未制造任何电路板。",
        "pt": "O **HYDRA-UMC** é o desenho do Universal Machines Controller: um anfitrião NVIDIA Jetson Orin NX de 16 GB, um controlador de tempo real STM32H757 de dois núcleos que é o mestre SPI perante o Jetson, e até oito Robot Controller Boards num só bus CAN, pensado para gerir células de robôs e microfábricas. O Raspberry Pi Compute Module 5 fica como banco piloto de desenvolvimento. O que existe hoje são os três carregadores de arranque (imagens assinadas, anti-retrocesso), as aplicações de comunicação do núcleo do cérebro e do G474 e a ponte SPI escrita para o banco com o Compute Module 5, onde a placa continua a ser escrava SPI; o papel de mestre perante o Jetson, os periféricos novos do H757 e toda a validação em hardware real ainda estão por fazer, e nenhuma placa foi construída."
    },
    "test_note": {
        "en": " That number counts the host tests, with simulated hardware, of the firmware sources, the signed image header and the CAN identifiers together with those of the CM5 SPI bridge (the SPI bridge ones run apart, with `PYTHONPATH=src/cm5_host/spi_bridge:src/cm5_host/spi_bridge/tests` and `-s src/cm5_host/spi_bridge/tests`). The C logic of the bootloaders and of the relay is checked by further programs compiled with a plain host C compiler, in step 1b of `tools/build_firmware.py`. None of them needs a board.",
        "es": " Ese número suma las pruebas de las fuentes del firmware, la cabecera de imagen firmada y los identificadores CAN y las del puente SPI de la CM5 (las del puente SPI se ejecutan aparte, con `PYTHONPATH=src/cm5_host/spi_bridge:src/cm5_host/spi_bridge/tests` y `-s src/cm5_host/spi_bridge/tests`). La lógica en C de los cargadores de arranque y del relé la comprueban otros programas compilados con un compilador de C normal del anfitrión, en el paso 1b de `tools/build_firmware.py`. Ninguna necesita una placa.",
        "de": " Diese Zahl zählt die Tests der Firmware-Quellen, des signierten Image-Headers und der CAN-Kennungen zusammen mit denen der SPI-Brücke der CM5 (die der SPI-Brücke laufen getrennt, mit `PYTHONPATH=src/cm5_host/spi_bridge:src/cm5_host/spi_bridge/tests` und `-s src/cm5_host/spi_bridge/tests`). Die C-Logik der Bootloader und des Relays prüfen weitere Programme, mit einem gewöhnlichen Host-C-Compiler im Schritt 1b von `tools/build_firmware.py` gebaut. Keiner braucht eine Platine.",
        "fr": " Ce nombre réunit les tests des sources du firmware, de l'en-tête d'image signé et des identifiants CAN et ceux du pont SPI de la CM5 (ceux du pont SPI se lancent à part, avec `PYTHONPATH=src/cm5_host/spi_bridge:src/cm5_host/spi_bridge/tests` et `-s src/cm5_host/spi_bridge/tests`). La logique C des chargeurs d'amorçage et du relais est vérifiée par d'autres programmes compilés avec un compilateur C ordinaire de l'hôte, à l'étape 1b de `tools/build_firmware.py`. Aucun n'a besoin d'une carte.",
        "it": " Quel numero somma i test dei sorgenti del firmware, dell'intestazione immagine firmata e degli identificatori CAN e quelli del bridge SPI della CM5 (quelli del bridge SPI si eseguono a parte, con `PYTHONPATH=src/cm5_host/spi_bridge:src/cm5_host/spi_bridge/tests` e `-s src/cm5_host/spi_bridge/tests`). La logica C dei bootloader e del relay è verificata da altri programmi compilati con un normale compilatore C host, nel passo 1b di `tools/build_firmware.py`. Nessuno richiede una scheda.",
        "ja": " この件数は、ファームウェアのソース、署名付きイメージヘッダー、CAN 識別子のテストと、CM5 の SPI ブリッジのテストを合わせたものです（SPI ブリッジ側は別に `PYTHONPATH=src/cm5_host/spi_bridge:src/cm5_host/spi_bridge/tests` と `-s src/cm5_host/spi_bridge/tests` で実行します）。ブートローダーとリレーの C ロジックは、`tools/build_firmware.py` のステップ 1b で通常のホスト C コンパイラーでビルドする別のプログラム群がさらに検査します。どれも基板を必要としません。",
        "zh": " 该数字包括固件源码、签名镜像头和 CAN 标识符的测试以及 CM5 SPI 桥的测试（SPI 桥的测试单独用 `PYTHONPATH=src/cm5_host/spi_bridge:src/cm5_host/spi_bridge/tests` 和 `-s src/cm5_host/spi_bridge/tests` 运行）。引导程序和中继的 C 逻辑还由另外一些程序检查，它们在 `tools/build_firmware.py` 的 1b 步骤中用普通的主机 C 编译器编译。它们都不需要电路板。",
        "pt": " Esse número junta os testes das fontes do firmware, do cabeçalho de imagem assinado e dos identificadores CAN e os da ponte SPI da CM5 (os da ponte SPI correm à parte, com `PYTHONPATH=src/cm5_host/spi_bridge:src/cm5_host/spi_bridge/tests` e `-s src/cm5_host/spi_bridge/tests`). A lógica em C dos carregadores de arranque e do relé é verificada por outros programas compilados com um compilador de C normal do anfitrião, no passo 1b de `tools/build_firmware.py`. Nenhum precisa de uma placa."
    },
    "quick_intro": {
        "en": "Building the firmware needs the Arm GNU Toolchain (`arm-none-eabi-gcc` 10.3 or newer), `git` and `python`; the host tests need only a plain C compiler and Python. The same script runs on Linux, macOS and Windows.",
        "es": "Compilar el firmware requiere la cadena de herramientas Arm GNU (`arm-none-eabi-gcc` 10.3 o superior), `git` y `python`; las pruebas de host solo necesitan un compilador de C normal y Python. El mismo script funciona en Linux, macOS y Windows.",
        "de": "Das Bauen der Firmware braucht die Arm-GNU-Toolchain (`arm-none-eabi-gcc` 10.3 oder neuer), `git` und `python`; die Host-Tests brauchen nur einen gewöhnlichen C-Compiler und Python. Dasselbe Skript läuft unter Linux, macOS und Windows.",
        "fr": "Compiler le firmware demande la chaîne d'outils Arm GNU (`arm-none-eabi-gcc` 10.3 ou plus récent), `git` et `python` ; les tests hôte n'ont besoin que d'un compilateur C ordinaire et de Python. Le même script fonctionne sous Linux, macOS et Windows.",
        "it": "Compilare il firmware richiede la toolchain Arm GNU (`arm-none-eabi-gcc` 10.3 o successivo), `git` e `python`; i test host richiedono solo un normale compilatore C e Python. Lo stesso script funziona su Linux, macOS e Windows.",
        "ja": "ファームウェアのビルドには Arm GNU ツールチェーン（`arm-none-eabi-gcc` 10.3 以降）、`git`、`python` が必要です。ホストテストに必要なのは通常の C コンパイラーと Python だけです。同じスクリプトが Linux、macOS、Windows で動作します。",
        "zh": "构建固件需要 Arm GNU 工具链（`arm-none-eabi-gcc` 10.3 或更高版本）、`git` 和 `python`；主机测试只需要普通的 C 编译器和 Python。同一个脚本可在 Linux、macOS 和 Windows 上运行。",
        "pt": "Compilar o firmware exige a cadeia de ferramentas Arm GNU (`arm-none-eabi-gcc` 10.3 ou superior), `git` e `python`; os testes de anfitrião só precisam de um compilador de C normal e de Python. O mesmo script funciona em Linux, macOS e Windows."
    }
}


DOCS_EXTRA = [['docs/SOURCE_MAP.md', {'en': 'every file of the repository with a line on what it does', 'es': 'cada fichero del repositorio con una línea sobre lo que hace', 'de': 'jede Datei des Repositorys mit einer Zeile dazu, was sie tut', 'fr': 'chaque fichier du dépôt avec une ligne sur son rôle', 'it': 'ogni file del repository con una riga su ciò che fa', 'ja': 'リポジトリのすべてのファイルと、その役割を示す 1 行', 'zh': '仓库的每个文件及一行说明', 'pt': 'cada ficheiro do repositório com uma linha sobre o que faz'}], ['docs/HARDWARE_SPECIFICATION.md', {'en': 'the specification of the design: eleven subsystems, from the host computer to the tool head (one file per language)', 'es': 'la especificación del diseño: once subsistemas, del ordenador anfitrión a la cabeza de herramienta (un fichero por idioma)', 'de': 'die Spezifikation des Entwurfs: elf Subsysteme, vom Host-Rechner bis zum Werkzeugkopf (eine Datei je Sprache)', 'fr': "la spécification de la conception : onze sous-systèmes, de l'ordinateur hôte à la tête d'outil (un fichier par langue)", 'it': 'la specifica del progetto: undici sottosistemi, dal computer host alla testa utensile (un file per lingua)', 'ja': '設計の仕様：ホストコンピューターからツールヘッドまでの 11 のサブシステム（言語ごとに 1 ファイル）', 'zh': '设计规格：从主机到工具头共十一个子系统（每种语言一个文件）', 'pt': 'a especificação do desenho: onze subsistemas, do computador anfitrião à cabeça de ferramenta (um ficheiro por idioma)'}], ['docs/DSI_EN_H757.md', {'en': 'the display on the STM32H757: the interface that keeps showing the state and stopping the machine when the Jetson does not answer, its modes, safety rules and phases', 'es': 'la pantalla en el STM32H757: la interfaz que sigue mostrando el estado y parando la máquina cuando el Jetson no responde, sus modos, reglas de seguridad y fases', 'de': 'das Display am STM32H757: die Oberfläche, die den Zustand weiter anzeigt und die Maschine stoppt, wenn der Jetson nicht antwortet, mit Modi, Sicherheitsregeln und Phasen', 'fr': "l'écran sur le STM32H757 : l'interface qui continue d'afficher l'état et d'arrêter la machine quand le Jetson ne répond pas, ses modes, règles de sécurité et phases", 'it': "il display sullo STM32H757: l'interfaccia che continua a mostrare lo stato e a fermare la macchina quando il Jetson non risponde, i suoi modi, le regole di sicurezza e le fasi", 'ja': 'STM32H757 に接続したディスプレイ：Jetson が応答しなくても状態表示と機械の停止を続けるインターフェース、そのモード、安全規則、段階', 'zh': 'STM32H757 上的显示屏：Jetson 无响应时仍能显示状态并停止机器的界面，及其模式、安全规则和阶段', 'pt': 'o ecrã no STM32H757: a interface que continua a mostrar o estado e a parar a máquina quando o Jetson não responde, os seus modos, regras de segurança e fases'}], ['docs/UI_STACK_H757.md', {'en': 'the choice of the library that draws the interface, with the flash, RAM and SDRAM budget against the memory map of the H757', 'es': 'la elección de la biblioteca que dibuja la interfaz, con el presupuesto de flash, RAM y SDRAM frente al mapa de memoria del H757', 'de': 'die Wahl der Bibliothek, die die Oberfläche zeichnet, mit dem Flash-, RAM- und SDRAM-Budget gegen die Speicherkarte des H757', 'fr': "le choix de la bibliothèque qui dessine l'interface, avec le budget de flash, de RAM et de SDRAM face à la carte mémoire du H757", 'it': "la scelta della libreria che disegna l'interfaccia, con il budget di flash, RAM e SDRAM rispetto alla mappa di memoria dell'H757", 'ja': 'インターフェースを描画するライブラリの選定と、H757 のメモリマップに対するフラッシュ・RAM・SDRAM の予算', 'zh': '绘制界面的库的选择，以及对照 H757 内存映射的闪存、RAM 和 SDRAM 预算', 'pt': 'a escolha da biblioteca que desenha a interface, com o orçamento de flash, RAM e SDRAM face ao mapa de memória do H757'}]]
APPEND = {'quickstart': 'quick_extra'}


from ... import readme_kit as K

EXTRAS = {'build_extra': {'en': 'All six firmware components (three bootloaders and three applications, one pair per chip or core) have their own version. Building never changes '
                       'it: `tools/build_firmware.py` and `.bat` only report it. Raising versions is the explicit `python bump_firmware_versions.py` (`--list` shows '
                       'them), and `python show_component_version.py` prints the version a component has. The version of the repository itself is the one of the G474 '
                       'application: `python tools/hydra_project_tool.py bump` raises it (the manifest follows) like in every other repository.',
                 'es': 'Los seis componentes del firmware (tres cargadores de arranque y tres aplicaciones, un par por chip o núcleo) tienen cada uno su versión. '
                       'Compilar nunca la cambia: `tools/build_firmware.py` y `.bat` solo la informan. Subir versiones es el comando explícito `python '
                       'bump_firmware_versions.py` (`--list` las muestra), y `python show_component_version.py` imprime la versión de un componente. La versión del '
                       'propio repositorio es la de la aplicación de la G474: `python tools/hydra_project_tool.py bump` la sube (el manifiesto la sigue) como en '
                       'cualquier otro repositorio.',
                 'de': 'Alle sechs Firmware-Komponenten (drei Bootloader und drei Anwendungen, ein Paar je Chip oder Kern) haben ihre eigene Version. Das Bauen ändert '
                       'sie nie: `tools/build_firmware.py` und `.bat` melden sie nur. Versionen erhöht der ausdrückliche Befehl `python bump_firmware_versions.py` '
                       '(`--list` zeigt sie), und `python show_component_version.py` gibt die Version einer Komponente aus. Die Version des Repositorys selbst ist die '
                       'der G474-Anwendung: `python tools/hydra_project_tool.py bump` erhöht sie (das Manifest folgt) wie in jedem anderen Repository.',
                 'fr': "Les six composants du firmware (trois chargeurs d'amorçage et trois applications, une paire par puce ou cœur) ont chacun leur version. Compiler "
                       'ne la change jamais : `tools/build_firmware.py` et `.bat` ne font que la signaler. Monter les versions est la commande explicite `python '
                       "bump_firmware_versions.py` (`--list` les montre), et `python show_component_version.py` affiche la version d'un composant. La version du dépôt "
                       "lui-même est celle de l'application G474 : `python tools/hydra_project_tool.py bump` la monte (le manifeste suit) comme dans tout autre dépôt.",
                 'it': 'Tutti e sei i componenti del firmware (tre bootloader e tre applicazioni, una coppia per chip o core) hanno la propria versione. Compilare non '
                       'la cambia mai: `tools/build_firmware.py` e `.bat` si limitano a riportarla. Alzare le versioni è il comando esplicito `python '
                       'bump_firmware_versions.py` (`--list` le mostra), e `python show_component_version.py` stampa la versione di un componente. La versione del '
                       "repository stesso è quella dell'applicazione G474: `python tools/hydra_project_tool.py bump` la alza (il manifesto la segue) come in ogni altro "
                       'repository.',
                 'ja': '6 つのファームウェアコンポーネント（チップまたはコアごとにブートローダーとアプリケーションの組）にはそれぞれ独自のバージョンがあります。ビルドでは変わらず、`tools/build_firmware.py` と `.bat` は報告するだけです。バージョンを上げるのは明示的なコマンド '
                       '`python bump_firmware_versions.py`（`--list` で一覧）で、`python show_component_version.py` はコンポーネントのバージョンを表示します。リポジトリ自体のバージョンは G474 '
                       'アプリケーションのバージョンで、`python tools/hydra_project_tool.py bump` が他のリポジトリと同じように（マニフェストも追従して）上げます。',
                 'zh': '六个固件组件（每个芯片或内核一对引导程序和应用）各有自己的版本。构建从不改变它：`tools/build_firmware.py` 和 `.bat` 只报告版本。提升版本要使用明确的命令 `python bump_firmware_versions.py`（`--list` '
                       '列出它们），`python show_component_version.py` 会打印某个组件的版本。仓库本身的版本就是 G474 应用的版本：`python tools/hydra_project_tool.py bump` 像其他仓库一样提升它（清单随之更新）。',
                 'pt': 'Os seis componentes do firmware (três carregadores de arranque e três aplicações, um par por chip ou núcleo) têm cada um a sua versão. Compilar '
                       'nunca a altera: `tools/build_firmware.py` e `.bat` só a comunicam. Subir versões é o comando explícito `python bump_firmware_versions.py` '
                       '(`--list` mostra-as), e `python show_component_version.py` imprime a versão de um componente. A versão do próprio repositório é a da aplicação '
                       'da G474: `python tools/hydra_project_tool.py bump` sobe-a (o manifesto acompanha) como em qualquer outro repositório.'},
 'security': {'rows': [[{'en': 'A forged or edited firmware image',
                         'es': 'Una imagen de firmware falsa o editada',
                         'de': 'Ein gefälschtes oder bearbeitetes Firmware-Image',
                         'fr': 'Une image de firmware falsifiée ou modifiée',
                         'it': "Un'immagine firmware falsa o modificata",
                         'ja': '偽造または編集されたファームウェアイメージ',
                         'zh': '伪造或被篡改的固件镜像',
                         'pt': 'Uma imagem de firmware falsa ou editada'},
                        {'en': 'A fixed 64-byte header (magic, version, hardware id, size, vector words, CRC-32) is followed by the image and a 64-byte Ed25519 '
                               'signature over header and image; the bootloader checks the signature first and believes nothing in the header before it verifies',
                         'es': 'Una cabecera fija de 64 bytes (magia, versión, id de hardware, tamaño, palabras de vector, CRC-32) va seguida de la imagen y de una '
                               'firma Ed25519 de 64 bytes sobre cabecera e imagen; el cargador comprueba primero la firma y no cree nada de la cabecera antes de que '
                               'verifique',
                         'de': 'Auf einen festen 64-Byte-Header (Magic, Version, Hardware-ID, Größe, Vektorwörter, CRC-32) folgen das Image und eine '
                               '64-Byte-Ed25519-Signatur über Header und Image; der Bootloader prüft zuerst die Signatur und glaubt nichts im Header, bevor sie '
                               'verifiziert',
                         'fr': "Un en-tête fixe de 64 octets (magic, version, id matériel, taille, mots de vecteur, CRC-32) est suivi de l'image et d'une signature "
                               "Ed25519 de 64 octets sur l'en-tête et l'image ; le chargeur vérifie d'abord la signature et ne croit rien de l'en-tête avant qu'elle "
                               'soit vérifiée',
                         'it': "Un'intestazione fissa di 64 byte (magic, versione, id hardware, dimensione, parole di vettore, CRC-32) è seguita dall'immagine e da una "
                               "firma Ed25519 di 64 byte su intestazione e immagine; il bootloader controlla prima la firma e non crede a nulla dell'intestazione prima "
                               'che sia verificata',
                         'ja': '固定の 64 バイトのヘッダー（マジック、バージョン、ハードウェア ID、サイズ、ベクターワード、CRC-32）にイメージと、ヘッダーとイメージにかけた 64 バイトの Ed25519 '
                               '署名が続きます。ブートローダーはまず署名を確認し、検証が通るまでヘッダーの内容を一切信用しません',
                         'zh': '固定的 64 字节头部（魔数、版本、硬件 ID、大小、向量字、CRC-32）之后是镜像和对头部与镜像的 64 字节 Ed25519 签名；引导程序先验签，验证通过之前不相信头部的任何内容',
                         'pt': 'Um cabeçalho fixo de 64 bytes (magia, versão, id de hardware, tamanho, palavras de vetor, CRC-32) é seguido da imagem e de uma '
                               'assinatura Ed25519 de 64 bytes sobre cabeçalho e imagem; o carregador verifica primeiro a assinatura e não acredita em nada do cabeçalho '
                               'antes de ela verificar'},
                        '`image_header.h`, `tools/image_header.py`'],
                       [{'en': 'An old signed image sent again (rollback)',
                         'es': 'Una imagen firmada antigua enviada de nuevo (retroceso)',
                         'de': 'Ein altes signiertes Image, das erneut gesendet wird (Rollback)',
                         'fr': 'Une ancienne image signée renvoyée (retour en arrière)',
                         'it': 'Una vecchia immagine firmata inviata di nuovo (rollback)',
                         'ja': '古い署名付きイメージの再送（ロールバック）',
                         'zh': '重新发送的旧签名镜像（回滚）',
                         'pt': 'Uma imagem assinada antiga enviada de novo (retrocesso)'},
                        {'en': 'A new image must be strictly newer than the installed one (major, minor and patch are compared); an older one is accepted only with a '
                               'downgrade token, an Ed25519 signature over the installed and target versions and the image digest; the firmware holds no constant that '
                               'allows a downgrade',
                         'es': 'Una imagen nueva debe ser estrictamente más nueva que la instalada (se comparan mayor, menor y parche); una más antigua solo se acepta '
                               'con un token de bajada de versión, una firma Ed25519 sobre las versiones instalada y destino y el resumen de la imagen; el firmware no '
                               'contiene ninguna constante que permita bajar de versión',
                         'de': 'Ein neues Image muss strikt neuer sein als das installierte (Major, Minor und Patch werden verglichen); ein älteres wird nur mit einem '
                               'Downgrade-Token akzeptiert, einer Ed25519-Signatur über installierte und Zielversion und den Image-Digest; die Firmware enthält keine '
                               'Konstante, die ein Downgrade erlaubt',
                         'fr': 'Une nouvelle image doit être strictement plus récente que celle installée (majeure, mineure et correctif sont comparés) ; une plus '
                               "ancienne n'est acceptée qu'avec un jeton de rétrogradation, une signature Ed25519 sur les versions installée et cible et le condensat de "
                               "l'image ; le firmware ne contient aucune constante permettant de rétrograder",
                         'it': 'Una nuova immagine deve essere strettamente più recente di quella installata (si confrontano maggiore, minore e patch); una più vecchia '
                               "è accettata solo con un token di downgrade, una firma Ed25519 sulle versioni installata e di destinazione e sul digest dell'immagine; il "
                               'firmware non contiene alcuna costante che consenta un downgrade',
                         'ja': '新しいイメージはインストール済みのものより厳密に新しくなければなりません（メジャー・マイナー・パッチを比較）。古いイメージは、インストール済みと対象のバージョンおよびイメージのダイジェストにかけた Ed25519 '
                               '署名であるダウングレードトークンがある場合にだけ受け入れられ、ファームウェアにはダウングレードを許す定数はありません',
                         'zh': '新镜像必须严格比已安装的更新（比较主版本、次版本和补丁号）；更旧的镜像只有在带有降级令牌时才被接受，该令牌是对已安装版本、目标版本和镜像摘要的 Ed25519 签名；固件中没有任何允许降级的常量',
                         'pt': 'Uma imagem nova tem de ser estritamente mais nova do que a instalada (comparam-se maior, menor e correção); uma mais antiga só é aceite '
                               'com um token de descida de versão, uma assinatura Ed25519 sobre as versões instalada e de destino e o resumo da imagem; o firmware não '
                               'contém nenhuma constante que permita descer de versão'},
                        '`image_header.h`, `ImageHeader_CheckRollback`'],
                       [{'en': 'Images built with the development keys',
                         'es': 'Imágenes compiladas con las claves de desarrollo',
                         'de': 'Mit den Entwicklungsschlüsseln gebaute Images',
                         'fr': 'Des images compilées avec les clés de développement',
                         'it': 'Immagini compilate con le chiavi di sviluppo',
                         'ja': '開発用の鍵でビルドされたイメージ',
                         'zh': '用开发密钥构建的镜像',
                         'pt': 'Imagens compiladas com as chaves de desenvolvimento'},
                        {'en': 'By default the bootloaders trust a development image key whose private seed is published in the repository, and the build warns; with '
                               '`HYDRA_UMC_RELEASE=1` they are built with the trust table of `docs/image_trust.json` (public keys only; `python tools/image_trust.py '
                               'headers` writes the headers), which stays closed until the image-signing key is in that file; the board holds only public keys, the '
                               'private seed stays with the owner',
                         'es': 'Por defecto los cargadores confían en una clave de imagen de desarrollo cuya semilla privada está publicada en el repositorio, y la '
                               'compilación avisa; con `HYDRA_UMC_RELEASE=1` se compilan con la tabla de confianza de `docs/image_trust.json` (solo claves públicas; '
                               '`python tools/image_trust.py headers` escribe las cabeceras), que sigue cerrada hasta que la clave de firma de imágenes esté en ese '
                               'fichero; la placa solo guarda claves públicas, la semilla privada queda con el dueño',
                         'de': 'Standardmäßig vertrauen die Bootloader einem Entwicklungs-Image-Schlüssel, dessen privater Seed im Repository veröffentlicht ist, und '
                               'der Build warnt; mit `HYDRA_UMC_RELEASE=1` werden sie mit der Vertrauenstabelle aus `docs/image_trust.json` gebaut (nur öffentliche '
                               'Schlüssel; `python tools/image_trust.py headers` schreibt die Header), die geschlossen bleibt, bis der Image-Signaturschlüssel in dieser '
                               'Datei steht; die Platine hält nur öffentliche Schlüssel, der private Seed bleibt beim Eigentümer',
                         'fr': "Par défaut les chargeurs font confiance à une clé d'image de développement dont la graine privée est publiée dans le dépôt, et la "
                               'compilation avertit ; avec `HYDRA_UMC_RELEASE=1` ils sont compilés avec la table de confiance de `docs/image_trust.json` (clés publiques '
                               "seulement ; `python tools/image_trust.py headers` écrit les en-têtes), qui reste fermée tant que la clé de signature des images n'est "
                               'pas dans ce fichier ; la carte ne détient que des clés publiques, la graine privée reste chez le propriétaire',
                         'it': 'Per impostazione predefinita i bootloader si fidano di una chiave di immagine di sviluppo il cui seme privato è pubblicato nel '
                               'repository, e la compilazione avvisa; con `HYDRA_UMC_RELEASE=1` vengono compilati con la tabella di fiducia di `docs/image_trust.json` '
                               '(solo chiavi pubbliche; `python tools/image_trust.py headers` scrive gli header), che resta chiusa finché la chiave di firma delle '
                               'immagini non è in quel file; la scheda tiene solo chiavi pubbliche, il seme privato resta al proprietario',
                         'ja': '既定ではブートローダーは、秘密のシードがリポジトリで公開されている開発用のイメージ鍵を信頼し、ビルドは警告します。`HYDRA_UMC_RELEASE=1` では `docs/image_trust.json` の信頼テーブル（公開鍵のみ。`python '
                               'tools/image_trust.py headers` がヘッダーを書き出します）でビルドされ、イメージ署名鍵がそのファイルに入るまでテーブルは閉じたままです。基板が持つのは公開鍵だけで、秘密のシードは所有者の手元に残ります',
                         'zh': '默认情况下，引导程序信任一把开发用的镜像密钥，其私钥种子已公布在仓库中，构建会发出警告；设置 `HYDRA_UMC_RELEASE=1` 时，引导程序使用 `docs/image_trust.json` 中的信任表构建（只含公钥；`python '
                               'tools/image_trust.py headers` 生成头文件），在镜像签名密钥写入该文件之前，该表保持关闭；电路板只持有公钥，私钥种子由所有者保管',
                         'pt': 'Por omissão os carregadores confiam numa chave de imagem de desenvolvimento cuja semente privada está publicada no repositório, e a '
                               'compilação avisa; com `HYDRA_UMC_RELEASE=1` são compilados com a tabela de confiança de `docs/image_trust.json` (só chaves públicas; '
                               '`python tools/image_trust.py headers` escreve os cabeçalhos), que fica fechada até a chave de assinatura de imagens estar nesse '
                               'ficheiro; a placa guarda só chaves públicas, a semente privada fica com o dono'},
                        '`tools/build_firmware.py`'],
                       [{'en': 'The application read back from a protected chip',
                         'es': 'La aplicación leída de vuelta de un chip protegido',
                         'de': 'Die aus einem geschützten Chip zurückgelesene Anwendung',
                         'fr': "L'application relue depuis une puce protégée",
                         'it': "L'applicazione riletta da un chip protetto",
                         'ja': '保護されたチップから読み戻されるアプリケーション',
                         'zh': '从受保护芯片回读的应用程序',
                         'pt': 'A aplicação lida de volta de um chip protegido'},
                        {'en': 'With `HYDRA_READBACK_GATE=1` the bootloader does not serve the read-back of the application while the read-out protection (RDP) is on; '
                               'the switch is off in a build as it ships and waits for its bench row',
                         'es': 'Con `HYDRA_READBACK_GATE=1` el bootloader no sirve la lectura de vuelta de la aplicación mientras la protección de lectura (RDP) está '
                               'activa; el interruptor va apagado en una compilación tal como sale y espera su fila de banco',
                         'de': 'Mit `HYDRA_READBACK_GATE=1` liefert der Bootloader das Zurücklesen der Anwendung nicht, solange der Ausleseschutz (RDP) aktiv ist; der '
                               'Schalter ist in einem ausgelieferten Build aus und wartet auf seine Prüfstandszeile',
                         'fr': "Avec `HYDRA_READBACK_GATE=1` le bootloader ne sert pas la relecture de l'application tant que la protection en lecture (RDP) est active "
                               "; l'interrupteur est éteint dans un build tel qu'il sort et attend sa ligne de banc",
                         'it': "Con `HYDRA_READBACK_GATE=1` il bootloader non serve la rilettura dell'applicazione finché la protezione in lettura (RDP) è attiva; "
                               "l'interruttore è spento in una build così come esce e aspetta la sua riga di banco",
                         'ja': '`HYDRA_READBACK_GATE=1` にすると、読み出し保護（RDP）が有効な間、ブートローダーはアプリケーションの読み戻しに応じません。出荷時のビルドではスイッチはオフで、ベンチの行が済むのを待ちます',
                         'zh': '设置 `HYDRA_READBACK_GATE=1` 后，只要读出保护（RDP）处于开启状态，引导程序就不提供应用程序的回读；该开关在出厂构建中是关闭的，等待其台架测试行',
                         'pt': 'Com `HYDRA_READBACK_GATE=1` o bootloader não serve a leitura de volta da aplicação enquanto a proteção de leitura (RDP) está ativa; o '
                               'interruptor vai desligado numa compilação tal como sai e espera pela sua linha de bancada'},
                        '`docs/FIRMWARE_SWITCHES.md`'],
                       [{'en': 'A power cut while the bootloader writes its metadata',
                         'es': 'Un corte de corriente mientras el bootloader escribe sus metadatos',
                         'de': 'Ein Stromausfall, während der Bootloader seine Metadaten schreibt',
                         'fr': 'Une coupure de courant pendant que le bootloader écrit ses métadonnées',
                         'it': "Un'interruzione di corrente mentre il bootloader scrive i suoi metadati",
                         'ja': 'ブートローダーがメタデータを書いている最中の電源断',
                         'zh': '引导程序写入元数据时断电',
                         'pt': 'Um corte de energia enquanto o bootloader escreve os seus metadados'},
                        {'en': 'With `HYDRA_META_AB=1` the metadata log is kept in two sectors that take turns, so a cut at the change of sector keeps the rollback '
                               'counter (the longest application is then 256 KB); on in a build as it ships (off only in the long slot variant), and no board has run it yet',
                         'es': 'Con `HYDRA_META_AB=1` el registro de metadatos se guarda en dos sectores que se turnan, así que un corte en el cambio de sector conserva '
                               'el contador de retroceso (la aplicación más larga pasa a ser de 256 KB); encendido en una compilación tal como sale (apagado solo en la variante de slot largo), y ninguna placa lo ha '
                               'ejecutado aún',
                         'de': 'Mit `HYDRA_META_AB=1` wird das Metadatenprotokoll in zwei abwechselnd genutzten Sektoren gehalten, sodass ein Ausfall beim Sektorwechsel '
                               'den Rollback-Zähler bewahrt (die längste Anwendung ist dann 256 KB); in einem ausgelieferten Build an (nur in der Variante mit langem Slot aus), und noch keine Platine hat es '
                               'ausgeführt',
                         'fr': "Avec `HYDRA_META_AB=1` le journal des métadonnées est gardé dans deux secteurs qui alternent, de sorte qu'une coupure au changement de "
                               "secteur conserve le compteur de retour arrière (l'application la plus longue fait alors 256 Ko) ; allumé dans un build tel qu'il sort (éteint seulement dans la variante à long emplacement), "
                               "et aucune carte ne l'a encore exécuté",
                         'it': "Con `HYDRA_META_AB=1` il registro dei metadati è tenuto in due settori che si alternano, così un'interruzione al cambio di settore "
                               "conserva il contatore di rollback (l'applicazione più lunga è allora di 256 KB); acceso in una build così come esce (spento solo nella variante a slot lungo), e nessuna scheda "
                               "l'ha ancora eseguito",
                         'ja': '`HYDRA_META_AB=1` にすると、メタデータのログを交互に使う 2 つのセクターに保持し、セクター切り替え時の断でもロールバックカウンターが保たれます（最長のアプリケーションは 256 KB '
                               'になります）。出荷時のビルドではオン（ロングスロット版のみオフ）で、まだどの基板でも実行されていません',
                         'zh': '设置 `HYDRA_META_AB=1` 后，元数据日志保存在轮流使用的两个扇区中，因此在换扇区时断电也能保住回滚计数器（此时最长的应用程序为 256 KB）；出厂构建中默认开启（仅长插槽变体关闭），还没有任何板子运行过',
                         'pt': 'Com `HYDRA_META_AB=1` o registo de metadados é guardado em dois setores que se alternam, pelo que um corte na mudança de setor conserva '
                               'o contador de retrocesso (a aplicação mais longa passa a ser de 256 KB); ligado numa compilação tal como sai (desligado só na variante de slot longo), e nenhuma placa o '
                               'executou ainda'},
                        '`docs/FIRMWARE_SWITCHES.md`'],
                       [{'en': 'A board that hangs',
                         'es': 'Una placa que se cuelga',
                         'de': 'Eine Platine, die hängt',
                         'fr': 'Une carte qui se bloque',
                         'it': 'Una scheda che si blocca',
                         'ja': 'ハングする基板',
                         'zh': '死机的电路板',
                         'pt': 'Uma placa que fica presa'},
                        {'en': 'The G474 bootloader arms the independent watchdog (IWDG) as the very first action of `main()`, before `HAL_Init()`, so a hang during '
                               'start-up resets the chip',
                         'es': 'El cargador de la G474 arma el perro guardián independiente (IWDG) como primerísima acción de `main()`, antes de `HAL_Init()`, así que '
                               'un cuelgue durante el arranque reinicia el chip',
                         'de': 'Der G474-Bootloader schärft den unabhängigen Watchdog (IWDG) als allererste Aktion von `main()`, vor `HAL_Init()`, sodass ein Hänger '
                               'beim Start den Chip zurücksetzt',
                         'fr': "Le chargeur G474 arme le chien de garde indépendant (IWDG) comme toute première action de `main()`, avant `HAL_Init()`, si bien qu'un "
                               'blocage au démarrage réinitialise la puce',
                         'it': 'Il bootloader della G474 arma il watchdog indipendente (IWDG) come primissima azione di `main()`, prima di `HAL_Init()`, così un blocco '
                               "all'avvio reimposta il chip",
                         'ja': 'G474 のブートローダーは `main()` の最初の処理として、`HAL_Init()` より前に独立ウォッチドッグ（IWDG）を有効にするため、起動中のハングはチップをリセットします',
                         'zh': 'G474 引导程序在 `main()` 的第一个动作中、早于 `HAL_Init()` 启用独立看门狗（IWDG），因此启动期间的挂起会使芯片复位',
                         'pt': 'O carregador da G474 arma o cão de guarda independente (IWDG) como primeiríssima ação de `main()`, antes de `HAL_Init()`, pelo que um '
                               'bloqueio no arranque reinicia o chip'},
                        '`src/mcu_stm32g474/boot/bootloader_main.c`'],
                       [{'en': 'The local HTTP service of the SPI bridge reached by someone else',
                         'es': 'El servicio HTTP local del puente SPI alcanzado por otra persona',
                         'de': 'Der lokale HTTP-Dienst der SPI-Brücke wird von jemand anderem erreicht',
                         'fr': "Le service HTTP local du pont SPI atteint par quelqu'un d'autre",
                         'it': 'Il servizio HTTP locale del bridge SPI raggiunto da qualcun altro',
                         'ja': 'SPI ブリッジのローカル HTTP サービスに他者が到達する',
                         'zh': 'SPI 桥的本地 HTTP 服务被他人访问',
                         'pt': 'O serviço HTTP local da ponte SPI alcançado por outra pessoa'},
                        {'en': 'It listens on 127.0.0.1 by default, accepts a firmware body of at most 4 MiB, and holds no signing key: the signature comes in the '
                               'request, made on the machine that holds the private seed; it has no TLS and no sign-in of its own, so whatever relays to it must decide '
                               'who may flash',
                         'es': 'Escucha en 127.0.0.1 por defecto, acepta un cuerpo de firmware de 4 MiB como máximo y no guarda ninguna clave de firma: la firma llega '
                               'en la petición, hecha en la máquina que tiene la semilla privada; no tiene TLS ni inicio de sesión propio, así que quien le reenvíe debe '
                               'decidir quién puede flashear',
                         'de': 'Er lauscht standardmäßig auf 127.0.0.1, nimmt einen Firmware-Body von höchstens 4 MiB an und hält keinen Signierschlüssel: Die Signatur '
                               'kommt in der Anfrage, erstellt auf dem Rechner mit dem privaten Seed; er hat weder TLS noch eigene Anmeldung, wer an ihn weiterleitet, '
                               'muss also entscheiden, wer flashen darf',
                         'fr': 'Il écoute sur 127.0.0.1 par défaut, accepte un corps de firmware de 4 Mio au plus et ne détient aucune clé de signature : la signature '
                               "arrive dans la requête, faite sur la machine qui détient la graine privée ; il n'a ni TLS ni connexion propre, donc ce qui lui relaie "
                               'doit décider qui peut flasher',
                         'it': 'Ascolta su 127.0.0.1 per impostazione predefinita, accetta un corpo di firmware di al massimo 4 MiB e non conserva alcuna chiave di '
                               'firma: la firma arriva nella richiesta, fatta sulla macchina che ha il seme privato; non ha TLS né un accesso proprio, quindi chi gli '
                               'inoltra le richieste deve decidere chi può flashare',
                         'ja': '既定では 127.0.0.1 で待ち受け、ファームウェア本体は最大 4 MiB まで受け付け、署名鍵は持ちません。署名は秘密のシードを持つマシンで作られてリクエストに含まれます。TLS も独自のサインインもないため、中継する側が誰がフラッシュできるかを決める必要があります',
                         'zh': '默认监听 127.0.0.1，接受的固件正文最大为 4 MiB，且不持有签名密钥：签名随请求而来，由持有私钥种子的机器生成；它没有 TLS，也没有自己的登录，因此向它转发请求的一方必须决定谁可以刷写',
                         'pt': 'Escuta em 127.0.0.1 por predefinição, aceita um corpo de firmware de 4 MiB no máximo e não guarda nenhuma chave de assinatura: a '
                               'assinatura chega no pedido, feita na máquina que tem a semente privada; não tem TLS nem início de sessão próprio, pelo que quem lhe '
                               'reencaminha pedidos deve decidir quem pode gravar'},
                        '`src/cm5_host/spi_bridge/spi_bridge/http_service.py`']],
              'never': {'en': '**What it never does today:** provide an emergency stop, software limits, interlocks, the power-loss dump to FRAM or any motion command; '
                              'Secure Boot and read-out protection of the flash are not claimed. A software stop frame on the stack bus is written and tested on the host (`docs/ESTOP_CAN.md`); it has never run on a board and does not replace a hardware emergency stop. Read the safety box at the top before relying on anything here.',
                        'es': '**Lo que hoy nunca hace:** dar una parada de emergencia, límites por software, enclavamientos, el volcado a FRAM al perder la '
                              'alimentación ni ninguna orden de movimiento; no se afirma Secure Boot ni protección de lectura de la flash. Hay una trama de parada por software en el bus de la pila, escrita y probada en el host (`docs/ESTOP_CAN.md`); nunca se ha ejecutado en una placa y no sustituye a una parada de emergencia por hardware. Lee el recuadro de seguridad '
                              'de arriba antes de fiarte de algo de aquí.',
                        'de': '**Was es heute nie tut:** einen Not-Halt, Software-Grenzen, Verriegelungen, den Sicherungsabzug in den FRAM bei Spannungsverlust oder '
                              'irgendeinen Bewegungsbefehl bereitstellen; Secure Boot und Ausleseschutz des Flashs werden nicht behauptet. Ein Software-Stopp-Frame auf dem Stack-Bus ist geschrieben und auf dem Host getestet (`docs/ESTOP_CAN.md`); er lief noch nie auf einer Platine und ersetzt keinen Hardware-Not-Halt. Lies den Sicherheitskasten '
                              'oben, bevor du dich auf etwas hier verlässt.',
                        'fr': "**Ce qu'il ne fait jamais aujourd'hui :** fournir un arrêt d'urgence, des limites logicielles, des verrouillages, la sauvegarde vers la "
                              'FRAM en cas de coupure ni aucune commande de mouvement ; Secure Boot et la protection en lecture de la flash ne sont pas revendiqués. '
                              "Une trame d'arrêt logiciel sur le bus de la pile est écrite et testée sur l'hôte (`docs/ESTOP_CAN.md`) ; elle n'a jamais tourné sur une carte et ne remplace pas un arrêt d'urgence matériel. Lisez l'encadré de sécurité en haut avant de vous fier à quoi que ce soit ici.",
                        'it': '**Cosa non fa mai oggi:** fornire un arresto di emergenza, limiti software, interblocchi, il salvataggio su FRAM alla perdita di '
                              'alimentazione né alcun comando di movimento; Secure Boot e protezione in lettura della flash non sono dichiarati. Una trama di arresto software sul bus dello stack è scritta e provata su host (`docs/ESTOP_CAN.md`); non è mai stata eseguita su una scheda e non sostituisce un arresto di emergenza hardware. Leggi il riquadro di '
                              'sicurezza in alto prima di fidarti di qualsiasi cosa qui.',
                        'ja': '**現時点で絶対にしないこと：** 非常停止、ソフトウェア制限、インターロック、電源喪失時の FRAM へのダンプ、あらゆる動作コマンドの提供。Secure Boot '
                              'とフラッシュの読み出し保護は主張していません。スタックバス上のソフトウェア停止フレームは実装済みでホスト上でテストされています（`docs/ESTOP_CAN.md`）が、基板上で動かしたことは一度もなく、ハードウェアの非常停止の代わりにはなりません。ここにあるものを頼りにする前に、冒頭の安全に関する注意を読んでください。',
                        'zh': '**目前绝不做的事：** 提供紧急停止、软件限位、联锁、掉电时转储到 FRAM 或任何运动命令；不声称具备 Secure Boot 和闪存读出保护。堆栈总线上的软件停止帧已编写并在主机上测试过（`docs/ESTOP_CAN.md`），但从未在电路板上运行过，也不能替代硬件紧急停止。依赖这里的任何内容之前，请先阅读顶部的安全说明框。',
                        'pt': '**O que hoje nunca faz:** dar uma paragem de emergência, limites por software, bloqueios, o despejo para a FRAM na perda de alimentação '
                              'nem qualquer comando de movimento; não se afirma Secure Boot nem proteção de leitura da flash. Existe uma trama de paragem por software no barramento da pilha, escrita e testada no anfitrião (`docs/ESTOP_CAN.md`); nunca correu numa placa e não substitui uma paragem de emergência por hardware. Leia a caixa de segurança no topo antes de '
                              'confiar em algo daqui.'}},
 'interfaces': {'head': 'topic',
                'rows': [['CAN, FDCAN1 in classic mode',
                          {'en': 'one bus (STACK A) from the STM32H757 to up to eight Robot Controller Boards; the identifiers of the relay protocol are listed once in '
                                 '`tools/can_ids.py` and checked by `tests/test_can_ids.py`',
                           'es': 'un bus (STACK A) del STM32H757 a hasta ocho Robot Controller Boards; los identificadores del protocolo de relé están en una sola '
                                 'tabla, `tools/can_ids.py`, y los comprueba `tests/test_can_ids.py`',
                           'de': 'ein Bus (STACK A) vom STM32H757 zu bis zu acht Robot Controller Boards; die Kennungen des Relay-Protokolls stehen einmal in '
                                 '`tools/can_ids.py` und werden von `tests/test_can_ids.py` geprüft',
                           'fr': "un bus (STACK A) du STM32H757 à jusqu'à huit Robot Controller Boards ; les identifiants du protocole de relais sont listés une seule "
                                 'fois dans `tools/can_ids.py` et vérifiés par `tests/test_can_ids.py`',
                           'it': "un bus (STACK A) dall'STM32H757 fino a otto Robot Controller Board; gli identificatori del protocollo relay sono elencati una sola "
                                 'volta in `tools/can_ids.py` e controllati da `tests/test_can_ids.py`',
                           'ja': 'STM32H757 から最大 8 枚の Robot Controller Board へ至る 1 本のバス（STACK A）。リレープロトコルの識別子は `tools/can_ids.py` に 1 度だけ列挙され、`tests/test_can_ids.py` '
                                 'が検査します',
                           'zh': '从 STM32H757 到最多八块 Robot Controller Board 的一条总线（STACK A）；中继协议的标识符只在 `tools/can_ids.py` 中列出一次，由 `tests/test_can_ids.py` 检查',
                           'pt': 'um bus (STACK A) do STM32H757 até oito Robot Controller Boards; os identificadores do protocolo de relé estão listados uma só vez em '
                                 '`tools/can_ids.py` e verificados por `tests/test_can_ids.py`'}],
                         ['SPI + DMA + IRQ pin, 128-byte frames',
                          {'en': 'the CM5 to the STM32H757: fixed `SpiOtaFrame` frames that match the C struct byte for byte; the bridge runs at 10 MHz by default',
                           'es': 'de la CM5 al STM32H757: tramas fijas `SpiOtaFrame` que coinciden con la estructura de C byte a byte; el puente funciona a 10 MHz por '
                                 'defecto',
                           'de': 'von der CM5 zum STM32H757: feste `SpiOtaFrame`-Frames, die der C-Struktur Byte für Byte entsprechen; die Brücke läuft standardmäßig '
                                 'mit 10 MHz',
                           'fr': 'de la CM5 au STM32H757 : trames fixes `SpiOtaFrame` qui correspondent à la structure C octet par octet ; le pont tourne à 10 MHz par '
                                 'défaut',
                           'it': "dalla CM5 all'STM32H757: frame fissi `SpiOtaFrame` che corrispondono alla struct C byte per byte; il bridge gira a 10 MHz per "
                                 'impostazione predefinita',
                           'ja': 'CM5 から STM32H757 へ：C 構造体とバイト単位で一致する固定の `SpiOtaFrame` フレーム。ブリッジは既定で 10 MHz で動作します',
                           'zh': '从 CM5 到 STM32H757：与 C 结构体逐字节一致的固定 `SpiOtaFrame` 帧；桥默认运行在 10 MHz',
                           'pt': 'da CM5 ao STM32H757: tramas fixas `SpiOtaFrame` que coincidem byte a byte com a estrutura em C; a ponte corre a 10 MHz por '
                                 'predefinição'}],
                         ['`GET /version`, `GET /counters`, `POST /flash` on 127.0.0.1:8765',
                          {'en': "the local service of the SPI bridge: a board's version, the error counters of its CAN controller, and a streamed flash "
                                 '(newline-delimited JSON) of an image with its Ed25519 signature; `relay=1` reaches a URTC tool head through its Robot Controller Board',
                           'es': 'el servicio local del puente SPI: la versión de una placa, los contadores de error de su controlador CAN y un flasheo con respuesta en '
                                 'flujo (JSON delimitado por líneas) de una imagen con su firma Ed25519; `relay=1` llega a una cabeza URTC a través de su Robot '
                                 'Controller Board',
                           'de': 'der lokale Dienst der SPI-Brücke: die Version einer Platine, die Fehlerzähler ihres CAN-Controllers und ein Flash als Strom '
                                 '(zeilengetrenntes JSON) eines Images mit seiner Ed25519-Signatur; `relay=1` erreicht einen URTC-Werkzeugkopf über sein Robot '
                                 'Controller Board',
                           'fr': "le service local du pont SPI : la version d'une carte, les compteurs d'erreurs de son contrôleur CAN et un flash en flux (JSON "
                                 "délimité par lignes) d'une image avec sa signature Ed25519 ; `relay=1` atteint une tête d'outil URTC via sa Robot Controller Board",
                           'it': 'il servizio locale del bridge SPI: la versione di una scheda, i contatori di errore del suo controller CAN e un flash in streaming '
                                 "(JSON delimitato da righe) di un'immagine con la sua firma Ed25519; `relay=1` raggiunge una testa utensile URTC attraverso la sua "
                                 'Robot Controller Board',
                           'ja': 'SPI ブリッジのローカルサービス：基板のバージョン、その CAN コントローラーのエラーカウンター、Ed25519 署名付きイメージのストリーミング書き込み（改行区切り JSON）。`relay=1` で Robot Controller Board 経由の '
                                 'URTC ツールヘッドに到達します',
                           'zh': 'SPI 桥的本地服务：电路板的版本、其 CAN 控制器的错误计数器，以及带 Ed25519 签名的镜像的流式刷写（按行分隔的 JSON）；`relay=1` 通过 Robot Controller Board 到达 URTC 工具头',
                           'pt': 'o serviço local da ponte SPI: a versão de uma placa, os contadores de erro do seu controlador CAN e uma gravação em fluxo (JSON '
                                 'delimitado por linhas) de uma imagem com a sua assinatura Ed25519; `relay=1` chega a uma cabeça URTC através da sua Robot Controller '
                                 'Board'}],
                         ['`tools/image_header.py sign | keygen | pubkey`',
                          {'en': 'the host reference of the signed image header: it makes the signatures and downgrade tokens that the bootloaders check, and '
                                 '`tests/image_header_vectors.h` is generated from it so that the C and Python sides cannot drift',
                           'es': 'la referencia en el anfitrión de la cabecera de imagen firmada: hace las firmas y los tokens de bajada de versión que comprueban los '
                                 'cargadores, y de ella se genera `tests/image_header_vectors.h` para que los lados C y Python no se separen',
                           'de': 'die Host-Referenz des signierten Image-Headers: Sie erzeugt die Signaturen und Downgrade-Token, die die Bootloader prüfen, und '
                                 '`tests/image_header_vectors.h` wird daraus erzeugt, damit C- und Python-Seite nicht auseinanderlaufen',
                           'fr': "la référence côté hôte de l'en-tête d'image signé : elle fait les signatures et les jetons de rétrogradation que les chargeurs "
                                 'vérifient, et `tests/image_header_vectors.h` en est généré pour que les côtés C et Python ne divergent pas',
                           'it': "il riferimento sull'host dell'intestazione immagine firmata: produce le firme e i token di downgrade che i bootloader controllano, e "
                                 '`tests/image_header_vectors.h` è generato da esso perché i lati C e Python non divergano',
                           'ja': '署名付きイメージヘッダーのホスト側リファレンス：ブートローダーが検査する署名とダウングレードトークンを作り、C 側と Python 側がずれないよう `tests/image_header_vectors.h` はそこから生成されます',
                           'zh': '签名镜像头的主机参考实现：它生成引导程序所检查的签名和降级令牌，`tests/image_header_vectors.h` 由它生成，使 C 和 Python 两侧不会漂移',
                           'pt': 'a referência no anfitrião do cabeçalho de imagem assinado: faz as assinaturas e os tokens de descida de versão que os carregadores '
                                 'verificam, e `tests/image_header_vectors.h` é gerado a partir dela para que os lados C e Python não se afastem'}]]},
 'configuration': {'intro': {'en': 'The firmware is configured when it is built, through environment variables; the SPI bridge takes its settings from its command line.',
                             'es': 'El firmware se configura al compilarse, mediante variables de entorno; el puente SPI toma sus ajustes de su línea de órdenes.',
                             'de': 'Die Firmware wird beim Bauen über Umgebungsvariablen konfiguriert; die SPI-Brücke nimmt ihre Einstellungen von der Befehlszeile.',
                             'fr': "Le firmware se configure à la compilation, par des variables d'environnement ; le pont SPI prend ses réglages sur sa ligne de "
                                   'commande.',
                             'it': "Il firmware si configura al momento della compilazione, tramite variabili d'ambiente; il bridge SPI prende le sue impostazioni dalla "
                                   'riga di comando.',
                             'ja': 'ファームウェアはビルド時に環境変数で設定します。SPI ブリッジの設定はコマンドラインから取ります。',
                             'zh': '固件在构建时通过环境变量配置；SPI 桥的设置来自其命令行。',
                             'pt': 'O firmware configura-se ao compilar, através de variáveis de ambiente; a ponte SPI recebe as suas definições da linha de comandos.'},
                   'rows': [['`HYDRA_UMC_RELEASE`',
                             '`0`',
                             {'en': 'with `1` the bootloaders carry the trust table of `docs/image_trust.json` instead of the development key; the build stops if '
                                    '`HYDRA_FW_UPDATE_PUBKEY_HEX` or `HYDRA_FW_HMAC_KEY_HEX` is set, because it does not read them',
                              'es': 'con `1` los cargadores llevan la tabla de confianza de `docs/image_trust.json` en lugar de la clave de desarrollo; la compilación '
                                    'se detiene si `HYDRA_FW_UPDATE_PUBKEY_HEX` o `HYDRA_FW_HMAC_KEY_HEX` están definidas, porque no las lee',
                              'de': 'mit `1` tragen die Bootloader die Vertrauenstabelle aus `docs/image_trust.json` statt des Entwicklungsschlüssels; der Build bricht '
                                    'ab, wenn `HYDRA_FW_UPDATE_PUBKEY_HEX` oder `HYDRA_FW_HMAC_KEY_HEX` gesetzt ist, weil er sie nicht liest',
                              'fr': 'avec `1` les chargeurs portent la table de confiance de `docs/image_trust.json` au lieu de la clé de développement ; la compilation '
                                    "s'arrête si `HYDRA_FW_UPDATE_PUBKEY_HEX` ou `HYDRA_FW_HMAC_KEY_HEX` est définie, car elle ne les lit pas",
                              'it': 'con `1` i bootloader portano la tabella di fiducia di `docs/image_trust.json` al posto della chiave di sviluppo; la compilazione si '
                                    'ferma se `HYDRA_FW_UPDATE_PUBKEY_HEX` o `HYDRA_FW_HMAC_KEY_HEX` è definita, perché non le legge',
                              'ja': '`1` にするとブートローダーは開発用の鍵の代わりに `docs/image_trust.json` の信頼テーブルを持ちます。`HYDRA_FW_UPDATE_PUBKEY_HEX` または `HYDRA_FW_HMAC_KEY_HEX` '
                                    'が設定されているとビルドは停止します（ビルドはそれらを読まないためです）',
                              'zh': '设为 `1` 时，引导程序带有 `docs/image_trust.json` 的信任表，而不是开发密钥；如果设置了 `HYDRA_FW_UPDATE_PUBKEY_HEX` 或 `HYDRA_FW_HMAC_KEY_HEX`，构建会停止，因为它不读取这两个变量',
                              'pt': 'com `1` os carregadores levam a tabela de confiança de `docs/image_trust.json` em vez da chave de desenvolvimento; a compilação '
                                    'para se `HYDRA_FW_UPDATE_PUBKEY_HEX` ou `HYDRA_FW_HMAC_KEY_HEX` estiver definida, porque não as lê'}],
                            ['`HYDRA_UMC_SKIP_HOST_TESTS`, `HOST_CC`',
                             {'en': '`0`, the system compiler',
                              'es': '`0`, el compilador del sistema',
                              'de': '`0`, der System-Compiler',
                              'fr': '`0`, le compilateur du système',
                              'it': '`0`, il compilatore di sistema',
                              'ja': '`0`、システムのコンパイラー',
                              'zh': '`0`，系统编译器',
                              'pt': '`0`, o compilador do sistema'},
                             {'en': 'skip the host logic tests of step 1b, or name the C compiler they use',
                              'es': 'omite las pruebas lógicas de host del paso 1b, o nombra el compilador de C que usan',
                              'de': 'überspringt die Host-Logiktests von Schritt 1b oder benennt den C-Compiler, den sie verwenden',
                              'fr': "saute les tests logiques hôte de l'étape 1b, ou nomme le compilateur C qu'ils utilisent",
                              'it': 'salta i test logici host del passo 1b, o indica il compilatore C che usano',
                              'ja': 'ステップ 1b のホストロジックテストを省略するか、それが使う C コンパイラーを指定します',
                              'zh': '跳过 1b 步骤的主机逻辑测试，或指定它们所用的 C 编译器',
                              'pt': 'salta os testes lógicos de anfitrião do passo 1b, ou indica o compilador de C que usam'}],
                            ['`python -m spi_bridge run --spi-speed-hz --host --port --collector-url`',
                             '`10000000`, `127.0.0.1`, `8765`',
                             {'en': 'the SPI clock, where the local HTTP service listens, and the address of the HYDRA-UMC-TELEMETRY-COLLECTOR that the bridge can '
                                    'report to (at most one report a second)',
                              'es': 'el reloj SPI, dónde escucha el servicio HTTP local y la dirección del HYDRA-UMC-TELEMETRY-COLLECTOR al que el puente puede informar '
                                    '(como mucho un informe por segundo)',
                              'de': 'der SPI-Takt, wo der lokale HTTP-Dienst lauscht, und die Adresse des HYDRA-UMC-TELEMETRY-COLLECTOR, an den die Brücke berichten '
                                    'kann (höchstens ein Bericht pro Sekunde)',
                              'fr': "l'horloge SPI, où écoute le service HTTP local et l'adresse du HYDRA-UMC-TELEMETRY-COLLECTOR auquel le pont peut rendre compte (au "
                                    'plus un rapport par seconde)',
                              'it': "il clock SPI, dove ascolta il servizio HTTP locale e l'indirizzo dell'HYDRA-UMC-TELEMETRY-COLLECTOR a cui il bridge può riferire "
                                    '(al massimo un rapporto al secondo)',
                              'ja': 'SPI クロック、ローカル HTTP サービスの待ち受け先、ブリッジが報告できる HYDRA-UMC-TELEMETRY-COLLECTOR のアドレス（報告は 1 秒に 1 回まで）',
                              'zh': 'SPI 时钟、本地 HTTP 服务的监听位置，以及桥可以向其报告的 HYDRA-UMC-TELEMETRY-COLLECTOR 的地址（每秒最多一次报告）',
                              'pt': 'o relógio SPI, onde escuta o serviço HTTP local e o endereço do HYDRA-UMC-TELEMETRY-COLLECTOR a que a ponte pode comunicar (no '
                                    'máximo um relatório por segundo)'}]]},
 'troubleshooting': [[{'en': '"bootloaders accept updates signed with the DEVELOPMENT seed, which is public"',
                       'es': '«los cargadores aceptan actualizaciones firmadas con la semilla de DESARROLLO, que es pública»',
                       'de': '„Bootloader akzeptieren mit dem ENTWICKLUNGS-Seed signierte Updates, der öffentlich ist“',
                       'fr': '« les chargeurs acceptent des mises à jour signées avec la graine de DÉVELOPPEMENT, qui est publique »',
                       'it': '«i bootloader accettano aggiornamenti firmati con il seme di SVILUPPO, che è pubblico»',
                       'ja': '「ブートローダーは公開されている開発用シードで署名された更新を受け入れます」',
                       'zh': '“引导程序接受用公开的开发种子签名的更新”',
                       'pt': '«os carregadores aceitam atualizações assinadas com a semente de DESENVOLVIMENTO, que é pública»'},
                      {'en': 'The build was made without `HYDRA_UMC_RELEASE=1`',
                       'es': 'La compilación se hizo sin `HYDRA_UMC_RELEASE=1`',
                       'de': 'Der Build wurde ohne `HYDRA_UMC_RELEASE=1` gemacht',
                       'fr': 'La compilation a été faite sans `HYDRA_UMC_RELEASE=1`',
                       'it': 'La compilazione è stata fatta senza `HYDRA_UMC_RELEASE=1`',
                       'ja': 'ビルドを `HYDRA_UMC_RELEASE=1` なしで行った',
                       'zh': '构建时没有设置 `HYDRA_UMC_RELEASE=1`',
                       'pt': 'A compilação foi feita sem `HYDRA_UMC_RELEASE=1`'},
                      {'en': 'Fine for a bench; for any board that someone else can reach, make a key pair with `python tools/image_header.py keygen`, put the public '
                             'key in `docs/image_trust.json`, write the headers with `python tools/image_trust.py headers` and build the releases with '
                             '`HYDRA_UMC_RELEASE=1`',
                       'es': 'Vale para un banco de pruebas; para cualquier placa que otra persona pueda alcanzar, crea un par de claves con `python '
                             'tools/image_header.py keygen`, pon la clave pública en `docs/image_trust.json`, escribe las cabeceras con `python tools/image_trust.py '
                             'headers` y compila las versiones con `HYDRA_UMC_RELEASE=1`',
                       'de': 'In Ordnung für den Prüfstand; für jede Platine, die jemand anderes erreichen kann, erzeuge ein Schlüsselpaar mit `python '
                             'tools/image_header.py keygen`, trage den öffentlichen Schlüssel in `docs/image_trust.json` ein, schreibe die Header mit `python '
                             'tools/image_trust.py headers` und baue Releases mit `HYDRA_UMC_RELEASE=1`',
                       'fr': "Acceptable sur un banc ; pour toute carte qu'un tiers peut atteindre, créez une paire de clés avec `python tools/image_header.py keygen`, "
                             'mettez la clé publique dans `docs/image_trust.json`, écrivez les en-têtes avec `python tools/image_trust.py headers` et compilez les '
                             'versions avec `HYDRA_UMC_RELEASE=1`',
                       'it': 'Va bene per un banco di prova; per qualsiasi scheda raggiungibile da altri, crea una coppia di chiavi con `python tools/image_header.py '
                             'keygen`, metti la chiave pubblica in `docs/image_trust.json`, scrivi gli header con `python tools/image_trust.py headers` e compila le '
                             'release con `HYDRA_UMC_RELEASE=1`',
                       'ja': '作業台なら問題ありません。他人が触れる基板には、`python tools/image_header.py keygen` で鍵ペアを作り、公開鍵を `docs/image_trust.json` に入れ、`python tools/image_trust.py '
                             'headers` でヘッダーを書き出し、リリースは `HYDRA_UMC_RELEASE=1` でビルドします',
                       'zh': '在工作台上没问题；对任何别人可能接触到的电路板，请用 `python tools/image_header.py keygen` 生成密钥对，把公钥写入 `docs/image_trust.json`，用 `python tools/image_trust.py '
                             'headers` 生成头文件，并用 `HYDRA_UMC_RELEASE=1` 构建发布版',
                       'pt': 'Serve numa bancada; para qualquer placa que outra pessoa possa alcançar, crie um par de chaves com `python tools/image_header.py keygen`, '
                             'ponha a chave pública em `docs/image_trust.json`, escreva os cabeçalhos com `python tools/image_trust.py headers` e compile as versões com '
                             '`HYDRA_UMC_RELEASE=1`'}],
                     [{'en': '"arm-none-eabi-gcc not found"',
                       'es': '«arm-none-eabi-gcc no encontrado»',
                       'de': '„arm-none-eabi-gcc nicht gefunden“',
                       'fr': '« arm-none-eabi-gcc introuvable »',
                       'it': '«arm-none-eabi-gcc non trovato»',
                       'ja': '「arm-none-eabi-gcc が見つかりません」',
                       'zh': '“未找到 arm-none-eabi-gcc”',
                       'pt': '«arm-none-eabi-gcc não encontrado»'},
                      {'en': 'The Arm GNU Toolchain is not installed or not on `PATH`',
                       'es': 'La cadena de herramientas Arm GNU no está instalada o no está en `PATH`',
                       'de': 'Die Arm-GNU-Toolchain ist nicht installiert oder nicht im `PATH`',
                       'fr': "La chaîne d'outils Arm GNU n'est pas installée ou n'est pas dans le `PATH`",
                       'it': 'La toolchain Arm GNU non è installata o non è nel `PATH`',
                       'ja': 'Arm GNU ツールチェーンがインストールされていないか、`PATH` にありません',
                       'zh': '未安装 Arm GNU 工具链，或它不在 `PATH` 中',
                       'pt': 'A cadeia de ferramentas Arm GNU não está instalada ou não está no `PATH`'},
                      {'en': 'Install it (the script tries `apt` on Linux) and run the build again; the host tests of step 1b need only a plain C compiler',
                       'es': 'Instálala (el script prueba `apt` en Linux) y vuelve a compilar; las pruebas de host del paso 1b solo necesitan un compilador de C normal',
                       'de': 'Installiere sie (das Skript versucht unter Linux `apt`) und baue erneut; die Host-Tests von Schritt 1b brauchen nur einen gewöhnlichen '
                             'C-Compiler',
                       'fr': "Installez-la (le script essaie `apt` sous Linux) et relancez la compilation ; les tests hôte de l'étape 1b n'ont besoin que d'un "
                             'compilateur C ordinaire',
                       'it': 'Installala (lo script prova `apt` su Linux) e ricompila; i test host del passo 1b richiedono solo un normale compilatore C',
                       'ja': 'インストールして（スクリプトは Linux で `apt` を試します）再ビルドします。ステップ 1b のホストテストに必要なのは通常の C コンパイラーだけです',
                       'zh': '安装它（脚本在 Linux 上会尝试 `apt`）并重新构建；1b 步骤的主机测试只需要普通的 C 编译器',
                       'pt': 'Instale-a (o script tenta `apt` no Linux) e compile de novo; os testes de anfitrião do passo 1b só precisam de um compilador de C normal'}],
                     [{'en': 'The SPI bridge fails to open the device, or `SPI transfer returned ... bytes`',
                       'es': 'El puente SPI no abre el dispositivo, o `SPI transfer returned ... bytes`',
                       'de': 'Die SPI-Brücke kann das Gerät nicht öffnen, oder `SPI transfer returned ... bytes`',
                       'fr': "Le pont SPI n'ouvre pas le périphérique, ou `SPI transfer returned ... bytes`",
                       'it': 'Il bridge SPI non apre il dispositivo, oppure `SPI transfer returned ... bytes`',
                       'ja': 'SPI ブリッジがデバイスを開けない、または `SPI transfer returned ... bytes`',
                       'zh': 'SPI 桥无法打开设备，或出现 `SPI transfer returned ... bytes`',
                       'pt': 'A ponte SPI não abre o dispositivo, ou `SPI transfer returned ... bytes`'},
                      {'en': 'The real transport needs `spidev` and `gpiod` on a CM5 with the SPI device enabled, and an STM32H757 on the other end; neither exists yet, '
                             'so the bridge was only exercised against fakes',
                       'es': 'El transporte real necesita `spidev` y `gpiod` en una CM5 con el dispositivo SPI activado, y un STM32H757 al otro lado; ninguno existe '
                             'aún, así que el puente solo se ha ejercitado con simulaciones',
                       'de': 'Der echte Transport braucht `spidev` und `gpiod` auf einer CM5 mit aktiviertem SPI-Gerät und einen STM32H757 am anderen Ende; beides gibt '
                             'es noch nicht, die Brücke wurde also nur gegen Attrappen geübt',
                       'fr': "Le vrai transport demande `spidev` et `gpiod` sur une CM5 dont le périphérique SPI est activé, et un STM32H757 de l'autre côté ; ni l'un "
                             "ni l'autre n'existe encore, le pont n'a donc été exercé que contre des simulations",
                       'it': "Il trasporto reale richiede `spidev` e `gpiod` su una CM5 con il dispositivo SPI abilitato, e un STM32H757 dall'altra parte; nessuno dei "
                             'due esiste ancora, quindi il bridge è stato provato solo con simulazioni',
                       'ja': '実際のトランスポートには、SPI デバイスを有効にした CM5 上の `spidev` と `gpiod`、反対側の STM32H757 が必要です。どちらもまだ存在しないため、ブリッジは模擬相手でしか試していません',
                       'zh': '真实传输需要在启用 SPI 设备的 CM5 上有 `spidev` 和 `gpiod`，另一端还要有 STM32H757；两者目前都不存在，因此桥只对模拟对象试过',
                       'pt': 'O transporte real precisa de `spidev` e `gpiod` numa CM5 com o dispositivo SPI ativado, e de um STM32H757 do outro lado; nenhum existe '
                             'ainda, por isso a ponte só foi exercitada com simulações'},
                      {'en': 'Use the fake transport of the tests until a board exists',
                       'es': 'Usa el transporte simulado de las pruebas hasta que exista una placa',
                       'de': 'Nutze bis zum Vorhandensein einer Platine den Attrappen-Transport der Tests',
                       'fr': "Utilisez le transport simulé des tests tant qu'aucune carte n'existe",
                       'it': 'Usa il trasporto simulato dei test finché non esiste una scheda',
                       'ja': '基板ができるまでは、テストの模擬トランスポートを使う',
                       'zh': '在有电路板之前，使用测试中的模拟传输',
                       'pt': 'Use o transporte simulado dos testes até existir uma placa'}],
                     [{'en': '`tools/build_firmware.py` ends with FAIL at a host test',
                       'es': '`tools/build_firmware.py` termina con FAIL en una prueba de host',
                       'de': '`tools/build_firmware.py` endet mit FAIL bei einem Host-Test',
                       'fr': '`tools/build_firmware.py` se termine par FAIL sur un test hôte',
                       'it': '`tools/build_firmware.py` termina con FAIL in un test host',
                       'ja': '`tools/build_firmware.py` がホストテストで FAIL で終わる',
                       'zh': '`tools/build_firmware.py` 在某个主机测试处以 FAIL 结束',
                       'pt': '`tools/build_firmware.py` termina com FAIL num teste de anfitrião'},
                      {'en': 'The copies of a source that the three bootloaders share have drifted apart, or `tests/image_header_vectors.h` is older than '
                             '`tools/image_header.py`',
                       'es': 'Las copias de una fuente que comparten los tres cargadores se han separado, o `tests/image_header_vectors.h` es más viejo que '
                             '`tools/image_header.py`',
                       'de': 'Die Kopien einer Quelle, die die drei Bootloader teilen, sind auseinandergelaufen, oder `tests/image_header_vectors.h` ist älter als '
                             '`tools/image_header.py`',
                       'fr': "Les copies d'une source que partagent les trois chargeurs ont divergé, ou `tests/image_header_vectors.h` est plus ancien que "
                             '`tools/image_header.py`',
                       'it': 'Le copie di un sorgente condiviso dai tre bootloader sono divergenti, oppure `tests/image_header_vectors.h` è più vecchio di '
                             '`tools/image_header.py`',
                       'ja': '3 つのブートローダーが共有するソースのコピーがずれたか、`tests/image_header_vectors.h` が `tools/image_header.py` より古い',
                       'zh': '三个引导程序共用的某个源文件的副本已出现差异，或 `tests/image_header_vectors.h` 比 `tools/image_header.py` 旧',
                       'pt': 'As cópias de uma fonte que os três carregadores partilham afastaram-se, ou `tests/image_header_vectors.h` é mais antigo do que '
                             '`tools/image_header.py`'},
                      {'en': 'Run `python tools/gen_image_header_vectors.py` and `python -m unittest discover -s tests` to see which copy differs',
                       'es': 'Ejecuta `python tools/gen_image_header_vectors.py` y `python -m unittest discover -s tests` para ver qué copia difiere',
                       'de': 'Führe `python tools/gen_image_header_vectors.py` und `python -m unittest discover -s tests` aus, um zu sehen, welche Kopie abweicht',
                       'fr': 'Lancez `python tools/gen_image_header_vectors.py` et `python -m unittest discover -s tests` pour voir quelle copie diffère',
                       'it': 'Esegui `python tools/gen_image_header_vectors.py` e `python -m unittest discover -s tests` per vedere quale copia differisce',
                       'ja': '`python tools/gen_image_header_vectors.py` と `python -m unittest discover -s tests` を実行して、どのコピーが違うかを確認する',
                       'zh': '运行 `python tools/gen_image_header_vectors.py` 和 `python -m unittest discover -s tests`，看看是哪份副本不同',
                       'pt': 'Execute `python tools/gen_image_header_vectors.py` e `python -m unittest discover -s tests` para ver que cópia difere'}]],
 'roadmap': {'en': 'What exists today is limited to the three bootloaders, the CM4 and G474 communication applications and the CM5-side SPI bridge; the rest of the specification is design. No custom board has been populated or tested, the two board folders hold no schematic yet, and the applications are FreeRTOS smoke tests that toggle a pin, not the motion, vision and relay firmware. The bootloaders and the bridge are tested on a host computer; the firmware has been tried on a bench with Nucleo/G474 boards, with no board of this design populated.',
             'es': 'Lo que existe hoy se limita a los tres cargadores de arranque, las aplicaciones de comunicación de la CM4 y la G474 y el puente SPI del lado de la CM5; el resto de la especificación es diseño. No se ha montado ni probado ninguna placa propia, las dos carpetas de placa aún no tienen esquema, y las aplicaciones son pruebas de humo de FreeRTOS que conmutan un pin, no el firmware de movimiento, visión y relé. Los cargadores y el puente se prueban en un ordenador anfitrión; el firmware se ha probado en banco con placas Nucleo/G474, sin ninguna placa de este diseño montada.',
             'de': 'Was es heute gibt, beschränkt sich auf die drei Bootloader, die Kommunikationsanwendungen von CM4 und G474 und die SPI-Brücke auf der CM5-Seite; der Rest der Spezifikation ist Entwurf. Keine eigene Platine wurde bestückt oder getestet, die beiden Platinenordner enthalten noch keinen Schaltplan, und die Anwendungen sind FreeRTOS-Rauchtests, die einen Pin schalten, nicht die Bewegungs-, Vision- und Relay-Firmware. Bootloader und Brücke werden auf einem Host-Rechner getestet; die Firmware wurde auf dem Prüfstand mit Nucleo/G474-Platinen erprobt, ohne dass eine Platine dieses Entwurfs bestückt ist.',
             'fr': "Ce qui existe aujourd'hui se limite aux trois chargeurs d'amorçage, aux applications de communication CM4 et G474 et au pont SPI côté CM5 ; le reste de la spécification est de la conception. Aucune carte propre n'a été assemblée ni testée, les deux dossiers de carte ne contiennent pas encore de schéma, et les applications sont des tests de fumée FreeRTOS qui basculent une broche, pas le firmware de mouvement, de vision et de relais. Les chargeurs et le pont sont testés sur un ordinateur hôte ; le firmware a été essayé sur banc avec des cartes Nucleo/G474, sans qu'aucune carte de cette conception soit assemblée.",
             'it': 'Ciò che esiste oggi si limita ai tre bootloader, alle applicazioni di comunicazione di CM4 e G474 e al bridge SPI lato CM5; il resto della specifica è progetto. Nessuna scheda propria è stata assemblata o provata, le due cartelle di scheda non contengono ancora uno schema, e le applicazioni sono smoke test FreeRTOS che commutano un pin, non il firmware di movimento, visione e relay. Bootloader e bridge sono provati su un computer host; il firmware è stato provato al banco con schede Nucleo/G474, senza alcuna scheda di questo progetto assemblata.',
             'ja': '現時点で存在するのは、3 つのブートローダー、CM4 と G474 の通信アプリケーション、CM5 側の SPI ブリッジだけで、仕様の残りは設計です。独自基板は実装も試験もされておらず、2 つの基板フォルダーにはまだ回路図がなく、アプリケーションは動作・ビジョン・リレーのファームウェアではなく、ピンを切り替えるだけの FreeRTOS スモークテストです。ブートローダーとブリッジはホストコンピューターで試験しています。ファームウェアは Nucleo/G474 ボードを使ってベンチで試しましたが、この設計の基板は一枚も実装していません。',
             'zh': '目前已有的仅限于三个引导程序、CM4 和 G474 的通信应用以及 CM5 一侧的 SPI 桥；规格的其余部分都是设计。尚未装配或测试任何自制电路板，两个电路板文件夹还没有原理图，应用是只切换一个引脚的 FreeRTOS 冒烟测试，而不是运动、视觉和中继固件。引导程序和桥在主机上测试；固件已在试验台上用 Nucleo/G474 开发板试过，本设计的电路板尚未装配。',
             'pt': 'O que existe hoje limita-se aos três carregadores de arranque, às aplicações de comunicação da CM4 e da G474 e à ponte SPI do lado da CM5; o resto da especificação é desenho. Nenhuma placa própria foi montada ou testada, as duas pastas de placa ainda não têm esquema, e as aplicações são testes de fumo FreeRTOS que comutam um pino, não o firmware de movimento, visão e relé. Os carregadores e a ponte são testados num computador anfitrião; o firmware foi experimentado em bancada com placas Nucleo/G474, sem nenhuma placa deste desenho montada.'}}


def EXTRA(lg):
    out = {}
    sec = EXTRAS.get("security")
    if sec:
        out["security"] = K.table(lg, "threat", sec["rows"]) + ("\n\n" + K.pick(sec["never"], lg) if sec.get("never") else "")
    cfg = EXTRAS.get("configuration")
    if cfg:
        out["configuration"] = (K.pick(cfg["intro"], lg) + "\n\n" if cfg.get("intro") else "") + K.table(lg, "config", cfg["rows"])
    trb = EXTRAS.get("troubleshooting")
    if trb:
        out["troubleshooting"] = K.table(lg, "trouble", trb)
    be = EXTRAS.get("build_extra")
    if be:
        out["_build_extra"] = K.pick(be, lg)
    ov = EXTRAS.get("overview")
    if ov:
        out["overview"] = K.pick(ov, lg)
    rdm = EXTRAS.get("roadmap")
    if rdm:
        out["roadmap"] = K.pick(rdm, lg)
    itf = EXTRAS.get("interfaces")
    if itf:
        out["interfaces"] = K.table(lg, itf["head"], itf["rows"]) if isinstance(itf["head"], str) else K.table(lg, [K.pick(h, lg) for h in itf["head"]], itf["rows"])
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
    extra = EXTRA(lg)
    if ctx.has(lg, "structure_note"):
        body["structure"] = ctx.v(lg, "structure_note")
    for key in ("interfaces", "configuration", "troubleshooting", "security"):
        if ctx.has(lg, key):
            extra[key] = ctx.v(lg, key) + (("\n\n" + extra[key]) if key in extra else "")
    be = extra.pop("_build_extra", None)
    if be:
        body["build"] = body.get("build", "") + "\n\n" + be
    body.update(extra)
    return body
