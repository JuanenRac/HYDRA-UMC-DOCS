# HYDRA-UMC-DOCS - readme_src/repos/HYDRA_UMC_SWARM_SYNC.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""What is specific to the README of HYDRA-UMC-SWARM-SYNC."""
from __future__ import annotations

from .. import service_kit as S

ICON = '🐝'
COMMENT = 'CRDT state reconciliation for the swarm'
BADGES = [('Protocol', 'CRDT%20%2F%20Lamport', 'orange')]
NO_UI = True

SPEC = {
    "stack": "rust",
    "req": "2021",
    "quick": [
        [
            "./build.sh",
            "Linux, macOS (build.bat on Windows)"
        ],
        "./run.sh scenarios/example.json",
        "./run.sh serve --port 8112 --state-file data/state.json"
    ],
    "test_cmd": "cargo test",
    "alt": "HYDRA-UMC-SWARM-SYNC architecture",
    "role": {
        "en": "**HYDRA-UMC-SWARM-SYNC** merges the views of the swarm that each cell holds into one result that does not depend on the order of the merge: a last-writer-wins map with a Lamport logical clock. It runs from a scenario file or as a small HTTP node that keeps its state on disk and can gossip with peers; it is not a hardware time source.",
        "es": "**HYDRA-UMC-SWARM-SYNC** fusiona las vistas del enjambre que tiene cada celda en un resultado que no depende del orden de la fusión: un mapa de último escritor gana con un reloj lógico de Lamport. Funciona con un fichero de escenario o como un pequeño nodo HTTP que guarda su estado en disco y puede conversar con pares; no es una fuente horaria de hardware.",
        "de": "**HYDRA-UMC-SWARM-SYNC** führt die Sicht auf den Schwarm, die jede Zelle hat, zu einem Ergebnis zusammen, das nicht von der Reihenfolge der Zusammenführung abhängt: eine Last-Writer-Wins-Map mit einer logischen Lamport-Uhr. Er läuft mit einer Szenariodatei oder als kleiner HTTP-Knoten, der seinen Zustand auf der Platte hält und mit Nachbarn tratschen kann; er ist keine Hardware-Zeitquelle.",
        "fr": "**HYDRA-UMC-SWARM-SYNC** fusionne les vues de l'essaim que chaque cellule détient en un résultat qui ne dépend pas de l'ordre de la fusion : une carte « dernier écrivain gagne » avec une horloge logique de Lamport. Il fonctionne avec un fichier de scénario ou comme un petit nœud HTTP qui garde son état sur disque et peut dialoguer avec des pairs ; ce n'est pas une source de temps matérielle.",
        "it": "**HYDRA-UMC-SWARM-SYNC** fonde le viste dello sciame che ogni cella possiede in un risultato che non dipende dall'ordine della fusione: una mappa «l'ultimo scrittore vince» con un orologio logico di Lamport. Funziona con un file di scenario o come un piccolo nodo HTTP che conserva lo stato su disco e può dialogare con i pari; non è una sorgente oraria hardware.",
        "ja": "**HYDRA-UMC-SWARM-SYNC** は、各セルが持つスウォームの見え方を、マージの順序に依存しない 1 つの結果に統合します。Lamport 論理時計を使った last-writer-wins マップです。シナリオファイルから、または状態をディスクに保持してピアとゴシップできる小さな HTTP ノードとして動作します。ハードウェアの時刻源ではありません。",
        "zh": "**HYDRA-UMC-SWARM-SYNC** 把每个单元持有的群体视图合并成一个与合并顺序无关的结果：带 Lamport 逻辑时钟的“后写者获胜”映射。它可以用场景文件运行，也可以作为把状态保存在磁盘上、能与对等节点交换信息的小型 HTTP 节点运行；它不是硬件时间源。",
        "pt": "O **HYDRA-UMC-SWARM-SYNC** funde as vistas do enxame que cada célula tem num resultado que não depende da ordem da fusão: um mapa em que o último escritor ganha, com um relógio lógico de Lamport. Funciona com um ficheiro de cenário ou como um pequeno nó HTTP que guarda o seu estado em disco e pode trocar informação com pares; não é uma fonte de tempo por hardware."
    }
}


from ... import readme_kit as K

EXTRAS = {'security': {'rows': [[{'en': "A machine on the network rewrites the swarm's view of itself",
                         'es': 'Una máquina de la red reescribe la visión que el enjambre tiene de sí mismo',
                         'de': 'Ein Rechner im Netz schreibt die Sicht des Schwarms auf sich selbst um',
                         'fr': "Une machine du réseau réécrit la vue que l'essaim a de lui-même",
                         'it': 'Una macchina della rete riscrive la visione che lo sciame ha di sé',
                         'ja': 'ネットワーク上のマシンがスウォーム自身の見え方を書き換える',
                         'zh': '网络上的某台机器改写群体对自身的视图',
                         'pt': 'Uma máquina da rede reescreve a visão que o enxame tem de si'},
                        {'en': '`serve` refuses to listen on a non-loopback address without `SWARM_SYNC_SHARED_SECRET` (exit code 2); `--allow-anonymous` is an explicit '
                               'lab choice',
                         'es': '`serve` se niega a escuchar en una dirección que no sea de bucle local sin `SWARM_SYNC_SHARED_SECRET` (código de salida 2); '
                               '`--allow-anonymous` es una decisión explícita de laboratorio',
                         'de': '`serve` weigert sich, auf einer Nicht-Loopback-Adresse ohne `SWARM_SYNC_SHARED_SECRET` zu lauschen (Exit-Code 2); `--allow-anonymous` '
                               'ist eine ausdrückliche Laborentscheidung',
                         'fr': "`serve` refuse d'écouter sur une adresse non locale sans `SWARM_SYNC_SHARED_SECRET` (code de sortie 2) ; `--allow-anonymous` est un "
                               'choix de laboratoire explicite',
                         'it': '`serve` rifiuta di ascoltare su un indirizzo non loopback senza `SWARM_SYNC_SHARED_SECRET` (codice di uscita 2); `--allow-anonymous` è '
                               'una scelta esplicita di laboratorio',
                         'ja': '`serve` は `SWARM_SYNC_SHARED_SECRET` が無いとループバック以外のアドレスで待ち受けません（終了コード 2）。`--allow-anonymous` は実験用の明示的な選択です',
                         'zh': '没有 `SWARM_SYNC_SHARED_SECRET` 时，`serve` 拒绝在非回环地址上监听（退出码 2）；`--allow-anonymous` 是明确的实验室选择',
                         'pt': '`serve` recusa escutar num endereço que não seja de loopback sem `SWARM_SYNC_SHARED_SECRET` (código de saída 2); `--allow-anonymous` é '
                               'uma escolha explícita de laboratório'},
                        '`src/main.rs`'],
                       [{'en': 'A write stamped near the largest time wins every conflict for ever',
                         'es': 'Una escritura con un tiempo cercano al máximo gana todos los conflictos para siempre',
                         'de': 'Ein Schreibvorgang mit einer Zeit nahe dem Maximum gewinnt für immer jeden Konflikt',
                         'fr': 'Une écriture datée près du maximum gagne tous les conflits pour toujours',
                         'it': 'Una scrittura con un tempo vicino al massimo vince ogni conflitto per sempre',
                         'ja': '最大値に近い時刻の書き込みが、永久にすべての競合に勝ってしまう',
                         'zh': '时间戳接近最大值的写入将永远赢得所有冲突',
                         'pt': 'Uma escrita com um tempo perto do máximo ganha todos os conflitos para sempre'},
                        {'en': 'A request may move a time at most `--max-time-jump` past the newest time held, and a generation at most `--max-generation-jump` (1000 by '
                               "default) past the key's own",
                         'es': 'Una petición puede adelantar un tiempo como mucho `--max-time-jump` sobre el más reciente guardado, y una generación como mucho '
                               '`--max-generation-jump` (1000 por defecto) sobre la propia de la clave',
                         'de': 'Eine Anfrage darf eine Zeit höchstens `--max-time-jump` über die neueste gehaltene Zeit hinaus verschieben und eine Generation höchstens '
                               '`--max-generation-jump` (Standard 1000) über die eigene des Schlüssels',
                         'fr': "Une requête peut avancer un temps d'au plus `--max-time-jump` au-delà du plus récent détenu, et une génération d'au plus "
                               '`--max-generation-jump` (1000 par défaut) au-delà de celle de la clé',
                         'it': 'Una richiesta può spostare un tempo al massimo di `--max-time-jump` oltre il più recente mantenuto, e una generazione al massimo di '
                               '`--max-generation-jump` (1000 per impostazione predefinita) oltre quella della chiave',
                         'ja': 'リクエストは、保持している最新の時刻より `--max-time-jump` まで、世代はキー自身の世代より `--max-generation-jump`（既定 1000）までしか進められません',
                         'zh': '一次请求最多只能把时间推进到已持有的最新时间之后 `--max-time-jump`，把代数推进到该键自身代数之后 `--max-generation-jump`（默认 1000）',
                         'pt': 'Um pedido só pode avançar um tempo, no máximo, `--max-time-jump` para além do mais recente guardado, e uma geração, no máximo, '
                               '`--max-generation-jump` (1000 por predefinição) para além da própria da chave'},
                        '`src/entries.rs`'],
                       [{'en': 'A huge or slow request starves the node',
                         'es': 'Una petición enorme o lenta deja sin servicio al nodo',
                         'de': 'Eine riesige oder langsame Anfrage legt den Knoten lahm',
                         'fr': 'Une requête énorme ou lente paralyse le nœud',
                         'it': 'Una richiesta enorme o lenta blocca il nodo',
                         'ja': '巨大または遅いリクエストがノードを占有してしまう',
                         'zh': '巨大或缓慢的请求拖垮节点',
                         'pt': 'Um pedido enorme ou lento deixa o nó sem serviço'},
                        {'en': 'A body over 1 MiB is refused with 413 before the program reads it, a pool of 64 threads serves the requests, a body has 15 seconds to arrive and `/health` never waits for the pool',
                         'es': 'Un cuerpo de más de 1 MiB se rechaza con 413 antes de que el programa lo lea, 64 hilos atienden las peticiones, un cuerpo tiene 15 segundos para llegar y `/health` nunca espera a esos hilos',
                         'de': 'Ein Body über 1 MiB wird mit 413 abgelehnt, bevor das Programm ihn liest, 64 Threads bedienen die Anfragen, ein Body hat 15 Sekunden zum Ankommen und `/health` wartet nie auf diese Threads',
                         'fr': 'Un corps de plus de 1 MiB est refusé avec 413 avant que le programme ne le lise, 64 fils servent les requêtes, un corps a 15 secondes pour arriver et `/health` n’attend jamais ces fils',
                         'it': 'Un corpo oltre 1 MiB è rifiutato con 413 prima che il programma lo legga, 64 thread servono le richieste, un corpo ha 15 secondi per arrivare e `/health` non aspetta mai quei thread',
                         'ja': '1 MiB を超える本文はプログラムが読む前に 413 で拒否され、64 本のスレッドがリクエストを処理します。本文は 15 秒以内に届く必要があり、`/health` はそのスレッドを待ちません',
                         'zh': '超过 1 MiB 的请求体在程序读取前即以 413 拒绝，64 个线程处理请求，请求体必须在 15 秒内到达，`/health` 从不等待这些线程',
                         'pt': 'Um corpo acima de 1 MiB é recusado com 413 antes de o programa o ler, 64 threads atendem os pedidos, um corpo tem 15 segundos para chegar e `/health` nunca espera por essas threads'},
                        '`src/server.rs`'],
                       [{'en': 'A power cut leaves a truncated state file',
                         'es': 'Un corte de corriente deja un fichero de estado truncado',
                         'de': 'Ein Stromausfall hinterlässt eine abgeschnittene Zustandsdatei',
                         'fr': "Une coupure de courant laisse un fichier d'état tronqué",
                         'it': "Un'interruzione di corrente lascia un file di stato troncato",
                         'ja': '停電で状態ファイルが途中で切れる',
                         'zh': '断电留下被截断的状态文件',
                         'pt': 'Um corte de energia deixa um ficheiro de estado truncado'},
                        {'en': 'The state is written to a temporary file, forced to disk and renamed over the real one',
                         'es': 'El estado se escribe en un fichero temporal, se fuerza a disco y se renombra sobre el real',
                         'de': 'Der Zustand wird in eine temporäre Datei geschrieben, auf die Platte gezwungen und über die echte umbenannt',
                         'fr': "L'état est écrit dans un fichier temporaire, forcé sur disque puis renommé par-dessus le vrai",
                         'it': 'Lo stato viene scritto in un file temporaneo, forzato su disco e rinominato sopra quello reale',
                         'ja': '状態は一時ファイルに書き込まれ、ディスクに強制反映されてから本物の上に名前変更されます',
                         'zh': '状态先写入临时文件，强制落盘，再重命名覆盖真实文件',
                         'pt': 'O estado é escrito num ficheiro temporário, forçado para o disco e renomeado por cima do real'},
                        '`src/store.rs`']],
              'never': None},
 'configuration': {'rows': [['`--addr`',
                             '`127.0.0.1`',
                             {'en': 'address of the HTTP node',
                              'es': 'dirección del nodo HTTP',
                              'de': 'Adresse des HTTP-Knotens',
                              'fr': 'adresse du nœud HTTP',
                              'it': 'indirizzo del nodo HTTP',
                              'ja': 'HTTP ノードのアドレス',
                              'zh': 'HTTP 节点的地址',
                              'pt': 'endereço do nó HTTP'}],
                            ['`--port`',
                             '`8112`',
                             {'en': 'port of the HTTP node',
                              'es': 'puerto del nodo HTTP',
                              'de': 'Port des HTTP-Knotens',
                              'fr': 'port du nœud HTTP',
                              'it': 'porta del nodo HTTP',
                              'ja': 'HTTP ノードのポート',
                              'zh': 'HTTP 节点的端口',
                              'pt': 'porta do nó HTTP'}],
                            ['`--state-file` / `SWARM_SYNC_STATE_FILE`',
                             {'en': 'none', 'es': 'ninguno', 'de': 'keiner', 'fr': 'aucun', 'it': 'nessuno', 'ja': 'なし', 'zh': '无', 'pt': 'nenhum'},
                             {'en': 'file that keeps the state between runs',
                              'es': 'fichero que conserva el estado entre ejecuciones',
                              'de': 'Datei, die den Zustand zwischen Läufen behält',
                              'fr': "fichier qui conserve l'état entre les exécutions",
                              'it': 'file che conserva lo stato tra le esecuzioni',
                              'ja': '実行間で状態を保持するファイル',
                              'zh': '在两次运行之间保存状态的文件',
                              'pt': 'ficheiro que guarda o estado entre execuções'}],
                            ['`SWARM_SYNC_SHARED_SECRET`',
                             {'en': 'none', 'es': 'ninguno', 'de': 'keiner', 'fr': 'aucun', 'it': 'nessuno', 'ja': 'なし', 'zh': '无', 'pt': 'nenhum'},
                             {'en': 'shared secret that a network node requires from callers and sends to peers',
                              'es': 'secreto compartido que un nodo de red exige a quien llama y envía a los pares',
                              'de': 'gemeinsames Geheimnis, das ein Netzknoten von Aufrufern verlangt und an Nachbarn sendet',
                              'fr': "secret partagé qu'un nœud réseau exige des appelants et envoie aux pairs",
                              'it': 'segreto condiviso che un nodo di rete richiede ai chiamanti e invia ai pari',
                              'ja': 'ネットワークノードが呼び出し側に要求し、ピアへ送る共有シークレット',
                              'zh': '网络节点要求调用方提供并发送给对等节点的共享密钥',
                              'pt': 'segredo partilhado que um nó de rede exige a quem chama e envia aos pares'}],
                            ['`--strict-secret`',
                             {'en': 'off', 'es': 'apagado', 'de': 'aus', 'fr': 'désactivé', 'it': 'spento', 'ja': 'オフ', 'zh': '关闭', 'pt': 'desligado'},
                             {'en': 'with a shared secret of fewer than 24 characters the node only warns at start; with this flag it does not start (exit 2)',
                              'es': 'con un secreto compartido de menos de 24 caracteres el nodo solo avisa al arrancar; con esta opción no arranca (salida 2)',
                              'de': 'bei einem gemeinsamen Geheimnis unter 24 Zeichen warnt der Knoten beim Start nur; mit dieser Option startet er nicht (Exit 2)',
                              'fr': 'avec un secret partagé de moins de 24 caractères le nœud avertit seulement au démarrage ; avec cette option il ne démarre pas '
                                    '(sortie 2)',
                              'it': "con un segreto condiviso di meno di 24 caratteri il nodo avvisa soltanto all'avvio; con questa opzione non parte (uscita 2)",
                              'ja': '共有シークレットが 24 文字未満のとき、ノードは起動時に警告するだけですが、このオプションでは起動しません（終了コード 2）',
                              'zh': '共享密钥少于 24 个字符时，节点只在启动时警告；使用此选项则不会启动（退出码 2）',
                              'pt': 'com um segredo partilhado de menos de 24 caracteres o nó apenas avisa ao arrancar; com esta opção não arranca (saída 2)'}],
                            ['`--max-time-jump`',
                             '`1000000`',
                             {'en': 'how far past the newest time a request may write',
                              'es': 'hasta dónde puede escribir una petición sobre el tiempo más reciente',
                              'de': 'wie weit eine Anfrage über die neueste Zeit hinaus schreiben darf',
                              'fr': "jusqu'où une requête peut écrire au-delà du temps le plus récent",
                              'it': 'fino a dove una richiesta può scrivere oltre il tempo più recente',
                              'ja': 'リクエストが最新時刻をどこまで超えて書き込めるか',
                              'zh': '请求可写入到最新时间之后多远',
                              'pt': 'até onde um pedido pode escrever para além do tempo mais recente'}],
                            ['`--max-generation-jump`',
                             '`1000`',
                             {'en': "how far past a key's generation an entry may be",
                              'es': 'hasta dónde puede estar una entrada sobre la generación de la clave',
                              'de': 'wie weit ein Eintrag über der Generation des Schlüssels liegen darf',
                              'fr': "jusqu'où une entrée peut dépasser la génération de la clé",
                              'it': 'fino a dove una voce può superare la generazione della chiave',
                              'ja': 'エントリがキーの世代をどこまで超えてよいか',
                              'zh': '条目可超出键的代数多远',
                              'pt': 'até onde uma entrada pode estar acima da geração da chave'}],
                            ['`--presence`',
                             '`delete-wins`',
                             {'en': 'how a delete and a concurrent add of the same key are resolved: `delete-wins` or `add-wins` (every node of a swarm must use the '
                                    'same)',
                              'es': 'cómo se resuelven un borrado y un alta concurrente de la misma clave: `delete-wins` o `add-wins` (todos los nodos del enjambre '
                                    'deben usar lo mismo)',
                              'de': 'wie ein Löschen und ein gleichzeitiges Hinzufügen desselben Schlüssels aufgelöst werden: `delete-wins` oder `add-wins` (alle Knoten '
                                    'eines Schwarms müssen dasselbe verwenden)',
                              'fr': "comment sont résolus une suppression et un ajout concurrent de la même clé : `delete-wins` ou `add-wins` (tous les nœuds d'un "
                                    'essaim doivent utiliser le même)',
                              'it': "come si risolvono una cancellazione e un'aggiunta concorrente della stessa chiave: `delete-wins` o `add-wins` (tutti i nodi dello "
                                    'sciame devono usare lo stesso)',
                              'ja': '同じキーの削除と同時の追加をどう解決するか：`delete-wins` または `add-wins`（スウォームの全ノードで同じ設定にすること）',
                              'zh': '同一键的删除与并发添加如何裁决：`delete-wins` 或 `add-wins`（集群中所有节点必须一致）',
                              'pt': 'como se resolvem um apagamento e uma adição concorrente da mesma chave: `delete-wins` ou `add-wins` (todos os nós do enxame têm de '
                                    'usar o mesmo)'}],
                            ['`--peer URL`, `--gossip-interval-ms`, `--gossip-push`',
                             {'en': 'off; at least 1000 ms between rounds, 10000 by default',
                              'es': 'desactivado; al menos 1000 ms entre rondas, 10000 por defecto',
                              'de': 'aus; mindestens 1000 ms zwischen Runden, Standard 10000',
                              'fr': 'désactivé ; au moins 1000 ms entre deux tours, 10000 par défaut',
                              'it': 'disattivato; almeno 1000 ms tra i giri, 10000 per impostazione predefinita',
                              'ja': 'オフ。ラウンド間隔は 1000 ms 以上、既定は 10000',
                              'zh': '关闭；每轮间隔至少 1000 毫秒，默认 10000',
                              'pt': 'desligado; pelo menos 1000 ms entre rondas, 10000 por predefinição'},
                             {'en': 'peers to ask for their state, the pause between rounds, and whether to push back',
                              'es': 'pares a los que pedir su estado, la pausa entre rondas y si se devuelve el propio',
                              'de': 'Nachbarn, deren Zustand erfragt wird, die Pause zwischen Runden und ob zurückgeschickt wird',
                              'fr': "pairs dont on demande l'état, la pause entre les tours et l'envoi en retour",
                              'it': 'pari a cui chiedere lo stato, la pausa tra i giri e se rimandare il proprio',
                              'ja': '状態を尋ねるピア、ラウンド間の待ち時間、こちらの状態を送り返すか',
                              'zh': '要询问其状态的对等节点、每轮之间的暂停，以及是否回推',
                              'pt': 'pares a quem pedir o estado, a pausa entre rondas e se se devolve o próprio'}]]},
 'troubleshooting': [['`[swarm-sync] fatal: ...` + exit code 2',
                      {'en': 'The port is taken, the address is not loopback and there is no secret, or the state file exists but cannot be read',
                       'es': 'El puerto está ocupado, la dirección no es de bucle local y no hay secreto, o el fichero de estado existe pero no se puede leer',
                       'de': 'Der Port ist belegt, die Adresse ist nicht Loopback und es gibt kein Geheimnis, oder die Zustandsdatei existiert, ist aber nicht lesbar',
                       'fr': "Le port est pris, l'adresse n'est pas locale et il n'y a pas de secret, ou le fichier d'état existe mais est illisible",
                       'it': "La porta è occupata, l'indirizzo non è loopback e manca il segreto, oppure il file di stato esiste ma non è leggibile",
                       'ja': 'ポートが使用中、ループバック以外のアドレスでシークレットが無い、または状態ファイルが読めない',
                       'zh': '端口被占用、地址不是回环且没有密钥，或状态文件存在但无法读取',
                       'pt': 'A porta está ocupada, o endereço não é de loopback e não há segredo, ou o ficheiro de estado existe mas não se consegue ler'},
                      {'en': 'Read the message after `fatal:`; set `SWARM_SYNC_SHARED_SECRET`, change the port or fix the file',
                       'es': 'Lee el mensaje tras `fatal:`; define `SWARM_SYNC_SHARED_SECRET`, cambia el puerto o arregla el fichero',
                       'de': 'Die Meldung nach `fatal:` lesen; `SWARM_SYNC_SHARED_SECRET` setzen, den Port ändern oder die Datei reparieren',
                       'fr': 'Lisez le message après `fatal:` ; définissez `SWARM_SYNC_SHARED_SECRET`, changez le port ou réparez le fichier',
                       'it': 'Leggi il messaggio dopo `fatal:`; imposta `SWARM_SYNC_SHARED_SECRET`, cambia porta o ripara il file',
                       'ja': '`fatal:` の後のメッセージを読み、`SWARM_SYNC_SHARED_SECRET` を設定するか、ポートを変えるか、ファイルを直します',
                       'zh': '阅读 `fatal:` 之后的提示；设置 `SWARM_SYNC_SHARED_SECRET`、更换端口或修复文件',
                       'pt': 'Leia a mensagem a seguir a `fatal:`; defina `SWARM_SYNC_SHARED_SECRET`, mude a porta ou corrija o ficheiro'}],
                     ['HTTP 413',
                      {'en': 'The request body is larger than 1 MiB',
                       'es': 'El cuerpo de la petición supera 1 MiB',
                       'de': 'Der Anfrage-Body ist größer als 1 MiB',
                       'fr': 'Le corps de la requête dépasse 1 MiB',
                       'it': 'Il corpo della richiesta supera 1 MiB',
                       'ja': 'リクエスト本文が 1 MiB を超えている',
                       'zh': '请求体超过 1 MiB',
                       'pt': 'O corpo do pedido excede 1 MiB'},
                      {'en': 'Send a smaller scenario or split it',
                       'es': 'Envía un escenario más pequeño o divídelo',
                       'de': 'Ein kleineres Szenario senden oder aufteilen',
                       'fr': 'Envoyez un scénario plus petit ou découpez-le',
                       'it': 'Invia uno scenario più piccolo o dividilo',
                       'ja': 'より小さいシナリオを送るか分割します',
                       'zh': '发送更小的场景或将其拆分',
                       'pt': 'Envie um cenário mais pequeno ou divida-o'}]]}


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
    itf = EXTRAS.get("interfaces")
    if itf:
        out["interfaces"] = K.table(lg, itf["head"], itf["rows"]) if isinstance(itf["head"], str) else K.table(lg, [K.pick(h, lg) for h in itf["head"]], itf["rows"])
    return out


def DOCS(lg, ctx):
    return S.docs_items(lg, ctx)


def BODY(lg, ctx):
    body = S.make_body(lg, ctx, SPEC)
    body.update(EXTRA(lg))
    return body
