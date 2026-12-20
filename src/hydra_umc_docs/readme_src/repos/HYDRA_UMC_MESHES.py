# HYDRA-UMC-DOCS - readme_src/repos/HYDRA_UMC_MESHES.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""What is specific to the README of HYDRA-UMC-MESHES."""
from __future__ import annotations

from ... import readme_kit as K
from ...readme_kit import P, code, pick

ICON = '🧊'
COMMENT = 'The shared 3D meshes of STUDIO and SUITE, published once'
BADGES = [('Language', 'Python%203.12%2B', 'blue'), ('Data', 'STL%20%7C%20GLB', 'blueviolet'), ('Integrity', 'SHA--256', '2ea44f')]
NO_UI = True
OWN_PROSE = ('overview', 'roadmap')  # written in this file, not read from prose files

OVERVIEW = P(
    "**HYDRA-UMC-MESHES** is the home of the shared 3D meshes (STL and GLB) of the HYDRA-UMC desktop and web apps. The meshes are published once as a release package instead of being copied into each repository: the release `meshes-1` carries `hydra-umc-meshes-1.tgz`, an archive with every distinct mesh stored once. This repository holds only the manifest (`meshes.pack.json`), which lists the SHA-256 and the size of the archive and of each file, the checksum file (`SHA256SUMS.txt`) and the tool that checks that both agree.",
    "**HYDRA-UMC-MESHES** es el hogar de las mallas 3D compartidas (STL y GLB) de las aplicaciones de escritorio y web de HYDRA-UMC. Las mallas se publican una sola vez como paquete de una release en lugar de copiarse en cada repositorio: la release `meshes-1` lleva `hydra-umc-meshes-1.tgz`, un archivo con cada malla distinta guardada una sola vez. Este repositorio solo guarda el manifiesto (`meshes.pack.json`), que lista el SHA-256 y el tamaño del archivo y de cada fichero, el fichero de sumas (`SHA256SUMS.txt`) y la herramienta que comprueba que ambos coinciden.",
    "**HYDRA-UMC-MESHES** ist die Heimat der gemeinsamen 3D-Meshes (STL und GLB) der Desktop- und Web-Apps von HYDRA-UMC. Die Meshes werden einmal als Release-Paket veröffentlicht, statt in jedes Repository kopiert zu werden: Das Release `meshes-1` enthält `hydra-umc-meshes-1.tgz`, ein Archiv, in dem jedes verschiedene Mesh nur einmal liegt. Dieses Repository enthält nur das Manifest (`meshes.pack.json`) mit dem SHA-256 und der Größe des Archivs und jeder Datei, die Prüfsummendatei (`SHA256SUMS.txt`) und das Werkzeug, das prüft, dass beide übereinstimmen.",
    "**HYDRA-UMC-MESHES** est le foyer des maillages 3D partagés (STL et GLB) des applications de bureau et web de HYDRA-UMC. Les maillages sont publiés une seule fois comme paquet d'une release au lieu d'être copiés dans chaque dépôt : la release `meshes-1` porte `hydra-umc-meshes-1.tgz`, une archive où chaque maillage distinct est stocké une seule fois. Ce dépôt ne contient que le manifeste (`meshes.pack.json`), qui liste le SHA-256 et la taille de l'archive et de chaque fichier, le fichier de sommes (`SHA256SUMS.txt`) et l'outil qui vérifie que les deux concordent.",
    "**HYDRA-UMC-MESHES** è la casa delle mesh 3D condivise (STL e GLB) delle app desktop e web di HYDRA-UMC. Le mesh sono pubblicate una sola volta come pacchetto di una release invece di essere copiate in ogni repository: la release `meshes-1` porta `hydra-umc-meshes-1.tgz`, un archivio con ogni mesh distinta memorizzata una sola volta. Questo repository contiene solo il manifesto (`meshes.pack.json`), che elenca lo SHA-256 e la dimensione dell'archivio e di ogni file, il file delle somme (`SHA256SUMS.txt`) e lo strumento che verifica che i due concordino.",
    "**HYDRA-UMC-MESHES** は、HYDRA-UMC のデスクトップアプリと Web アプリが共有する 3D メッシュ（STL と GLB）の置き場です。メッシュは各リポジトリにコピーせず、リリースのパッケージとして一度だけ公開します。リリース `meshes-1` には `hydra-umc-meshes-1.tgz` が付いており、異なるメッシュを一つずつだけ収めたアーカイブです。このリポジトリが持つのは、アーカイブと各ファイルの SHA-256 とサイズを並べたマニフェスト（`meshes.pack.json`）、チェックサムファイル（`SHA256SUMS.txt`）、そして両者が一致するかを調べるツールだけです。",
    "**HYDRA-UMC-MESHES** 是 HYDRA-UMC 桌面应用和 Web 应用所共用的 3D 网格（STL 和 GLB）的存放处。网格不再复制到每个仓库，而是作为发布包只发布一次：发布 `meshes-1` 附带 `hydra-umc-meshes-1.tgz`，该压缩包中每个不同的网格只存一份。本仓库只保存清单（`meshes.pack.json`，列出压缩包和每个文件的 SHA-256 与大小）、校验和文件（`SHA256SUMS.txt`），以及检查两者是否一致的工具。",
    "O **HYDRA-UMC-MESHES** é a casa das malhas 3D partilhadas (STL e GLB) das aplicações de secretária e web do HYDRA-UMC. As malhas são publicadas uma só vez como pacote de uma release, em vez de copiadas para cada repositório: a release `meshes-1` leva `hydra-umc-meshes-1.tgz`, um arquivo com cada malha distinta guardada uma só vez. Este repositório guarda apenas o manifesto (`meshes.pack.json`), que lista o SHA-256 e o tamanho do arquivo e de cada ficheiro, o ficheiro de somas (`SHA256SUMS.txt`) e a ferramenta que verifica que ambos coincidem.",
)

ROLE = P(
    "**HYDRA-UMC-MESHES** is the single place where the meshes of the family live. HYDRA-UMC-STUDIO and HYDRA-UMC-SUITE download the package on demand and verify every file against the manifest before writing anything (https only, hash checked, paths confined to the target folder). The repository has no runtime of its own and nothing in it runs on hardware.",
    "**HYDRA-UMC-MESHES** es el único lugar donde viven las mallas de la familia. HYDRA-UMC-STUDIO y HYDRA-UMC-SUITE descargan el paquete cuando lo necesitan y verifican cada fichero contra el manifiesto antes de escribir nada (solo https, hash comprobado, rutas confinadas a la carpeta de destino). El repositorio no tiene un entorno de ejecución propio y nada de lo que contiene se ejecuta en hardware.",
    "**HYDRA-UMC-MESHES** ist der einzige Ort, an dem die Meshes der Familie liegen. HYDRA-UMC-STUDIO und HYDRA-UMC-SUITE laden das Paket bei Bedarf herunter und prüfen jede Datei gegen das Manifest, bevor sie etwas schreiben (nur https, Hash geprüft, Pfade auf den Zielordner beschränkt). Das Repository hat keine eigene Laufzeit, und nichts darin läuft auf Hardware.",
    "**HYDRA-UMC-MESHES** est l'unique endroit où vivent les maillages de la famille. HYDRA-UMC-STUDIO et HYDRA-UMC-SUITE téléchargent le paquet à la demande et vérifient chaque fichier d'après le manifeste avant d'écrire quoi que ce soit (https seulement, hachage vérifié, chemins confinés au dossier cible). Le dépôt n'a pas d'exécution propre et rien de ce qu'il contient ne tourne sur du matériel.",
    "**HYDRA-UMC-MESHES** è l'unico posto in cui vivono le mesh della famiglia. HYDRA-UMC-STUDIO e HYDRA-UMC-SUITE scaricano il pacchetto su richiesta e verificano ogni file rispetto al manifesto prima di scrivere qualsiasi cosa (solo https, hash verificato, percorsi confinati alla cartella di destinazione). Il repository non ha un runtime proprio e nulla di ciò che contiene gira su hardware.",
    "**HYDRA-UMC-MESHES** は、ファミリーのメッシュが置かれる唯一の場所です。HYDRA-UMC-STUDIO と HYDRA-UMC-SUITE は必要なときにパッケージをダウンロードし、何かを書き込む前にすべてのファイルをマニフェストと照合します（https のみ、ハッシュを確認、パスは保存先フォルダー内に限定）。このリポジトリ自体には実行環境がなく、中身はどれもハードウェア上では動きません。",
    "**HYDRA-UMC-MESHES** 是本系列所有网格的唯一存放处。HYDRA-UMC-STUDIO 和 HYDRA-UMC-SUITE 按需下载该包，并在写入任何内容之前，对照清单检查每一个文件（仅限 https，校验哈希，路径限制在目标文件夹内）。本仓库没有自己的运行时，其中的任何内容都不在硬件上运行。",
    "O **HYDRA-UMC-MESHES** é o único lugar onde vivem as malhas da família. O HYDRA-UMC-STUDIO e o HYDRA-UMC-SUITE descarregam o pacote quando precisam e verificam cada ficheiro contra o manifesto antes de escreverem seja o que for (apenas https, hash verificado, caminhos confinados à pasta de destino). O repositório não tem um ambiente de execução próprio e nada do que contém corre em hardware.",
)

QUICK_INTRO = P(
    "Requires Python 3.12 or newer; the check uses only the standard library.",
    "Requiere Python 3.12 o superior; la comprobación solo usa la biblioteca estándar.",
    "Benötigt Python 3.12 oder neuer; die Prüfung nutzt nur die Standardbibliothek.",
    "Nécessite Python 3.12 ou plus récent ; la vérification n'utilise que la bibliothèque standard.",
    "Richiede Python 3.12 o successivo; il controllo usa solo la libreria standard.",
    "Python 3.12 以上が必要です。検査は標準ライブラリだけを使います。",
    "需要 Python 3.12 或更高版本；检查只使用标准库。",
    "Requer Python 3.12 ou superior; a verificação usa apenas a biblioteca padrão.",
)

QUICK = [
    ("python tools/verify_pack.py", P(
        "the manifest and the checksum file agree",
        "el manifiesto y el fichero de sumas coinciden",
        "Manifest und Prüfsummendatei stimmen überein",
        "le manifeste et le fichier de sommes concordent",
        "il manifesto e il file delle somme concordano",
        "マニフェストとチェックサムファイルが一致する",
        "清单与校验和文件一致",
        "o manifesto e o ficheiro de somas coincidem")),
    ("python tools/verify_pack.py --archive hydra-umc-meshes-1.tgz", P(
        "a downloaded archive against the manifest",
        "un archivo descargado contra el manifiesto",
        "ein heruntergeladenes Archiv gegen das Manifest",
        "une archive téléchargée contre le manifeste",
        "un archivio scaricato rispetto al manifesto",
        "ダウンロードしたアーカイブをマニフェストと照合",
        "对照清单检查已下载的压缩包",
        "um arquivo descarregado contra o manifesto")),
    ("python tools/verify_pack.py --archive-members hydra-umc-meshes-1.tgz", P(
        "every member of the archive, before anything is unpacked",
        "cada miembro del archivo, antes de desempaquetar nada",
        "jedes Element des Archivs, bevor etwas entpackt wird",
        "chaque membre de l'archive, avant de décompresser quoi que ce soit",
        "ogni membro dell'archivio, prima di estrarre qualsiasi cosa",
        "何かを展開する前に、アーカイブのすべてのメンバーを検査",
        "在解压任何内容之前检查压缩包的每个成员",
        "cada membro do arquivo, antes de descompactar seja o que for")),
    ("python tools/verify_pack.py --extracted DIR", P(
        "the folder the archive was unpacked into",
        "la carpeta donde se desempaquetó el archivo",
        "der Ordner, in den das Archiv entpackt wurde",
        "le dossier où l'archive a été décompressée",
        "la cartella in cui è stato estratto l'archivio",
        "アーカイブの展開先フォルダー",
        "压缩包被解压到的文件夹",
        "a pasta onde o arquivo foi descompactado")),
]

QUICK_AFTER = P(
    "To compare by hand, the SHA-256 of the downloaded file must be the one in `SHA256SUMS.txt`:",
    "Para comparar a mano, el SHA-256 del fichero descargado debe ser el de `SHA256SUMS.txt`:",
    "Zum Vergleich von Hand muss der SHA-256 der heruntergeladenen Datei dem in `SHA256SUMS.txt` entsprechen:",
    "Pour comparer à la main, le SHA-256 du fichier téléchargé doit être celui de `SHA256SUMS.txt` :",
    "Per confrontare a mano, lo SHA-256 del file scaricato deve essere quello di `SHA256SUMS.txt`:",
    "手作業で比較するときは、ダウンロードしたファイルの SHA-256 が `SHA256SUMS.txt` のものと一致している必要があります。",
    "手动比对时，已下载文件的 SHA-256 必须与 `SHA256SUMS.txt` 中的一致：",
    "Para comparar à mão, o SHA-256 do ficheiro descarregado tem de ser o de `SHA256SUMS.txt`:",
)

TESTING = P(
    "{n} automated tests run with `python -m pytest tests -q`. They make real archives from a generator with a fixed seed, damage the manifest and the archives one way at a time and require every damage to be named; they need no hardware and no network. The workflow \"Package tests\" runs them on every change under line and branch coverage and holds a floor of 95 % on `tools/verify_pack.py`, and the CI baseline runs `python tools/verify_pack.py` on the real manifest.",
    "{n} pruebas automáticas se ejecutan con `python -m pytest tests -q`. Fabrican archivos reales con un generador de semilla fija, dañan el manifiesto y los archivos de una sola forma cada vez y exigen que cada daño se nombre; no necesitan hardware ni red. El workflow «Package tests» las ejecuta en cada cambio con cobertura de líneas y ramas y mantiene un mínimo del 95 % en `tools/verify_pack.py`, y la base del CI ejecuta `python tools/verify_pack.py` sobre el manifiesto real.",
    "{n} automatische Tests laufen mit `python -m pytest tests -q`. Sie erzeugen echte Archive mit einem Generator mit festem Seed, beschädigen Manifest und Archive jeweils auf eine Weise und verlangen, dass jeder Schaden benannt wird; sie brauchen weder Hardware noch Netz. Der Workflow „Package tests“ führt sie bei jeder Änderung mit Zeilen- und Zweigabdeckung aus und hält eine Untergrenze von 95 % für `tools/verify_pack.py`; die CI-Basis führt `python tools/verify_pack.py` auf dem echten Manifest aus.",
    "{n} tests automatiques s'exécutent avec `python -m pytest tests -q`. Ils fabriquent de vraies archives avec un générateur à graine fixe, abîment le manifeste et les archives d'une seule façon à la fois et exigent que chaque dommage soit nommé ; ils n'ont besoin ni de matériel ni de réseau. Le workflow « Package tests » les exécute à chaque changement avec couverture de lignes et de branches et tient un plancher de 95 % sur `tools/verify_pack.py`, et la base du CI exécute `python tools/verify_pack.py` sur le vrai manifeste.",
    "{n} test automatici si eseguono con `python -m pytest tests -q`. Creano archivi reali con un generatore a seme fisso, danneggiano il manifesto e gli archivi in un solo modo alla volta e richiedono che ogni danno venga nominato; non richiedono né hardware né rete. Il workflow «Package tests» li esegue a ogni modifica con copertura di righe e rami e mantiene una soglia minima del 95 % su `tools/verify_pack.py`, e la base della CI esegue `python tools/verify_pack.py` sul manifesto reale.",
    "`python -m pytest tests -q` で自動テスト {n} 件を実行します。シード固定のジェネレーターで本物のアーカイブを作り、マニフェストとアーカイブを一度に一通りずつ壊して、壊れた箇所がすべて指摘されることを求めます。ハードウェアもネットワークも不要です。ワークフロー「Package tests」は変更のたびに行・分岐カバレッジ付きでこれを実行し、`tools/verify_pack.py` に 95 % の下限を課します。CI の基本検査は本物のマニフェストに対して `python tools/verify_pack.py` を実行します。",
    "运行 `python -m pytest tests -q` 会执行 {n} 个自动测试。它们用固定种子的生成器制作真实的压缩包，每次以一种方式破坏清单和压缩包，并要求每一种破坏都被指出；不需要硬件，也不需要网络。工作流“Package tests”在每次改动时按行和分支覆盖率运行它们，并对 `tools/verify_pack.py` 保持 95 % 的下限；CI 基线则对真实清单运行 `python tools/verify_pack.py`。",
    "{n} testes automáticos correm com `python -m pytest tests -q`. Fabricam arquivos reais com um gerador de semente fixa, danificam o manifesto e os arquivos de uma só maneira de cada vez e exigem que cada dano seja nomeado; não precisam de hardware nem de rede. O workflow «Package tests» corre-os a cada alteração com cobertura de linhas e de ramos e mantém um mínimo de 95 % em `tools/verify_pack.py`, e a base do CI executa `python tools/verify_pack.py` sobre o manifesto real.",
)

ROADMAP_ITEMS = P(
    "* The download of the package from the real release by the apps has not been run: the evidence level is `simulator`, from a download that fails in every way a download fails.\n* The repository holds the manifest and its checksums, not the meshes: they live only in the release package.",
    "* La descarga del paquete desde la release real por las aplicaciones no se ha ejecutado: el nivel de evidencia es `simulator`, a partir de una descarga que falla de todas las maneras en que falla una descarga.\n* El repositorio guarda el manifiesto y sus sumas, no las mallas: estas viven solo en el paquete de la release.",
    "* Der Download des Pakets aus dem echten Release durch die Apps wurde nicht ausgeführt: Die Evidenzstufe ist `simulator`, aus einem Download, der auf jede Weise scheitert, auf die ein Download scheitert.\n* Das Repository enthält das Manifest und seine Prüfsummen, nicht die Meshes: Diese liegen nur im Release-Paket.",
    "* Le téléchargement du paquet depuis la vraie release par les applications n'a pas été exécuté : le niveau de preuve est `simulator`, issu d'un téléchargement qui échoue de toutes les façons dont un téléchargement échoue.\n* Le dépôt contient le manifeste et ses sommes, pas les maillages : ils ne vivent que dans le paquet de la release.",
    "* Il download del pacchetto dalla release reale da parte delle app non è stato eseguito: il livello di evidenza è `simulator`, da un download che fallisce in tutti i modi in cui un download può fallire.\n* Il repository contiene il manifesto e le sue somme, non le mesh: queste vivono solo nel pacchetto della release.",
    "* アプリが実際のリリースからパッケージをダウンロードする動作は実行していません。エビデンスのレベルは `simulator` で、ダウンロードが起こりうるあらゆる形で失敗するシミュレーションに基づきます。\n* このリポジトリが持つのはマニフェストとそのチェックサムだけで、メッシュ自体はリリースのパッケージにのみあります。",
    "* 应用从真实发布下载该包的流程尚未运行：证据级别为 `simulator`，来自一个以下载可能失败的各种方式而失败的模拟下载。\n* 本仓库保存清单及其校验和，而不保存网格：网格只存在于发布包中。",
    "* A descarga do pacote a partir da release real pelas aplicações não foi executada: o nível de evidência é `simulator`, a partir de uma descarga que falha de todas as maneiras em que uma descarga falha.\n* O repositório guarda o manifesto e as suas somas, não as malhas: estas vivem apenas no pacote da release.",
)

CONTRIB = P(
    ["Before a pull request run `python tools/verify_pack.py` and `python -m pytest tests -q`: both must pass. Do not change a mesh in this repository; the meshes are in the release package.",
     "The eight READMEs are written from one source in HYDRA-UMC-DOCS; do not edit them by hand. Change the source and write them again with `tools/make_readmes.py`.",
     "Do not state in a README what has not run: say \"simulated\" or \"not tried on hardware\" where that is the truth.",
     "See [CONTRIBUTING.md](CONTRIBUTING.md), the [code of conduct](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) and [SUPPORT.md](SUPPORT.md)."],
    ["Antes de un pull request ejecuta `python tools/verify_pack.py` y `python -m pytest tests -q`: ambos deben pasar. No cambies una malla en este repositorio; las mallas están en el paquete de la release.",
     "Los ocho README se escriben desde una sola fuente en HYDRA-UMC-DOCS; no los edites a mano. Cambia la fuente y vuelve a escribirlos con `tools/make_readmes.py`.",
     "No afirmes en un README lo que no se ha ejecutado: di «simulado» o «sin probar en hardware» cuando esa sea la verdad.",
     "Mira [CONTRIBUTING.md](CONTRIBUTING.md), el [código de conducta](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) y [SUPPORT.md](SUPPORT.md)."],
    ["Führe vor einem Pull Request `python tools/verify_pack.py` und `python -m pytest tests -q` aus: Beides muss bestehen. Ändere in diesem Repository kein Mesh; die Meshes liegen im Release-Paket.",
     "Die acht READMEs entstehen aus einer einzigen Quelle in HYDRA-UMC-DOCS; bearbeite sie nicht von Hand. Ändere die Quelle und schreibe sie mit `tools/make_readmes.py` neu.",
     "Behaupte in einer README nichts, was nicht gelaufen ist: Schreibe „simuliert“ oder „nicht auf Hardware erprobt“, wo das stimmt.",
     "Siehe [CONTRIBUTING.md](CONTRIBUTING.md), den [Verhaltenskodex](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) und [SUPPORT.md](SUPPORT.md)."],
    ["Avant une pull request, exécutez `python tools/verify_pack.py` et `python -m pytest tests -q` : les deux doivent réussir. Ne modifiez pas un maillage dans ce dépôt ; les maillages sont dans le paquet de la release.",
     "Les huit README sont écrits à partir d'une seule source dans HYDRA-UMC-DOCS ; ne les modifiez pas à la main. Changez la source et réécrivez-les avec `tools/make_readmes.py`.",
     "N'affirmez pas dans un README ce qui n'a pas tourné : écrivez « simulé » ou « non essayé sur matériel » quand c'est la vérité.",
     "Voir [CONTRIBUTING.md](CONTRIBUTING.md), le [code de conduite](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) et [SUPPORT.md](SUPPORT.md)."],
    ["Prima di una pull request esegui `python tools/verify_pack.py` e `python -m pytest tests -q`: entrambi devono passare. Non modificare una mesh in questo repository; le mesh sono nel pacchetto della release.",
     "Gli otto README sono scritti da un'unica sorgente in HYDRA-UMC-DOCS; non modificarli a mano. Cambia la sorgente e riscrivili con `tools/make_readmes.py`.",
     "Non affermare in un README ciò che non è stato eseguito: scrivi «simulato» o «non provato su hardware» quando è la verità.",
     "Vedi [CONTRIBUTING.md](CONTRIBUTING.md), il [codice di condotta](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) e [SUPPORT.md](SUPPORT.md)."],
    ["プルリクエストの前に `python tools/verify_pack.py` と `python -m pytest tests -q` を実行してください。どちらも成功する必要があります。このリポジトリではメッシュを変更しないでください。メッシュはリリースのパッケージにあります。",
     "8 つの README は HYDRA-UMC-DOCS にある一つのソースから書き出されます。手で編集せず、ソースを変更して `tools/make_readmes.py` で書き直してください。",
     "実行していないことを README に書かないでください。事実であれば「シミュレーション」や「ハードウェアでは未検証」と書いてください。",
     "[CONTRIBUTING.md](CONTRIBUTING.md)、[行動規範](CODE_OF_CONDUCT.md)、[SECURITY.md](SECURITY.md)、[SUPPORT.md](SUPPORT.md) を参照してください。"],
    ["提交拉取请求之前，请运行 `python tools/verify_pack.py` 和 `python -m pytest tests -q`：两者都必须通过。不要在本仓库中修改网格；网格在发布包中。",
     "八个 README 由 HYDRA-UMC-DOCS 中的同一个源生成；不要手动编辑。修改源，然后用 `tools/make_readmes.py` 重新生成。",
     "不要在 README 中写尚未运行过的内容：属实时请写“模拟”或“尚未在硬件上试过”。",
     "参见 [CONTRIBUTING.md](CONTRIBUTING.md)、[行为准则](CODE_OF_CONDUCT.md)、[SECURITY.md](SECURITY.md) 和 [SUPPORT.md](SUPPORT.md)。"],
    ["Antes de um pull request execute `python tools/verify_pack.py` e `python -m pytest tests -q`: ambos têm de passar. Não altere uma malha neste repositório; as malhas estão no pacote da release.",
     "Os oito README são escritos a partir de uma única fonte no HYDRA-UMC-DOCS; não os edite à mão. Altere a fonte e volte a escrevê-los com `tools/make_readmes.py`.",
     "Não afirme num README o que não foi executado: diga «simulado» ou «não experimentado em hardware» quando for a verdade.",
     "Veja [CONTRIBUTING.md](CONTRIBUTING.md), o [código de conduta](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) e [SUPPORT.md](SUPPORT.md)."],
)


def BODY(lg, ctx):
    return {
        "overview": pick(OVERVIEW, lg),
        "role": pick(ROLE, lg),
        "architecture": K.arch(lg, "HYDRA-UMC-MESHES architecture"),
        "quickstart": "\n\n".join([
            pick(QUICK_INTRO, lg),
            code(lg, [(cmd, note) for cmd, note in QUICK], "bash"),
            pick(QUICK_AFTER, lg),
            "```\n" + (ctx.repo / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()[0].strip() + "\n```",
        ]),
        "testing": pick(TESTING, lg).replace("{n}", str(ctx.tests)),
        "roadmap": K.LIMITS[lg] + "\n\n" + pick(ROADMAP_ITEMS, lg),
        "related": ctx.v(lg, "related"),
    }


def CONTRIBUTING(lg):
    return pick(CONTRIB, lg)
