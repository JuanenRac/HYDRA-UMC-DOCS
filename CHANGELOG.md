# Changelog

All notable changes to this project are documented here.

## [Unreleased]

- The project catalogue lists the current versions, and the MQTT broker README source states the current number of test files (30).

- The README sources now carry the notes that had been written straight into the published READMEs, so the generator no longer loses them; the global stop is described as it comes now (announced by the server and obeyed by the bridges by default, the Spot session of the droids bridge not cut unless asked).
- **The safety note of every README says what has been tried on the bench** (a Parol6 arm with its own firmware, a 3D printer, a CNC and a pick and place machine, never a laser; the CAN stop chain only on a computer), in the eight languages.
- **Hardware status of Android Control, DSI, Watch, Suite and the CNC bridge: tried on the bench.** The threat model says when the zone logic can send a stop.
- The README sources describe the new switches of the AMR, UAV, 3D printer and industrial gateway repositories.

- README texts and At a glance data of HYDRA-UMC: the hardware statement is a bench setup (Nucleo/G474, no board of the design populated), not daily use.

- README sources, 8 languages: the Studio kit texts say that HYDRA-UMC-STUDIO uses the kit, and the vision streamer quickstart serves its cameras with `stream serve-all --config cameras.json --port 8100`.
- At a glance data: the number of automated tests of the ROS 2 bridge is the current one (491).
- The number of automated tests of the anomaly detector (674), the AMR, droids, OpenPnP and 3D printer bridges (300, 363, 346, 360), the connector hub (409), the orchestrator (371), the SDK (1384) and the voice interface (702) is the one of their last run on GitHub.
- README sources: the test numbers written inside the text of the anomaly detector, the UAV bridge, the connector hub and the HIL bridge follow the recorded count, and the SDK says the current numbers of its Go (43), TypeScript (190) and Rust (34) suites.

- README sources: the text that had been written by hand into the READMEs of the server, the orchestrator, the voice interface, the OPC UA server, the iOS app and the dashboard is now in the sources, in the eight languages: a confirmed spoken stop is carried out by the server, a mission reloaded mid-flight stays with its robot when the job dispatcher knows it, the OPC UA server needs Node.js 22.13, the iOS app lists the release of the global stop, and the dashboard says which `Host` it answers without `--allowed-host`.

## [0.2.1] - Current test counts, project versions and safety notes

- The number of automated tests of the server (1563) in the At a glance data matches its README.
- The number of automated tests of the iOS app in the At a glance data matches its README (248), and `swift test` is counted as a way of running tests.
- The number of automated tests of the Suite (84), the OPC UA server (354) and the Studio (2212) in the At a glance data matches their READMEs.
- The project catalogue lists the current version of every repository.
- The recorded test counts in the glance data are the current ones, and the READMEs follow.

- The number of automated tests of the orchestrator in the At a glance data matches its README (363).
- The number of automated tests of the ROS 2, droids and OpenPnP bridges in the At a glance data matches their READMEs (481, 362 and 343).
- **Sample data:** the tests and examples use invented names and addresses.
- A repository may give its own note above its screenshots (`note` in `docs/screenshots.json`), for pictures that were not taken on the test bench.
- The lock of the shared tools records the current text of the shared files.
- The project catalogue is regenerated: it lists the current version of every repository.

- READMEs: the safety note of every repository says which real machines have moved (a 3D printer and a pick and place machine, not a CNC or a laser), and the 3D printer and OpenPnP bridges say that the maintainer has moved a real machine through them.

- The safety box of the HYDRA-UMC README says which real machines motion commands have moved, in the eight languages.

- README sources in the eight languages: the safety box says which real machines motion commands have moved (a 3D printer and a pick and place machine) and that no stop is a safety function; status rows for the MQTT broker, the OS package and the Android app say what has really been used or tried.

- **The README sources of HYDRA-UMC-ANDROID-CONTROL name the source files where they are now,** in all eight languages (honesty check, features and the two-step sign-in).

## [0.2.0] - Current catalogue, measured test counts and contract count

- **The README sources of HYDRA-UMC-SDK count 45 contracts in every language:** the German, French and Italian texts said 15 (the repository ships 45 JSON Schema contracts), and the eight READMEs are rewritten from the sources.

- **The recorded test counts of seven repositories are the measured ones:** HYDRA-UMC-MQTT-BROKER 330, HYDRA-UMC-OPCUA-SERVER 338, HYDRA-UMC-VLA-ENGINE 592 and HYDRA-UMC-DETECTION-HEF 464 in the glance data; HYDRA-UMC-DASHBOARD-AI 317, HYDRA-UMC-MTCONNECT-ADAPTER 317 and HYDRA-UMC-TOOL-CLI 320 follow.

- The project catalogue and the recorded test count of the server are up to date.

- The recorded test count of HYDRA-UMC-STUDIO is the measured one, 2159.

- The stack line of the general updater lists its seven items: a repository can set its own limit (`stack_items`) in the glance data.

- Dependabot proposes dependency updates once a week, grouped.

- The name and e-mail of the author are now in the file headers.

- **The project catalogue carries the current versions of the family,** HYDRA-UMC-STUDIO 0.8.3.0 among them.

- **The test count of HYDRA-UMC-STUDIO is the measured one, 2139:** the glance data says it and its README is rewritten from it.

- **The README sources count ten access switches of the server, not nine:** the switch of the flash with a signed update manifest (`updateManifest.flashEnabled`, off by default) is listed next to the other nine in the sources of HYDRA-UMC-STUDIO, HYDRA-UMC-DSI and HYDRA-UMC-ANDROID-CONTROL, in the eight languages. The count was checked against the access options of the Android app, which reads and changes ten.

## [0.1.9] - README sources and catalogue up to date, the iOS app described as SwiftUI and no scheduled workflows

- **The glance data and the reviewed claims follow the regenerated READMEs:** the measured test count of HYDRA-UMC-MESHES is 72, and the reviewed list holds the sentences that name the iOS app as SwiftUI and the verifier count of HYDRA-UMC-SUITE, so the nightly comparison of the family passes again.

- **The shared project tool is refreshed:** `doctor` counts a CHANGELOG note written right under the version heading.
- **The iOS app is described as SwiftUI, not Flutter:** the related-repository line of IOS-CONTROL in the README sources (eight languages, every repository that lists it) and its row in the capability matrix no longer say Flutter. Only the touch panel of the CM5 is still a Flutter app. The READMEs of the other repositories pick this up the next time they are generated.
- **The measured test count of HYDRA-UMC-SUITE is 82:** it has two verifiers more, and its eight READMEs are rewritten from the glance data.

- **The shared tool lock no longer names the removed workflow:** `tools/shared_tools.lock.json` drops `dashboard-dispatch.yml`, which is not part of the repository any more.

- **README sources and catalogue brought up to date:** the SDK source counts forty-five contracts with the positions of the people in the cell, the safety zones and vision node sources carry the camera position notes in the eight languages, the server source says the bootstrap administrator is required on the first start, the project catalogue shows the current versions, and thirteen changed lines were read against the code and recorded as reviewed.

- **No workflow runs on a timer any more:** the scheduled triggers (and the notice sent to the central dashboard, where there was one) are removed, so GitHub Actions only works on the software of this repository when it changes or when a person starts it.

- **`tools/script_lint.py` no longer spells the profile name it looks for:** the pattern of hard-coded paths is assembled from parts, so the file does not carry the name itself; it finds the same paths as before.

## [0.1.8] - Current documentation of the update, the installers and the maturity ledger

- **The measured test count of HYDRA-UMC-SUITE is 80:** it has one verifier more.
- **The README source of the iOS app describes the SwiftUI app**, now the only one: its features, build, tests and limits in the eight languages. The language cross-check and alignment tools read its JSON tables.

- README sources follow the code: the bench record of HYDRA-UMC, its OS layer and its server; no development password or signing key in the server; the real-time bytes a held G-code sender may still send; motion supervision on by default in the ROS 2 bridge; anonymous OPC UA sessions off by default.
- The README sources of the updater and of the server say that the signature check of a downloaded commit and the hold of a global stop are on by default.
- **Every README source is built in the eight languages by a test:** one test per repository source checks that its sections come out in each language, that none is empty or keeps a placeholder, and that the number of tests of the context is the one written. The measured test counts of the family are brought up to date.

- **The README of the iOS app tells how to get an unsigned build:** a short note in the eight languages in its Quick start about the manual *iOS unsigned build* workflow and how to sign the IPA with an own Apple ID in AltStore or Sideloadly.

## [0.1.7] - The test count of the SUITE follows its new check

- **The simulated head answers the eight-byte form of the quick state:** `error_reason` and `clear_result` of `hydra_umc_docs.fake_urtc` add the bytes 6 and 7 of 0x111 that the protocol specification and the conformance vectors define, so every vector the head can answer is reproduced.

- **The test count of the SUITE follows its new check of the grouped menu** (79 offline verifiers).

- **One reader for the number of tests:** `tools/test_count_reader.py` measures (in GitHub Actions), reads (the report of the last run) and checks the test counts; the weekly count workflow now keeps its report as an artifact and fails when the Tests badge or row of any README of the family differs from the measured number.
- **The test count of the SUITE follows its new check of the next steps** (78 offline verifiers).

- **The README of the mesh package has a source:** `readme_src/repos/HYDRA_UMC_MESHES.py` writes the eight READMEs of HYDRA-UMC-MESHES in the universal layout, and a source may now give its own list for the Contributing section (the mesh package has no `ci_validate`, so it names the checks it really has).
- **The firmware README source names the software stop frame** (eight languages): written and tested on the host, never run on a board, and no replacement for a hardware emergency stop.
- **The README sources follow the redesigned Android control app and two honesty notes:** the overview, the home screen and the server health lines of the Android app (eight languages) come from its current README, and the notes of the URDF editor and of the 3D path planner now say that nothing there has been checked on a physical robot. Four reviewed claim lines that no README says any more are removed from the allow-list.
- **Two README sources say what the code does:** the synthetic data generator renders with its own 2D rasterizer (not with the TWIN engine), and the OpenPnP bridge starts as a service with one configuration file (eight languages).
- **The README source of the Android control app names the in-app QR reader, the several saved servers and the server fault record and board health** (eight languages).

## [0.1.6] - Strict risky claims, family test counts and current README sources

- **A loose word no longer clears a risky claim of a README:** `check_claims.py` took any "not", "no", "test", "tested", "classic" or "would" in the sentence or next to it as its status. Now a negation counts only in the same clause and next to the risk word; status words such as planned, simulated or never tested still count. `--explain` shows what cleared each sentence. The sentences that passed under the older rule and that nobody has read are listed in `data/claims_pending.json`, are counted on every run and can only leave that list; `--update-reviewed` writes new lines only with `--confirm --reviewer`.

- **The manifest facts tool is the same text as in the other families:** it reads `gh` as UTF-8 and has the opt-in `--strict-evidence` check (off by default).
- **The count of the tests of the family collects the window tests and confirms what it wrote:** the Python suites are installed with their `gui` extra next to `dev`, with the system libraries a headless window needs, so a number no longer drops because the window tests were skipped at collection, and the counter runs twice so a changed number is also marked as collected.

- **The README source of the URDF editor says Python 3.12:** the badge, the requirements sentence in the eight languages and the build list name the version the workflows of that repository run on, instead of 3.11.
- **The README sources name the newest options of nine repositories and the two-step sign-in of the control apps:** the configuration rows of the printer, UAV, CNC, droid and ROS 2 bridges (file facts, broker loss and the heartbeat, the held sender and the gated reset, the session settings of the observed state, the motion cancel and its supervision), the three shared pieces of the SDK (the cell state reader, the occupancy reader and the TLS fingerprint of each server), the two-step sign-in of the Android and iOS apps, and the count of forty-one contracts; the counts of tests are refreshed and the eight READMEs of each are regenerated.

## [0.1.5]

- **The README source of the dashboard carries the proxy log switch, and the test count of the SDK is current:** the row of `--log-proxy` was only in the generated README, so the generator would have removed it, and the glance data held an older SDK test count than its README.
- **The count of the tests of the family runs every week and writes what it collected:** the workflow that counts the tests with the toolchains of every suite now also runs on a schedule, writes the numbers of the exact listings into `data/glance.json` (`tests.method: "exact"`, which turns the Tests line green) and opens one pull request when the file changed.
- **The Tests line is green only for a count that was collected and that a workflow runs:** `data/glance.json` records `tests.method: "exact"` for a repository whose tests were collected by `check_test_counts.py --apply` (which now writes it), and the status table also looks for a workflow of the repository that runs a test command; otherwise the line is yellow and its sentence no longer claims that the tests run on every change.
- **The Stop and safety line has two more states, `partial` and `not_wired`, and a line that says the stop path is tested names the test that backs it:** `partial` is orange and `not_wired` is red, with their sentences in the eight languages; `stop_test` in `data/glance.json` is required for `simulated` and `partial` and the check of a repository fails when that file does not exist. The eight bridges and the repositories without a stop test are recorded as `not_wired`, and the gateway and the VLA engine as `partial`.
- **The Integration line no longer says that a service runs on the test bench when the evidence of the manifest is lower:** when the ceiling of the evidence lowers the light of a `bench` line, the sentence of the `contract` state is used.
- **The test-count check reports what it measured:** the last line of `check_test_counts.py` now ends with `exact=`, `approx=` and `unmeasured=` counters, the new `--require-measured` option fails when a repository could not be measured at all, and the static Go count no longer counts `TestMain` or methods with a receiver.
- **The README source of the server no longer promises a limit on the global stop, and it describes the stop that survives a restart:** the security table no longer says that 60 global stops per minute are allowed or names `STOP_ALL_RATE_LIMIT_MAX` (the stop is never rate limited), and the settings list in the eight languages names `HYDRA_UMC_SAFETY_LATCH_STOP` (`safety.latchGlobalStop`, off by default), the written stop `data/global-stop.json` that holds the server stopped after a restart until `POST /api/stop-all/release`, and the `viewer` role of an account created without a role.

- **The README source of HYDRA-UMC describes how the bootloaders choose their image key as the build does it:** the table of settings, the security table and the troubleshooting row no longer name `HYDRA_FW_UPDATE_PUBKEY_HEX` and `HYDRA_FW_HMAC_KEY_HEX` as variables that put a key in the bootloaders (the build does not read them and stops when they are set); they say that a build without `HYDRA_UMC_RELEASE=1` trusts the development image key and that `HYDRA_UMC_RELEASE=1` uses the trust table of `docs/image_trust.json`, written with `python tools/image_trust.py headers`, in the eight languages.
- **The glance data of the DSI panel says that its hardware is simulated, as its manifest does:** the panel was listed as never run on hardware while its manifest declares simulator evidence, so the check of the repository refused its README. The status row now reads "Simulated only" in the eight READMEs.
- **The shared safety notice and the status lines of every README are corrected at their source, and the bridges and the safety zones tell where the cell state file comes from:** the notice no longer says that the URTC bootloaders behind the relay take a shared-key HMAC-SHA256 (eight languages, every repository source, and the security baseline and threat model), the status and hardware lines say "the honesty check of this README" instead of "above", the VISION-STREAMER entry of the glance data is `simulated`, and the README sources of the laser, CNC and 3D-printer bridges and of the safety zones describe the `[cell_state]` file and its producer. The reviewed line of the claims list moves with its text.
- **The README sources of the CNC bridge, the laser bridge and the DSI panel name the configuration directory of the service:** the paragraph on running as a service (CNC, laser) and the settings-file lines (DSI) give `/etc/hydra-umc-bridge-cnc/bridge-cnc.toml`, `/etc/hydra-umc-bridge-laser/bridge-laser.toml` and `/etc/hydra-umc-dsi/dsi.conf` in the eight languages, as the units of those repositories now read them.

- **The simulated tool head can be tried on a bus that goes wrong:** `FaultyBus` wraps a bus and loses, doubles or flips one bit of frames by chances drawn from a fixed seed, takes the interface down and brings it back, and refuses the next sends. The responder now carries on when the bus fails (`bus_errors` counts the failures, the answer that could not be sent is lost, as on a real bus) instead of stopping, and a frame whose identifier is over eleven bits without a flag is ignored instead of raising. Six new tests; the evidence level of the repository is `simulator`; the same faults on a physical CAN bus stay pending.

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.

## [0.1.4]

- **The README of the SDK states the 100 common words:** the paragraph about `contracts/i18n/common.json` (source of all eight languages) now says 100 words, names SUITE next to STUDIO, Android and ARB, and that the checks cover a SUITE and a Flutter checkout.
- **The glance data takes the exactly measured test counts of seven repositories that were only estimated:** `data/glance.json` now carries the counts of the runner for DASHBOARD-AI (287), GATEWAY-INDUSTRIAL (295), MQTT-BROKER (270), MTCONNECT-ADAPTER (221), STUDIO-KIT (146), TELEMETRY-COLLECTOR (218) and TOOL-CLI (292).
- **The glance data takes the exactly measured test counts of seven more repositories:** `data/glance.json` now carries the counts of the runner for BRIDGE-DROIDS (304), BRIDGE-LASER (316), BRIDGE-OPENPNP (300), BRIDGE-PRINTER3D (272), BRIDGE-ROS2 (427), BRIDGE-UAV (401) and PATH-PLANNER-3D (180).
- **The test-count workflow also counts the Vitest suites of five more repositories and the Go modules that live in a sub-folder:** `count-tests` installs the dependencies of DASHBOARD-AI, GATEWAY-INDUSTRIAL, MQTT-BROKER, MTCONNECT-ADAPTER and STUDIO-KIT, and `check_test_counts.py` lists the Go tests from the folder that holds `go.mod` (the TELEMETRY-COLLECTOR and TOOL-CLI modules are in `src/`), so those counts are exact and not a scan of the source.
- **The test-count workflow counts the JavaScript and Dart suites exactly, and the glance data carries the measured numbers:** `count-tests` now installs Node.js and Flutter and the dependencies of the SERVER, STUDIO, OPCUA-SERVER, IOS-CONTROL and DSI suites, so their counts come from the runner and not from a scan of the source; `data/glance.json` takes the exact counts of the SERVER (1144), STUDIO (1771), IOS-CONTROL (661), OPCUA-SERVER (291), DSI (489), BRIDGE-AMR (271), BRIDGE-CNC (352), SWARM-SYNC (224), TWIN (307) and JOB-DISPATCHER (372).
- **The SDK pin and the shared tools are up to date:** the SDK dependency names the newest release tag, and the shared tools are the canonical copies again.
- **The sources of the README say what the SERVER, STUDIO and SUITE do now with the health of the controller boards, the executor of the assigned jobs and the guided tours:** the SERVER configuration list gains `HYDRA_UMC_NODE_HEALTH` and `HYDRA_UMC_JOB_EXECUTOR` (with the dry run until `HYDRA_UMC_JOB_EXECUTOR_LIVE`) and the route `GET /api/ecosystem/node-health`; the features of STUDIO gain the Controller boards panel and the two switches of the executor; the features of SUITE gain the same two and the guided tours. In the eight languages, European Portuguese for `pt`; the READMEs of the three repositories are regenerated from them (`make_readmes --check` passes).

- **The sources of three READMEs say what the repositories now do:** the README of HYDRA-UMC-STUDIO gets a section on the guided tours (the Help buttons, the seven-step welcome tour, the tours of the overview and the vision center, the switch in the Preferences tab), the one of HYDRA-UMC-SDK a section on the common texts of the apps (`contracts/i18n/common.json` and `tools/i18n_common.py`), and the one of HYDRA-UMC-SERVER no longer says that the repository has no Dockerfile: `scripts/Dockerfile` exists for the container bench of HYDRA-UMC-DEV-SERVER, and the installation on the CM5 by HYDRA-UMC-OS does not change. All in the eight languages (European Portuguese for `pt`). The READMEs are rewritten in their repositories from these sources.
- **The first sentence of the path planner README is on the reviewed list of the claim check:** it mentions the safety zones only as the source of the danger boxes that the planner avoids (read from a zones file, checked against the code of the planner), and says nothing about the planner being a safety function; the nightly check of the family passes again.

- **The description of the path planner says what it does today, in the eight languages:** spheres and boxes (the danger zones of a zones file of the safety zones read as boxes), several robots planned one after the other in the order of their priority, an arm planned in the space of its joint angles, and the optional `POST /plan` of `serve` (off unless the configuration opens it, token off the loopback, limits of size and time). The sentence that said it plans nothing and for one robot is gone.
- **A line that does not apply is white, never green:** a repository with no hardware shows a white light in the hardware line (and in a security line with nothing to protect) and the legend names it only then; the status check refuses green on the hardware line of a repository that declares no hardware, and refuses white on a line that always applies. Tests cover the table, the legend in the eight languages and the check.

- **The shared tools and the CI jobs have time limits:** the project tool, the validators and the build test pass a timeout to every child process (`HYDRA_UMC_GIT_TIMEOUT_S`, 120 s by default, and `HYDRA_UMC_COMMAND_TIMEOUT_S`, 3600 s by default; a value that is not a positive number means the default), and the baseline and notify jobs of the workflows carry `timeout-minutes`, so a stuck step ends with a message instead of holding a runner.
- **A reusable workflow to skip expensive jobs on changes that cannot affect them:** `changed-paths.yml` takes globs (and an optional pull request label that forces the answer) and tells a caller, with `matched` and `reason`, whether a change touches them; it reads two commits with a sparse checkout, asks for `contents: read` only, and answers `true` whenever it cannot find what the change is compared with. `test-changed-paths.yml` tries its rules on throw-away repositories (a pull request that touches the paths and one that does not, the label, a push, a manual run, the patterns) and makes one real call. No workflow of the family calls it yet.

- **The workflows have a time limit and a concurrency group:** the CI baseline, the test count, the four coverage surveys, the dashboard notice, the manifest facts and the nightly comparison gained `timeout-minutes`, and every workflow that lacked one gained a `concurrency` group (a newer run cancels an older one of the same branch except on `main`; scheduled and manual runs and the dashboard notice are never cancelled).

- **Tests of the rules behind the traffic lights, and a coverage floor:** `tests/test_status_lights_rules.py` (52 tests) checks the kind of each row, the highest light every kind of row may hold for every maturity and evidence (a simulator never lifts a hardware row above orange, a young repository is yellow at most, software needs tests, a workflow and a green run), how the table is read and rewritten, what the check says about a throw-away repository and a seeded set of random manifests. The new workflow "Coverage floor" measures the coverage of the generator with a floor that must not go down.

- **Translations read again:** the new platform text reads naturally in Chinese and Portuguese (technical term for a hung machine, one gender for the Jetson, punctuation).
- **Architecture: the display on the real-time controller:** the architecture document says that, in the target design, the DSI display hangs from the STM32H757, which is meant to run the complete interface so that stop, status and control keep working if the Jetson hangs; it is a design that has not been built or tested.
- **The READMEs state the new compute platform:** the family hub says that the target platform is an NVIDIA Jetson Orin NX 16 GB on a baseboard with the STM32H757 real-time controller, that the Compute Module 5 stays as the pilot bench and that this platform is still a design (in the eight languages). The README of HYDRA-UMC has the block diagram, the neural-coprocessing bullet and the title redrawn for the Jetson baseboard (Hailo-8, NVMe and Wi-Fi slots, USB 3.0 camera hubs) and a note on the configurable platform profiles; nothing of it has run on a board.
- **The simulated URTC tool head has run on a real SocketCAN interface:** the URTC bench of HYDRA-UMC-DEV-SERVER creates `vcan0` on a CI runner, starts `tools/fake_urtc.py` and checks its answers to the two queries byte for byte; the notes of `docs/BENCH_TOOLS.md` and of the module say so. The test counts of the Android app, the DSI panel and the development server follow their real numbers.

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.

## [0.1.3] - The test counts of the orchestrator, of the HIL bridge and of the UAV bridge follow their real numbers: the glance data and the badge, table and build notes of their READMEs, in the eight languages. (and 1 more changes)

- **The test counts of the orchestrator, of the HIL bridge and of the UAV bridge follow their real numbers:** the glance data and the badge, table and build notes of their READMEs, in the eight languages.

- **The README of the twin names the WebSocket, the input for the state of a vehicle and the HTTPS send to the data lake:** two new switches in the table of options (`--uav-input`, `--ws`), the sending to the data lake described as plain HTTP on a loopback address or HTTPS with the certificate named in the configuration, and the test count of the repository, in the eight languages.

## [0.1.2] - The verify script count of SUITE is 62: the glance data and the READMEs of that repository follow its real count. (and 11 more changes)

- **The verify script count of SUITE is 62:** the glance data and the READMEs of that repository follow its real count.

- **The README of the HIL bridge names the pass verdict of the twin:** a new feature line (`require_twin_pass`, off by default) in the eight languages.

- **The READMEs of STUDIO and SUITE name the common model library folder:** the section on the mesh package says that `HYDRA_UMC_LIBRARY_DIR` points both apps and the STL editor at one folder, in the eight languages.

- **The build test of the repository compiles only on CI or when allowed:** for the stacks that compile (`rust`, `go`, `android`, `flutter`, `firmware-c`), `tools/build_test.py` prints `BUILD_TEST=SKIPPED` with exit status 2 on a plain PC, never a pass; `ALLOW_LOCAL_BUILD=1` allows it and a CI runner always may. The `python` and `node` stacks are not locked.

- **The test counter does not compile on a plain PC:** `go test -list` and `cargo test -- --list` (which build the tests) run only on a CI runner or with `ALLOW_LOCAL_BUILD=1` (`tools/local_build.py`); otherwise the static count is used.

- **The test count of the updater is 475:** the glance data and the READMEs of that repository follow its real count.

- **The test count of the local technician is 370:** the glance data and the READMEs of that repository follow its real count.

- **The test count of the development server is 513:** the glance data and the READMEs of that repository follow its real count.

- **The test count of the operations agent is 454:** the glance data and the READMEs of that repository follow its real count.

- **The test count of the semantic planner is 283:** the glance data and the READMEs of that repository follow its real count.

- **The README of the watch app says the watch never stops anything by itself:** the wireless E-STOP button is no longer announced in the sources of the eight languages; the watch only confirms and warns of a physical E-STOP.

- **The READMEs of the SDK count twenty-nine contracts:** the snapshot, the change proposal and the canary result of the maintenance agent are listed in the table of the repository and in the honesty line, in the eight languages, and the test count of the SDK is 856.

## [0.1.1] - The Screenshots section of the READMEs read from a manifest, a simulated URTC tool head for the CAN bus, the common catalogue of the URTC tools and a ledger of the maturity of every repository

- **The Screenshots section of the READMEs is read from `docs/screenshots.json`:** a repository that has the file gets the section after Architecture in the eight languages, a picture and its caption each (the alt text and the caption are written once per language in the file). The generator refuses a file with a language missing, a picture that does not exist or is not a PNG, one heavier than 400 KB or more than eight pictures, and `tools/screenshots_check.py` (`--repo` or `--all`, also run by `tools/check_all.sh`) reports the same and that the file tree mentions the screenshots. New `tests/test_shots.py`.

- **A simulated URTC tool head for the CAN bus (`tools/fake_urtc.py`):** it answers the query of the active tool (0x110) and the query of the version (0x7F8) with the frames the cross-implementation vectors of URTC fix, on a SocketCAN interface or on an in-memory bus, with the state of the head in `data/fake_urtc.json` (unknown keys and values out of range are refused). Every other frame is ignored. Tested against the vectors and a simulated socket; it was not run on a real Linux SocketCAN interface (`--print-setup` shows the commands that create `vcan0`).
- **The common catalogue of the URTC tools (`data/urtc_tools.json`, `tools/make_urtc_tools.py`):** the twenty-five tool heads (number, constant name, title, expansion board) made from the enum and the tool document of URTC, with `--check` to keep it in step and `resolve` to turn a number, a name or a title into the one tool it means. Descriptors for the SDK contract are built only when the kind of each tool is given.
- **The maturity ledger (`data/maturity_ledger.json`, `tools/make_ledger.py`):** the maturity of every repository next to what it has been tried on, with a colour token per kind of evidence, the hardware statement, the observations that follow (a hardware-bound project that has not met hardware, a project with no evidence recorded) and labels in the eight languages; `--check` keeps it current. Its description is in `docs/BENCH_TOOLS.md`.

## [0.1.0] - README sources for the voice, documentation question, physics, twin and planner projects and a typed source for the production reports

- **README of VOICE-UI and DOCS-QA:** the feature lists (eight languages) describe the optional wake word, speaker identification, questions about error codes, audit log and alerts read aloud of the voice service, and the error-code catalog and the corpus bundle per release of the documentation assistant; the test counts of both are the real ones.

- **README of SYNTHETIC-DATA-GEN:** the configuration section (eight languages) describes the classes of a registered model, the outlines of a catalogue of parts and the servoing and safety datasets, all optional, and the test count follows the suite.

- **README of SEMANTIC-PLANNER:** the configuration section (eight languages) describes the symbolic planning behind the decomposition of a goal and the bounded memory of recovery outcomes, both off by default, and the test count follows the suite.

- **READMEs of PRODUCTION-REPORTS and SEMANTIC-PLANNER:** the configuration sections of the two READMEs (eight languages) describe the scheduled daily and weekly reports and the availability by explicit state, and the safety gate before a release and the voice-intent route; the test counts of both repositories are updated.

## [0.0.9] - More lines in the Project status table, a tool to align the wording of the clients and READMEs that say what now exists

- **The READMEs of the SDK and the MQTT broker say what now exists:** the SDK counts twenty-six contracts (the tool descriptor and the tool state are published) and the broker no longer says that the state of the robots is not on it or that discovery is only planned: the swarm topics of the server, the mDNS announcement and the Home Assistant discovery of the bridges are described, in the eight languages, with what is checked and what is not. The interfaces page lists the two new contracts.

- **Compare and align the wording of the clients:** `tools/i18n_cross_check.py` now reads the language files of IOS-CONTROL and DSI too, and the new `tools/i18n_align.py` lists the texts of a client that read differently from STUDIO although the English is the same (only plain texts that STUDIO reads one way) and, with `--apply`, writes the words of STUDIO into the client for the English texts named, in a small batch.

- **More lines in the Project status table:** a repository can now carry lines for its interface and protocols, its integration with the rest of the ecosystem, its security, its deployment, its operation, its updates, its stop path, its languages and accessibility, and a few lines that belong to one kind of repository (equipment protocol, contracts and clients, data and storage, voice, planning). Each line is chosen in `data/glance.json` (`rows`) from a fixed list of states, each with one light and one sentence in the eight languages that says what is true and what has not been shown; an integration line never goes above the evidence of the manifest and a security line is green only when there is nothing to protect.

## [0.0.8] - Ed25519 for the signed safety state, the design proposals say what is built and the test counter counts Go, Rust, JavaScript, Dart and Kotlin suites exactly

- **Ed25519 for the signed safety state and its verifier:** the READMEs of SAFETY-ZONES and VISUAL-SERVOING-API describe the Ed25519 option and the signed-verdict check in the eight languages, and the design proposal says what is built.
- **The design proposals say what is built:** shadow mode (enforced in the bridge), the signed safety state (HMAC) and the replicated registry (push to swarm-sync) state what exists and what does not, and two proposals are added: the lease for the healer and the gate for writes to a controller. The READMEs of the projects touched by these features carry them in the eight languages, and the paragraphs that gave the digital twin a frame rate or the validation of the planned routes of the path planner (it has neither) are corrected.
- **`tools/check_test_counts.py` counts Go, Rust, JavaScript, Dart and Kotlin suites exactly:** it runs the native listing of each runner (`go test -list`, `cargo test -- --list`, `vitest run --reporter=json`, `flutter test --reporter json`, the JUnit reports of Gradle, the summary of `node --test`), optionally through a build queue set in `HYDRA_UMC_BUILD_QUEUE`, and falls back to the source scan only when the toolchain or the dependencies are missing; `--no-native` skips the listings. A Rust test command was being taken for a Go one and is fixed. The counts of the repositories that disagreed were corrected in `data/glance.json` and in the READMEs.

## [0.0.7] - Generated files are written in one step, pages and READMEs brought up to the current state of the family and new checks of the test counts and of the languages

- **Generated files are written in one step:** the catalogue, brand pages, READMEs and the reviewed-claims file are written to a temporary file and moved over the target, so a check or a test that reads them at the same moment as a regeneration never sees a half-written file.

- **Updater README:** the design section of the version-train feature now says that the train file can be signed with an Ed25519 signature and that a valid one is required by default while trains are on, in the eight languages.

- **Pages and READMEs brought up to the current state of the family:** `docs/INTERFACES.md` lists the contracts of connections, production events, poses, robot and twin states, the routes for connections, signal of life and health, the 74 routes of the server and the announcement of the global stop that six bridges can follow; `docs/SECURITY_BASELINE.md` lists the access switches (health route, announcement of the global stop, address of clients, camera pictures, token in the WebSocket address, blanking of secrets, signature of a spoken confirmation) and the other settings that are off by default. The READMEs of STUDIO, SUITE, SERVER, SDK, ANDROID-CONTROL, DSI, OS, UPDATER, VLA-ENGINE, PHYSICS-REPLICA and the bridges gain the matching sections in the eight languages, the tests of the bridges list the global stop and real broker files, the flow diagram of BRIDGE-PRINTER3D is complete in every language, and the test counts of seven repositories were refreshed.

- **Working anchors in the DSI and iOS control READMEs:** the "see Versioning below" links pointed at an anchor that does not exist; they now match the heading, and the DSI README gets the Versioning section it was linking to (eight languages).
- **`tools/check_test_counts.py`:** counts the real tests of every repository next to this one (pytest and unittest suites are collected, Go, Rust, JavaScript, Dart and Kotlin ones are counted from the source and only reported) and compares them with `data/glance.json` and with the Tests row of each README; `--apply` writes the exact counts back. The stale counts of thirteen repositories were corrected and their READMEs regenerated; the honesty paragraph of BRIDGE-UAV and the test breakdown of HYDRA-UMC now carry the real numbers.
- **`tools/i18n_cross_check.py`:** reads the language files of STUDIO, SUITE, ANDROID-CONTROL and WATCH into one shape, fails when a client lacks a key in any of the eight languages and lists the texts that are the same in English in two clients but read differently in another language (`--lang`, `--list`, `--json`), so the wording can be aligned when a client is touched.

## [0.0.6] - The service and contract READMEs from their sources, the CM5 test bench document, own roadmaps and the manual steps to compile a HEF

- **README sources for the service and contract work:** a paragraph in the eight languages for the laser and CNC bridges (running as a service from one configuration file), the production reports (windows summed by the data lake and the cache of the aggregates), the twin (state schema and JSON Schema validation), the swarm sync (typed robot state), the physics replica (tests against two real arms), the semantic planner, the orchestrator and the job dispatcher (a plan as the common Operation) and the visual servoing API (the safety verdict by default in the unit); the count of contracts of the SDK is 13.
- **`docs/CM5_TEST_BENCH.md`:** the bench document of the CM5, with one row per service (port, health path, unit) and three columns left empty on purpose (what the installer guarantees, what was tested on a real CM5, what was not), and how a bench run fills them.
- **Own roadmaps in the READMEs of SYNTHETIC-DATA-GEN and VISUAL-SERVOING-API** (eight languages): the first one lists splits and fixed classes, masks, keypoints, PNG output and the TWIN integration; the second hand-eye calibration, image-based servoing, a rate limit and a watchdog. Both used the roadmap of other projects.
- **The roadmap of GATEWAY-INDUSTRIAL says that Profinet and ISO-27001 are only ideas** (eight languages), not implemented, and that they would live in a separate project still to be defined.
- **The DETECTION-HEF README points to the manual steps for compiling a HEF** (eight languages), and says the script that automates them waits for a Dataflow Compiler licence.
- **The SUITE README explains how to check the installer** (eight languages): it is not signed with Authenticode; a SHA-256 checksum and an Ed25519 signature are published next to it.
## [0.0.5] - The readme sources describe the functions of the night batches, the decisions of the week and a corrected count of tests

- **`docs/DESIGN_PROPOSALS.md`:** short designs, not implemented, for the larger features that would change a public contract or span several repositories (command lifecycle, signed and expiring commands, bridge health topic, server gateway to the bridges, orchestrated board updates, shadow mode, signed safety state, multi-stage missions, replicated mission registry, historical access for OPC-UA, shared session store, two-slot image, ecosystem map).
- **The VISION-STREAMER README source no longer promises the Pi 5 ISP for USB cameras** (introduction and diagram, eight languages).
- **A page of keys and secrets:** `docs/KEYS.md` lists every key, secret and token of the ecosystem (release signing, firmware, sessions, service tokens, MQTT, backup) with where it lives, who makes it, how it is replaced and what to do if it is lost or leaks. It holds no key material.
- **README in the universal layout:** the README and its seven translations follow the layout that the four families share (22 sections in a fixed order), with an architecture picture and a repository-structure picture drawn from `docs/architecture.json` and `docs/structure.json`; the CI validator checks both pictures and the file tree.

- **The READMEs of fourteen more repositories are written from one source each:** the development server, the touch screen app, the industrial gateway, the local technician, the MQTT broker, the MTConnect adapter, node healing, the OPC-UA server, the ops agent, the orchestrator, the OS image rebuilder, the OS layer, the path planner and the physics replica now have a source in `readme_src/repos`, with the prose of their earlier READMEs kept in `readme_src/verbatim` and the shared sentences of the services in `readme_src/service_kit.py`.

- **The layout of the README is checked in the CI:** the validator runs `tools/universal_readme_check.py` and lists, as a warning, what differs from the universal layout of the README.

## [0.0.4] - Added the "Project status" traffic-light table to the README generator

- Added the "Project status" traffic-light table to the README generator: one row each for software, tests, real hardware and documentation, with the light taken only from the maturity, the test count and the hardware statement of the data file, in the eight languages and with only the light in the State column. `make_glance.py` writes and checks it together with the "At a glance" table.
- The reviewed line of the claims check for the Electro Hobby 3D updater follows its README again (the sentence about the two ecosystems grew), so the nightly check passes.
- The test counts of the "At a glance" data for the SERVER and the Android control app follow their READMEs again, so the nightly check of that section passes for them.
- The validator is the shared copy of the repositories again (it also checks the documentation links and the README section parity).
- Building no longer changes the version; raising it is the explicit `bump` command (`python tools/hydra_project_tool.py bump`). The build scripts only report the version they built, and CI fails if a build script runs a bump.
- The build and run scripts use the Python of the `.venv` directly instead of an activate script, and create the venv with the `py` launcher when there is one; CI fails if a script activates a venv.
- The brand generator no longer writes the banner of this repository: it is made, like every project banner, by the profile's `tools/project_banner.py`, and the generator keeps the icon and the map of the families.
- The banner follows the animated style of the ecosystem banners, with the name, the kind and the technologies of the project.
- Added `tools/hydra_project_tool.py`: the same `validate`, `test`, `version`, `status` and `bump` commands in every repository. The checks run with `HYDRA_UMC_CI=1` and fail if the version changes; only `bump` changes it.
- The nightly family check compares the shared tooling of every repository with its canonical copy (`sync_repo_tools.py --check`) and reports, as advisory, the consumers of the SDK that are not on its newest release tag; `check_all.sh --sync` runs the same two checks.
- The test counts of the orchestrator (126) and of the server (178) in the at-a-glance data are the ones their READMEs state.

## [0.0.3]

- New check `tools/check_claims.py` (module `claims`, 12 tests): it reads the English README of every repository of the family and fails when a sentence has a risk word (E-STOP, interlock, real-time, signed, mTLS, FDCAN, YOLO, AI-driven, autonomous, certified, ...) and no status marker next to it, unless the line is in `data/claims_reviewed.json`.
- The nightly family run and `tools/check_all.sh` run the claim check; the README documents the rule in the eight languages and carries the short safety and security status note.
- `docs/THREAT_MODEL.md` has a section that sets the capabilities a reader from outside concluded from the READMEs against what the repositories contain.
- The glance data, the catalogue and the README text follow the maturity that the manifests now declare.

## [0.0.2] - The At a glance tables

- **At a glance:** `tools/make_glance.py` inserts, or rewrites in place, the At a glance table in the README and its seven translations of every repository of the family, written from the manifest of each repository (version, maturity, stack, target) and from `data/glance.json` (test count when it is known, target, and one hardware statement chosen from a closed vocabulary that is translated once in the eight languages). It keeps the line endings of each file, never duplicates the section, and `--check` fails when a section is missing, misplaced or stale; `--repo NAME` limits it to one repository.
- **After a version bump:** run `python tools/make_glance.py --apply --repo NAME` to refresh the Version cell of that repository.
- **Nightly check:** the nightly workflow and `tools/check_all.sh` now compare the At a glance tables of all the sibling repositories with their manifests, so a table that was not refreshed after a version bump is reported.
- **This README:** the table of this repository is written by the same tool, so the labels are the ones used in the other repositories.

## [0.0.1] - The documentation and tooling hub of the ecosystem

- **Documents:** the architecture (layers, data flows, ports, trust boundaries), the interfaces and who owns each contract, the capability matrix (what is absent, builds, local, emulated, in use or verified, project by project), the security baseline, the threat model, the first vertical slice and the generated project catalogue. They are written from the READMEs, manifests, changelogs and documents of the other repositories, and mark what could not be traced.
- **Project catalogue:** `tools/make_catalog.py` writes the table from the manifests found next to this repository (`--check` for the whole table, `--check-structure` for which repositories exist and of what kind), with one curated sentence per repository.
- **Brand:** `tools/make_brand.py` writes the banner, the icon and the map of the families in the look of HYDRA-UMC.
- **READMEs:** `tools/make_readmes.py` writes the README of this repository in the eight languages (English, Spanish, French, Italian, German, Chinese, Japanese and European Portuguese) from one source, with the same sections and links in each.
- **Publication check:** `tools/publication_check.py` looks, in every repository of the family, for private keys, public IP addresses, personal e-mail addresses, tracked secret files, names of private documents, internal tracking codes, commits by someone else or with a co-author trailer, and (with `--history`) for lines that were committed and later removed. A key header or an address inside a test or conformance fixture, four small numbers that look like a version, and the name of an AI provider in a commit message are findings to review, not blocks; naming the assistant itself in a commit is a block.
- **Family check:** `tools/check_all.sh` runs the own `tools/ci_validate.py` of every repository next to this one and prints one PASS, FAIL or SKIP line each (a skipped check is never reported as a pass), then the checks of this repository; `--sync` adds the three sync scripts of HYDRA-UMC-SDK.
- **CI:** the baseline workflow runs the shared validation, the generator checks and the unit tests; a nightly workflow fetches the other repositories and compares them.
- **Shared checks:** `tools/ci_validate.py`, `tools/_doc_policy.py`, `tools/_readme_parity.py` and `bump_manifest_version.py` are the copies kept in sync by HYDRA-UMC-SDK, not re-implemented here.
