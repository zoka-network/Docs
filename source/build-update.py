"""Builds the Zoka Quantic Technology Brief of 28 Nov 2026 (English and Spanish).

    python source/build-update.py

The release brief: STARK v4, the exchange wallet server and the mining and
network work of 28 November. Every figure comes from the zokanetwork
repository (docs/PROOF-V4.md, docs/EXCHANGE-INTEGRATION.md,
docs/RELEASE-5.1.1.md, docs/XMRIG-PROXY.md, docs/RELEASE-5.1.6.md and the
wallet RPC source). Writes one HTML page per language next to this script and
prints each to PDF with a headless Chrome (set CHROME if it is not found).
Needs pypdf to check the result: eight A4 pages, each with text.
"""
import base64
import html
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

from pypdf import PdfReader

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LOGO = base64.b64encode((HERE / "zoka-logo-200.png").read_bytes()).decode()
PAGES = 8
REPO = "https://github.com/zoka-network/zokanetwork"

LINKS = {
    "proof": f"{REPO}/blob/main/docs/PROOF-V4.md",
    "exchange": f"{REPO}/blob/main/docs/EXCHANGE-INTEGRATION.md",
    "zokaid": f"{REPO}/blob/main/docs/ZOKA-ID.md",
    "proxy": f"{REPO}/blob/main/docs/XMRIG-PROXY.md",
    "node": f"{REPO}/releases/tag/v5.1.4",
    "zsilent": "https://github.com/zoka-network/zsilent-core/releases/tag/v5.1.6",
    "rpc": f"{REPO}/blob/main/src/quantic/stark_wallet/rpc.rs",
}

# (shape, v3, v4) — docs/PROOF-V4.md.
SIZE = [("2 → 2", 2.59, 0.74), ("4 → 2", 4.33, 0.74), ("8 → 2", 7.85, 0.79)]
PC_TIME = [("2 → 2", 2.09, 0.98), ("4 → 2", 3.72, 1.67), ("8 → 2", 13.95, 5.16)]
PHONE_TIME = [("2 → 2", 14.06, 5.83), ("4 → 2", 26.51, 10.33), ("8 → 2", 90.11, 27.01)]
METHODS = ["get_info", "get_balance", "get_address", "make_integrated_address", "split_integrated_address",
           "validate_address", "get_deposits", "get_transfer_by_txid", "estimate_fee", "transfer",
           "get_withdrawal", "get_withdrawals"]

TEXT = {
    "en": {
        "lang": "en",
        "file": "Zoka_Quantic_Technology_Brief_2026-11-28_EN.pdf",
        "sub": "TECHNOLOGY BRIEF / NOV 2026",
        "foot": "ZOKA QUANTIC / ZOKA.NETWORK",
        "dec": ".",
        "eyebrow": "ZOKA QUANTIC / TESTNET v3 / 28 NOV 2026",
        "title": "PRIVACY.<br>INFRASTRUCTURE.",
        "lede": "A new stage for Zoka: more compact STARK proofs, a consensus upgrade without restarting the chain, "
                "a wallet server designed for exchange integration, and mining that never works on an old chain.",
        "stats1": [("STARK PROOFS", "−89.9 %", "Maximum measured size reduction."),
                   ("RPC METHODS", "12", "Deposits, withdrawals and balance management."),
                   ("OWN RELAYS", "2", "With n0 network fallback.")],
        "ms_label": "RELEASE MILESTONES",
        "milestones": [("25 NOV", "5.1.0", "Consensus / STARK v4", "Height-based activation; light wallet engine."),
                       ("26 NOV", "5.1.1", "Node + integration", "RPC, integrated addresses, relays and signatures."),
                       ("27 NOV", "ZSilent 5.1.2", "Desktop wallet", "Interface, privacy and recovery updates; node 5.1.1."),
                       ("28 NOV", "5.1.4", "Mining and network",
                        "Zoka ID, in-step Stratum, peer list; ZSilent 5.1.6, ZKAPriv 4.1.1.")],
        "scope": "Scope: review of repository code, documentation and recorded tests. The network remains on testnet; "
                 "mainnet and external review are future milestones.",
        "legend": ("STARK v3", "STARK v4"),
        "s1_title": "STARK v4: efficiency",
        "s1_lede": "The circuit retains the same spending rules and reduces trace columns. Notes, the note tree, "
                   "nullifiers and addresses remain unchanged.",
        "size_title": "Proof size",
        "pc_title": "Proof generation time · PC",
        "notes": "notes",
        "s1_stats": [("V4 COLUMNS", "452", "Compared with 10,478 in v3 (8 → 2)."),
                     ("PC SPEEDUP", "2.70×", "8 → 2 shape; verification: 343 → 199 ms.")],
        "s2_title": "Performance and consensus",
        "s2_lede": "Measurements from the STARK v4 documentation: release build on PC and 32-bit Samsung A13. "
                   "These are benchmarks, not performance guarantees.",
        "phone_title": "Proof generation time · Android (32-bit)",
        "mem_title": "Peak memory · 8 → 2", "mem_label": "Peak memory",
        "ver_title": "Mobile verification · 8 → 2", "ver_label": "Time",
        "act_label": "HEIGHT-BASED ACTIVATION · NO CHAIN RESTART",
        "timeline": [("9,999", "v3 only"), ("10,000", "v4 active"), ("10,100", "v4 only"), ("10,645", "Mobile payment")],
        "act_text": "v3 grace period through block 10,099. First desktop v4 payment: 10,642; first mobile v4 payment: "
                    "10,645. Mainnet planned with v4 from genesis.",
        "s2_note": "Plonky3’s estimator retains the v3 result with the previous FRI parameters. The post-quantum "
                   "soundness of the proof remains subject to review.",
        "s3_title": "RPC for exchanges",
        "s3_lede": "Wallet JSON-RPC 2.0: a dedicated interface for custody and automated operations, separate from "
                   "the node API.",
        "arch_label": "INTEGRATION ARCHITECTURE  /  PRIVATE NETWORK",
        "arch": [("Exchange backend", "Accounting and requests", "JSON-RPC 2.0"),
                 ("Zoka Wallet RPC", "Hot wallet · STARK proofs", "Local HTTP"),
                 ("Zoka Full Node", "Chain validation", "P2P · RandomX")],
        "rpc_label": "WALLET RPC", "api_label": "NODE API",
        "start_label": "STARTING THE SERVER",
        "start_text": "Requires a local wallet, its password, a bearer token of at least 32 characters and the URL of "
                      "your own node. Listens on localhost by default.",
        "s3_stats": [("SYNCHRONIZATION", "10 s", "Incremental scanning."),
                     ("MAXIMUM BATCH", "50", "JSON-RPC requests."),
                     ("UNIT", "1 ZKA", "1,000,000 atoms.")],
        "s3_note": "This is not a public endpoint: each exchange runs its own instance and retains its keys. On testnet, "
                   "the CLI light wallet engine went from ~30 s per query to 0.2 s for balance and 0.3 s for history "
                   "after initial synchronization.",
        "s4_title": "Operational interface",
        "s4_lede": "Twelve methods cover the essential operations of an exchange wallet. Amounts are expressed in "
                   "whole atoms and tags as decimal strings.",
        "th": ("METHOD", "FUNCTION"),
        "methods": ["Synchronization and checkpoint status.", "Spendable, immature and reserved funds.",
                    "Short and full address.", "Creates an address with a customer tag.",
                    "Splits the short address and tag.", "Validates address format and type.",
                    "Received notes, tag, height and finality.", "Looks up deposits and withdrawal by txid.",
                    "Fee and number of inputs.", "Idempotent withdrawal by request_id.",
                    "Withdrawal status and confirmations.", "Withdrawal records."],
        "sec_label": "OPERATIONAL SECURITY", "sec_title": "Idempotency and reservations",
        "sec_text": "The exchange stores request_id before sending. Repeating the same request returns the existing "
                    "withdrawal; reusing the identifier with different parameters produces error -32004. Reserved "
                    "notes cannot be used in another pending payment.",
        "s5_title": "Integration test",
        "s5_lede": "Release 5.1.1 records a live testnet flow between ZKAPriv, a test exchange and ZSilent, carried "
                   "out on November 26.",
        "dep_label": "PRIVATE DEPOSIT  /  INTEGRATED ADDRESS", "dep_amount": "10 ZKA", "dep_block": "BLOCK 10,740",
        "dep_flow": [("ZKAPriv", "QR scan"), ("Wallet RPC", "Tag 4242"), ("Exchange", "Finalized: true")],
        "dep_text": "The tag is encrypted in the memo; the exchange assigns the deposit to the customer.",
        "wd_label": "WITHDRAWAL  /  DOUBLE-PAYMENT PROTECTION", "wd_amount": "1 ZKA", "wd_block": "BLOCK 10,762",
        "wd_flow": [("Exchange", "request_id"), ("Wallet RPC", "Proof in 2 s"), ("ZSilent", "Payment received")],
        "wd_text": "Retry: same withdrawal. Different amount with the same ID: error -32004.",
        "s5_stats": [("FEE · ZKA", "0.0002", "Two-note withdrawal."),
                     ("FINAL BALANCE · ZKA", "8.9998", "Change is not counted as a deposit.")],
        "s5_note": "Suggested policy in the guide: credit with finalized: true or 20 confirmations (~40 min), at the "
                   "discretion of the risk team. Tests documented by the project, not a commercial integration or an "
                   "independent audit. The test server was stopped after completion.",
        "s6_title": "Mining and network",
        "s6_lede": "Node 5.1.4 and ZSilent 5.1.6 (28 Nov) make mining safer to run and the network easier to read. "
                   "No consensus change.",
        "s6_cards": [
            ("ZOKA ID", "A fingerprint for every address",
             "A mosaic and a 20-character code computed from the short address, the same in ZSilent, ZKAPriv, the web "
             "wallet and ZokaScan. Before paying, compare the recipient’s code: a swapped address cannot keep it."),
            ("IN-STEP STRATUM", "No mining on an old chain",
             "The node hands XMRig work only when it is in step with the network: every peer has reported its tip "
             "and none is more than 2 blocks ahead. XMRig retries by itself; the CLI miner shows the download and "
             "starts XMRig at the tip."),
            ("MANY RIGS", "One connection, one address",
             "xmrig-proxy in nicehash mode in front of the node’s Stratum. Tested on Nov 28: 33 shares accepted, "
             "none rejected, a single connection, and block 12,075 found through the proxy."),
            ("PEERS", "Who is connected",
             "GET /peers on the node’s local API lists every session and names Zoka’s seeds. ZSilent’s peer table "
             "shows it; the public API does not name who connects."),
        ],
        "easy_label": "MINING WITHOUT FRICTION",
        "easy": [("ZSilent mines on start", "With the Stratum on, the node opens it before the wallet is unlocked: "
                  "the payout address is public."),
                 ("Windows Defender", "ZSilent and the CLI miner explain the block and open Windows Security; they "
                  "never change the antivirus."),
                 ("A free port", "If port 3333 is taken, the CLI miner uses the next free one and says so.")],
        "s6_stats": [("ZOKA ID", "20", "Characters, 80 bits of the address."),
                     ("IN STEP", "≤ 2", "Blocks behind the best peer."),
                     ("THROUGH THE PROXY", "12,075", "Block mined on Nov 28.")],
        "s6_note": "Seeds updated to 5.1.4 on Nov 28; checkpoint 12,240 was then signed by 2 of the 3 authority keys.",
        "s7_title": "Infrastructure and next steps",
        "s7_lede": "Version 5.1.4 works with every node from 5.1.0 on. Since then the only consensus change is "
                   "STARK v4; the RPC, relays, Zoka ID, in-step Stratum and peer list need no fork.",
        "conn_label": "CONNECTIVITY", "conn_title": "Own relays",
        "conn_text": "relay1.zoka.network and relay2.zoka.network. n0 remains for fallback and discovery. Tor is "
                     "optional.",
        "dist_label": "DISTRIBUTION", "dist_title": "Signed releases",
        "dist_text": "Hybrid Ed25519 + ML-DSA-65 signature on SHA256SUMS.txt; verified with zoka release verify.",
        "s7_stats": [("INTERVAL", "120 s", "Target block interval."),
                     ("PAYMENTS / BLOCK", "16", "Current limit."),
                     ("THEORETICAL TPS", "0.13", "11,520 payments/day.")],
        "mat_label": "MATURITY  /  MAINNET REQUIREMENTS",
        "maturity": [("IMPLEMENTED", "RPC, integrated addresses, withdrawals, Zoka ID and safe mining",
                      "Validated in internal and testnet tests."),
                     ("PENDING", "External review and operational resilience",
                      "Audit cryptography, recovery, reorgs and RPC load."),
                     ("TARGET", "Mainnet · Q4 2027", "Subject to external review; 2-of-3 key checkpoints.")],
        "ref_label": "OFFICIAL REFERENCES  /  CODE AND DOCUMENTATION", "open": "OPEN ›",
        "refs": [("Proof v4 — activation and benchmarks", "proof"),
                 ("Exchange integration — guide and methods", "exchange"),
                 ("Zoka ID — specification and test vectors", "zokaid"),
                 ("Mining with many rigs — xmrig-proxy", "proxy"),
                 ("Node and CLI miner 5.1.4 — release", "node"),
                 ("ZSilent 5.1.6 — release", "zsilent"),
                 ("Wallet RPC — source code", "rpc")],
        "s7_note": "Data as of Nov 28, 2026. Review of project sources; benchmarks were not reproduced and the code "
                   "was not independently audited.",
    },
    "es": {
        "lang": "es",
        "file": "Zoka_Quantic_Technology_Brief_2026-11-28_ES.pdf",
        "sub": "INFORME TÉCNICO / NOV 2026",
        "foot": "ZOKA QUANTIC / ZOKA.NETWORK",
        "dec": ",",
        "eyebrow": "ZOKA QUANTIC / TESTNET v3 / 28 NOV 2026",
        "title": "PRIVACIDAD.<br>INFRAESTRUCTURA.",
        "lede": "Una nueva etapa para Zoka: pruebas STARK más compactas, una actualización de consenso sin reiniciar "
                "la cadena, un servidor de billetera pensado para exchanges y una minería que nunca trabaja sobre una "
                "cadena vieja.",
        "stats1": [("PRUEBAS STARK", "−89,9 %", "Mayor reducción de tamaño medida."),
                   ("MÉTODOS RPC", "12", "Depósitos, retiros y saldos."),
                   ("RELAYS PROPIOS", "2", "Con la red de n0 de respaldo.")],
        "ms_label": "HITOS DE LAS VERSIONES",
        "milestones": [("25 NOV", "5.1.0", "Consenso / STARK v4", "Activación por altura; motor liviano de billetera."),
                       ("26 NOV", "5.1.1", "Nodo + integración", "RPC, direcciones integradas, relays y firmas."),
                       ("27 NOV", "ZSilent 5.1.2", "Billetera de escritorio",
                        "Interfaz, privacidad y recuperación; nodo 5.1.1."),
                       ("28 NOV", "5.1.4", "Minería y red",
                        "Zoka ID, Stratum al día, lista de pares; ZSilent 5.1.6, ZKAPriv 4.1.1.")],
        "scope": "Alcance: revisión del código del repositorio, la documentación y las pruebas registradas. La red "
                 "sigue en testnet; la mainnet y la revisión externa son hitos futuros.",
        "legend": ("STARK v3", "STARK v4"),
        "s1_title": "STARK v4: eficiencia",
        "s1_lede": "El circuito mantiene las mismas reglas de gasto y reduce las columnas de la traza. Las notas, el "
                   "árbol de notas, los anuladores y las direcciones no cambian.",
        "size_title": "Tamaño de la prueba",
        "pc_title": "Tiempo de generación · PC",
        "notes": "notas",
        "s1_stats": [("COLUMNAS v4", "452", "Contra 10.478 en la v3 (8 → 2)."),
                     ("MÁS RÁPIDA EN PC", "2,70×", "Forma 8 → 2; verificación: 343 → 199 ms.")],
        "s2_title": "Rendimiento y consenso",
        "s2_lede": "Mediciones de la documentación de STARK v4: compilación release en PC y en un Samsung A13 de "
                   "32 bits. Son mediciones, no garantías de rendimiento.",
        "phone_title": "Tiempo de generación · Android (32 bits)",
        "mem_title": "Memoria máxima · 8 → 2", "mem_label": "Memoria máxima",
        "ver_title": "Verificación en el teléfono · 8 → 2", "ver_label": "Tiempo",
        "act_label": "ACTIVACIÓN POR ALTURA · SIN REINICIAR LA CADENA",
        "timeline": [("9.999", "solo v3"), ("10.000", "v4 activa"), ("10.100", "solo v4"),
                     ("10.645", "Pago desde el teléfono")],
        "act_text": "La v3 se acepta hasta el bloque 10.099. Primer pago v4 desde la PC: 10.642; desde el teléfono: "
                    "10.645. La mainnet arranca con la v4 desde el génesis.",
        "s2_note": "El estimador de Plonky3 mantiene el resultado de la v3 con los parámetros FRI anteriores. La "
                   "solidez postcuántica de la prueba sigue sujeta a revisión.",
        "s3_title": "RPC para exchanges",
        "s3_lede": "Billetera JSON-RPC 2.0: una interfaz propia para custodia y operaciones automáticas, separada de "
                   "la API del nodo.",
        "arch_label": "ARQUITECTURA DE INTEGRACIÓN  /  RED PRIVADA",
        "arch": [("Backend del exchange", "Contabilidad y pedidos", "JSON-RPC 2.0"),
                 ("Zoka Wallet RPC", "Billetera caliente · pruebas STARK", "HTTP local"),
                 ("Nodo completo de Zoka", "Valida la cadena", "P2P · RandomX")],
        "rpc_label": "WALLET RPC", "api_label": "API DEL NODO",
        "start_label": "ARRANQUE DEL SERVIDOR",
        "start_text": "Necesita una billetera local, su contraseña, un token bearer de 32 caracteres o más y la URL de "
                      "tu propio nodo. Por defecto escucha solo en localhost.",
        "s3_stats": [("SINCRONIZACIÓN", "10 s", "Lectura incremental."),
                     ("LOTE MÁXIMO", "50", "Pedidos JSON-RPC."),
                     ("UNIDAD", "1 ZKA", "1.000.000 de átomos.")],
        "s3_note": "No es un servicio público: cada exchange corre su propia instancia y guarda sus claves. En la "
                   "testnet, el motor liviano de la billetera pasó de ~30 s por consulta a 0,2 s para el saldo y "
                   "0,3 s para el historial, después de la primera sincronización.",
        "s4_title": "Interfaz de operación",
        "s4_lede": "Doce métodos cubren lo esencial de la billetera de un exchange. Los montos van en átomos enteros "
                   "y los códigos de cliente, como texto decimal.",
        "th": ("MÉTODO", "FUNCIÓN"),
        "methods": ["Estado de la sincronización y del checkpoint.", "Fondos gastables, inmaduros y reservados.",
                    "Dirección corta y completa.", "Crea una dirección con un código de cliente.",
                    "Separa la dirección corta y el código.", "Valida el formato y el tipo de dirección.",
                    "Notas recibidas, código, altura y firmeza.", "Busca depósitos y retiros por txid.",
                    "Comisión y cantidad de entradas.", "Retiro idempotente por request_id.",
                    "Estado y confirmaciones de un retiro.", "Registro de retiros."],
        "sec_label": "SEGURIDAD OPERATIVA", "sec_title": "Idempotencia y reservas",
        "sec_text": "El exchange guarda el request_id antes de enviar. Repetir el mismo pedido devuelve el retiro "
                    "existente; reusar el identificador con otros datos da el error -32004. Las notas reservadas no "
                    "se pueden usar en otro pago pendiente.",
        "s5_title": "Prueba de integración",
        "s5_lede": "La versión 5.1.1 registra un flujo en vivo en la testnet entre ZKAPriv, un exchange de prueba y "
                   "ZSilent, hecho el 26 de noviembre.",
        "dep_label": "DEPÓSITO PRIVADO  /  DIRECCIÓN INTEGRADA", "dep_amount": "10 ZKA", "dep_block": "BLOQUE 10.740",
        "dep_flow": [("ZKAPriv", "Lee el QR"), ("Wallet RPC", "Código 4242"), ("Exchange", "Finalized: true")],
        "dep_text": "El código viaja cifrado en el memo; el exchange le asigna el depósito al cliente.",
        "wd_label": "RETIRO  /  PROTECCIÓN CONTRA PAGOS DOBLES", "wd_amount": "1 ZKA", "wd_block": "BLOQUE 10.762",
        "wd_flow": [("Exchange", "request_id"), ("Wallet RPC", "Prueba en 2 s"), ("ZSilent", "Pago recibido")],
        "wd_text": "Reintento: el mismo retiro. Otro monto con el mismo ID: error -32004.",
        "s5_stats": [("COMISIÓN · ZKA", "0,0002", "Retiro con dos notas."),
                     ("SALDO FINAL · ZKA", "8,9998", "El vuelto no cuenta como depósito.")],
        "s5_note": "Política sugerida en la guía: acreditar con finalized: true o con 20 confirmaciones (~40 min), "
                   "según decida el área de riesgo. Pruebas documentadas por el proyecto, no una integración "
                   "comercial ni una auditoría independiente. El servidor de prueba se apagó al terminar.",
        "s6_title": "Minería y red",
        "s6_lede": "El nodo 5.1.4 y ZSilent 5.1.6 (28 de noviembre) hacen que minar sea más seguro y que la red se "
                   "entienda mejor. Sin cambios de consenso.",
        "s6_cards": [
            ("ZOKA ID", "Una huella para cada dirección",
             "Un mosaico y un código de 20 caracteres que salen de la dirección corta, iguales en ZSilent, ZKAPriv, "
             "la billetera web y ZokaScan. Antes de pagar, compará el código del destinatario: una dirección cambiada "
             "no puede mantenerlo."),
            ("STRATUM AL DÍA", "Nada de minar sobre una cadena vieja",
             "El nodo le da trabajo a XMRig solo cuando está al día con la red: todos sus pares le dijeron su punta y "
             "ninguno está más de 2 bloques adelante. XMRig reintenta solo; el minero CLI muestra la descarga y "
             "arranca XMRig en la punta."),
            ("MUCHOS EQUIPOS", "Una conexión, una dirección",
             "xmrig-proxy en modo nicehash delante del Stratum del nodo. Probado el 28/11: 33 aciertos aceptados, "
             "ninguno rechazado, una sola conexión, y el bloque 12.075 salió por el proxy."),
            ("PARES", "Quién está conectado",
             "GET /peers, en la API local del nodo, lista cada sesión y nombra a las semillas de Zoka. La tabla de "
             "pares de ZSilent lo muestra; la API pública no nombra a quien se conecta."),
        ],
        "easy_label": "MINAR SIN VUELTAS",
        "easy": [("ZSilent mina al abrirse", "Con el Stratum encendido, el nodo lo abre antes del desbloqueo: la "
                  "dirección de cobro es pública."),
                 ("Windows Defender", "ZSilent y el minero CLI explican el bloqueo y abren Seguridad de Windows; "
                  "nunca cambian el antivirus."),
                 ("Un puerto libre", "Si el 3333 está ocupado, el minero CLI usa el siguiente libre y lo avisa.")],
        "s6_stats": [("ZOKA ID", "20", "Caracteres, 80 bits de la dirección."),
                     ("AL DÍA", "≤ 2", "Bloques detrás del mejor par."),
                     ("POR EL PROXY", "12.075", "Bloque minado el 28/11.")],
        "s6_note": "Las semillas pasaron a la 5.1.4 el 28/11; después, el checkpoint 12.240 lo firmaron 2 de las 3 "
                   "claves de la autoridad.",
        "s7_title": "Infraestructura y próximos pasos",
        "s7_lede": "La versión 5.1.4 funciona con todos los nodos desde la 5.1.0. Desde entonces, el único cambio de "
                   "consenso es STARK v4; el RPC, los relays, el Zoka ID, el Stratum al día y la lista de pares no "
                   "necesitan un fork.",
        "conn_label": "CONECTIVIDAD", "conn_title": "Relays propios",
        "conn_text": "relay1.zoka.network y relay2.zoka.network. n0 queda de respaldo y para encontrar nodos. Tor es "
                     "opcional.",
        "dist_label": "DISTRIBUCIÓN", "dist_title": "Versiones firmadas",
        "dist_text": "Firma híbrida Ed25519 + ML-DSA-65 sobre SHA256SUMS.txt; se verifica con zoka release verify.",
        "s7_stats": [("INTERVALO", "120 s", "Tiempo objetivo entre bloques."),
                     ("PAGOS / BLOQUE", "16", "Tope actual."),
                     ("TPS TEÓRICO", "0,13", "11.520 pagos por día.")],
        "mat_label": "MADUREZ  /  REQUISITOS DE LA MAINNET",
        "maturity": [("HECHO", "RPC, direcciones integradas, retiros, Zoka ID y minería segura",
                      "Validado en pruebas internas y en la testnet."),
                     ("PENDIENTE", "Revisión externa y resiliencia operativa",
                      "Auditar criptografía, recuperación, reorganizaciones y carga del RPC."),
                     ("OBJETIVO", "Mainnet · Q4 2027", "Sujeta a la revisión externa; checkpoints de 2 de 3 claves.")],
        "ref_label": "REFERENCIAS OFICIALES  /  CÓDIGO Y DOCUMENTACIÓN", "open": "ABRIR ›",
        "refs": [("Prueba v4: activación y mediciones", "proof"),
                 ("Integración de exchanges: guía y métodos", "exchange"),
                 ("Zoka ID: especificación y vectores de prueba", "zokaid"),
                 ("Minar con muchos equipos: xmrig-proxy", "proxy"),
                 ("Nodo y minero CLI 5.1.4: versión publicada", "node"),
                 ("ZSilent 5.1.6: versión publicada", "zsilent"),
                 ("Wallet RPC: código fuente", "rpc")],
        "s7_note": "Datos al 28 de noviembre de 2026. Revisión de las fuentes del proyecto; las mediciones no se "
                   "repitieron y el código no tiene auditoría independiente.",
    },
}

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #0a0c10; }
body { font-family: 'Lato', 'Segoe UI', Arial, sans-serif; color: #e8eaf0;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
a { color: inherit; text-decoration: none; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; background: #0a0c10;
  padding: 15mm 15mm 0 15mm; break-after: page; }
.page:last-child { break-after: auto; }
.grid { position: absolute; top: 0; right: 0; width: 72mm; height: 34mm;
  background-image: linear-gradient(rgba(255,255,255,.055) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.055) 1px, transparent 1px);
  background-size: 7mm 7mm; -webkit-mask-image: linear-gradient(to left, #000 30%, transparent); }
.head { display: flex; align-items: center; gap: 4mm; padding-bottom: 5mm; border-bottom: .3mm solid #232733; }
.head img { width: 12.5mm; height: 12.5mm; mix-blend-mode: lighten; }
.brand { font-weight: 900; font-size: 13.5pt; color: #fff; }
.brand-sub { font-size: 7pt; letter-spacing: .5pt; color: #9aa0ad; margin-top: .8mm; }
.foot { position: absolute; left: 15mm; right: 15mm; bottom: 12mm; display: flex; justify-content: space-between;
  border-top: .3mm solid #232733; padding-top: 4mm; font-size: 7pt; letter-spacing: .5pt; color: #8a90a0; }
.foot .num { color: #f06aa6; font-weight: 700; }
.pink { color: #f06aa6; }
.eyebrow { margin-top: 11mm; font-size: 8.5pt; font-weight: 700; letter-spacing: .7pt; color: #f06aa6; }
h1.cover { font-size: 44pt; line-height: 1.04; font-weight: 900; color: #fff; margin-top: 7mm; }
.lede { font-size: 11.5pt; line-height: 1.45; color: #b9bfcc; margin-top: 6mm; max-width: 172mm; }
.section-head { display: flex; align-items: baseline; gap: 4mm; margin-top: 10mm; }
.section-num { font-size: 26pt; color: #f06aa6; font-weight: 900; }
.section-title { font-size: 26pt; font-weight: 900; color: #fff; }
.section-lede { font-size: 10pt; color: #a9afbc; line-height: 1.45; margin-top: 4mm; }
.label { font-size: 7.5pt; font-weight: 700; letter-spacing: .6pt; color: #f06aa6; margin-top: 7mm; }
.box { border: .3mm solid #262b38; background: #12151c; border-radius: 4mm; padding: 5.5mm 6mm; margin-top: 4mm; }
.box-title { font-size: 12.5pt; font-weight: 700; color: #fff; }
.stats { display: grid; gap: 4mm; margin-top: 6mm; }
.stats.n2 { grid-template-columns: 1fr 1fr; } .stats.n3 { grid-template-columns: 1fr 1fr 1fr; }
.stat { border: .3mm solid #262b38; background: #12151c; border-radius: 4mm; padding: 5.5mm 6mm; }
.stat-label { font-size: 7.5pt; font-weight: 700; letter-spacing: .5pt; color: #d6dae3; }
.stat-value { font-size: 27pt; font-weight: 900; color: #fff; margin-top: 3mm; }
.stat-text { font-size: 8pt; color: #9aa0ad; margin-top: 2mm; line-height: 1.4; }
.ms { border: .3mm solid #262b38; background: #12151c; border-radius: 4mm; padding: 4mm 6mm; margin-top: 3mm;
  display: flex; align-items: center; gap: 6mm; }
.ms-left { width: 40mm; } .ms-date { font-size: 8pt; font-weight: 700; color: #f06aa6; }
.ms-ver { font-size: 15pt; font-weight: 900; color: #fff; margin-top: 1mm; }
.ms-name { font-size: 11.5pt; font-weight: 700; color: #fff; }
.ms-sub { font-size: 8.5pt; color: #a9afbc; margin-top: 1.2mm; }
.small { font-size: 8pt; color: #8f95a3; line-height: 1.45; margin-top: 6mm; }
.legend { display: flex; gap: 8mm; margin-top: 4mm; font-size: 8pt; color: #a9afbc; }
.sw { display: inline-block; width: 6mm; height: 2.6mm; border-radius: 1mm; margin-right: 2mm; vertical-align: middle; }
.sw.v3 { background: #6e7480; } .sw.v4 { background: #f06aa6; }
.chart-title { font-size: 12.5pt; font-weight: 700; color: #fff; margin-bottom: 3mm; }
.bar-group { margin-top: 3.4mm; }
.bar-name { font-size: 8pt; color: #d6dae3; margin-bottom: 1.2mm; }
.bar-row { display: flex; align-items: center; gap: 4mm; margin-top: 1.1mm; }
.bar-track { flex: 1; height: 2.8mm; background: #22262f; border-radius: 1.4mm; overflow: hidden; }
.bar { height: 100%; border-radius: 1.4mm; } .bar.v3 { background: #6e7480; } .bar.v4 { background: #f06aa6; }
.bar-val { width: 20mm; text-align: right; font-size: 8.5pt; font-weight: 700; color: #fff; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
.tl { position: relative; display: flex; justify-content: space-between; margin-top: 2mm; }
.tl::before { content: ""; position: absolute; left: 6mm; right: 6mm; top: 9.6mm; height: .5mm;
  background: linear-gradient(90deg, #6e7480 0 33%, #f06aa6 33% 100%); }
.tl-item { position: relative; text-align: center; width: 36mm; }
.tl-num { font-size: 11pt; font-weight: 700; color: #fff; }
.tl-dot { width: 3.6mm; height: 3.6mm; border-radius: 50%; background: #f06aa6; margin: 2mm auto 0; }
.tl-item:first-child .tl-dot { background: #6e7480; }
.tl-sub { font-size: 7.5pt; color: #9aa0ad; margin-top: 2mm; }
.tl-text { font-size: 9pt; color: #d6dae3; line-height: 1.5; margin-top: 6mm; }
.flow { display: flex; align-items: center; gap: 3mm; margin-top: 5mm; }
.flow-box { flex: 1; border: .3mm solid #2a2f3c; background: #161a23; border-radius: 3mm; padding: 4.5mm 3mm;
  text-align: center; }
.flow-name { font-size: 11pt; font-weight: 700; color: #fff; }
.flow-sub { font-size: 8pt; color: #a9afbc; margin-top: 1.5mm; }
.flow-tag { font-size: 7.5pt; font-weight: 700; color: #f06aa6; margin-top: 3mm; }
.flow-arrow { color: #f06aa6; font-size: 13pt; }
.code-label { font-size: 7.5pt; font-weight: 700; letter-spacing: .5pt; color: #9aa0ad; margin-top: 4.5mm; }
.code { font-family: Consolas, 'Courier New', monospace; font-size: 11pt; color: #e8eaf0; margin-top: 1.5mm; }
.rule { border-top: .3mm solid #262b38; margin-top: 5mm; }
.box-text { font-size: 8.5pt; color: #a9afbc; line-height: 1.45; margin-top: 3.5mm; }
.methods { width: 100%; border-collapse: collapse; margin-top: 1mm; }
.methods th { text-align: left; font-size: 7.5pt; letter-spacing: .5pt; color: #f06aa6; padding: 2.5mm 0;
  border-bottom: .3mm solid #262b38; }
.methods td { padding: 2.6mm 0; border-bottom: .3mm solid #1d212b; font-size: 8.5pt; color: #b9bfcc; }
.methods td.m { font-family: Consolas, 'Courier New', monospace; font-size: 9.5pt; color: #e8eaf0; width: 50%; }
.amount-row { display: flex; justify-content: space-between; align-items: baseline; margin-top: 3mm; }
.amount { font-size: 30pt; font-weight: 900; color: #fff; }
.block { font-size: 9pt; font-weight: 700; color: #f06aa6; }
.cards4 { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin-top: 5mm; }
.card { border: .3mm solid #262b38; background: #12151c; border-radius: 4mm; padding: 5mm 5.5mm; }
.card-label { font-size: 7.5pt; font-weight: 700; letter-spacing: .5pt; color: #f06aa6; }
.card-title { font-size: 11.5pt; font-weight: 700; color: #fff; margin-top: 2.5mm; }
.card-text { font-size: 8.3pt; color: #a9afbc; line-height: 1.45; margin-top: 2.5mm; }
.easy { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 4mm; }
.easy-title { font-size: 9.5pt; font-weight: 700; color: #fff; }
.easy-text { font-size: 8pt; color: #a9afbc; line-height: 1.4; margin-top: 1.5mm; }
.mat { display: flex; gap: 6mm; padding: 2.4mm 0; border-top: .3mm solid #262b38; }
.mat-tag { width: 30mm; font-size: 7.5pt; font-weight: 700; letter-spacing: .5pt; color: #d6dae3; padding-top: .8mm; }
.mat-tag.p { color: #f06aa6; }
.mat-title { font-size: 10.5pt; font-weight: 700; color: #fff; }
.mat-sub { font-size: 8pt; color: #9aa0ad; margin-top: 1mm; }
.ref { display: flex; justify-content: space-between; padding: 1.25mm 0; font-size: 9.5pt; font-weight: 700; color: #e8eaf0; }
.ref a.open { color: #f06aa6; font-size: 8pt; }
"""


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def num(value: float, t: dict) -> str:
    text = f"{value:.2f}"
    return text.replace(".", t["dec"])


def frame(t: dict, number: int, body: str) -> str:
    return f"""<section class="page"><div class="grid"></div>
<div class="head"><img src="data:image/png;base64,{LOGO}" alt="">
<div><div class="brand">ZOKA QUANTIC</div><div class="brand-sub">{t["sub"]}</div></div></div>
{body}
<div class="foot"><span>{t["foot"]}</span><span class="num">{number:02d} / {PAGES:02d}</span></div></section>"""


def section(number: int, title: str, lede: str) -> str:
    return (f'<div class="section-head"><span class="section-num">{number:02d}</span>'
            f'<span class="section-title">{esc(title)}</span></div><p class="section-lede">{esc(lede)}</p>')


def stats(items, cols: int) -> str:
    cells = "".join(f'<div class="stat"><div class="stat-label">{esc(a)}</div><div class="stat-value">{esc(b)}</div>'
                    f'<div class="stat-text">{esc(c)}</div></div>' for a, b, c in items)
    return f'<div class="stats n{cols}">{cells}</div>'


def legend(t: dict) -> str:
    v3, v4 = t["legend"]
    return f'<div class="legend"><span><i class="sw v3"></i>{v3}</span><span><i class="sw v4"></i>{v4}</span></div>'


def bars(t: dict, title: str, rows, unit: str) -> str:
    top = max(max(a, b) for _, a, b in rows)
    groups = []
    for shape, v3, v4 in rows:
        groups.append(
            f'<div class="bar-group"><div class="bar-name">{shape} {t["notes"]}</div>'
            f'<div class="bar-row"><div class="bar-track"><div class="bar v3" style="width:{v3 / top * 100:.1f}%"></div></div>'
            f'<div class="bar-val">{num(v3, t)} {unit}</div></div>'
            f'<div class="bar-row"><div class="bar-track"><div class="bar v4" style="width:{v4 / top * 100:.1f}%"></div></div>'
            f'<div class="bar-val">{num(v4, t)} {unit}</div></div></div>')
    return f'<div class="box"><div class="chart-title">{esc(title)}</div>{"".join(groups)}</div>'


def pair_bars(title: str, label: str, a: str, b: str, ratio: float) -> str:
    return (f'<div class="box"><div class="chart-title">{esc(title)}</div><div class="bar-name">{esc(label)}</div>'
            f'<div class="bar-row"><div class="bar-track"><div class="bar v3" style="width:100%"></div></div>'
            f'<div class="bar-val">{a}</div></div>'
            f'<div class="bar-row"><div class="bar-track"><div class="bar v4" style="width:{ratio * 100:.1f}%"></div></div>'
            f'<div class="bar-val">{b}</div></div></div>')


def flow(steps) -> str:
    parts = []
    for index, step in enumerate(steps):
        if index:
            parts.append('<div class="flow-arrow">→</div>')
        name, sub, *tag = step
        tag_html = f'<div class="flow-tag">{esc(tag[0])}</div>' if tag else ""
        parts.append(f'<div class="flow-box"><div class="flow-name">{esc(name)}</div>'
                     f'<div class="flow-sub">{esc(sub)}</div>{tag_html}</div>')
    return f'<div class="flow">{"".join(parts)}</div>'


def page1(t: dict) -> str:
    milestones = "".join(
        f'<div class="ms"><div class="ms-left"><div class="ms-date">{d}</div><div class="ms-ver">{esc(v)}</div></div>'
        f'<div><div class="ms-name">{esc(n)}</div><div class="ms-sub">{esc(s)}</div></div></div>'
        for d, v, n, s in t["milestones"])
    body = (f'<div class="eyebrow">{t["eyebrow"]}</div><h1 class="cover">{t["title"]}</h1>'
            f'<p class="lede">{esc(t["lede"])}</p>{stats(t["stats1"], 3)}'
            f'<div class="label">{t["ms_label"]}</div>{milestones}<p class="small">{esc(t["scope"])}</p>')
    return frame(t, 1, body)


def page2(t: dict) -> str:
    body = (section(1, t["s1_title"], t["s1_lede"]) + legend(t) + bars(t, t["size_title"], SIZE, "MB")
            + bars(t, t["pc_title"], PC_TIME, "s") + stats(t["s1_stats"], 2))
    return frame(t, 2, body)


def page3(t: dict) -> str:
    timeline = "".join(f'<div class="tl-item"><div class="tl-num">{a}</div><div class="tl-dot"></div>'
                       f'<div class="tl-sub">{esc(b)}</div></div>' for a, b in t["timeline"])
    v = "1,308 ms" if t["lang"] == "en" else "1.308 ms"
    body = (section(2, t["s2_title"], t["s2_lede"]) + legend(t) + bars(t, t["phone_title"], PHONE_TIME, "s")
            + '<div class="two">' + pair_bars(t["mem_title"], t["mem_label"], "741 MB", "100 MB", 100 / 741)
            + pair_bars(t["ver_title"], t["ver_label"], v, "634 ms", 634 / 1308) + '</div>'
            + f'<div class="label">{t["act_label"]}</div><div class="box"><div class="tl">{timeline}</div>'
            + f'<p class="tl-text">{esc(t["act_text"])}</p></div><p class="small">{esc(t["s2_note"])}</p>')
    return frame(t, 3, body)


def page4(t: dict) -> str:
    body = (section(3, t["s3_title"], t["s3_lede"])
            + f'<div class="box"><div class="card-label">{t["arch_label"]}</div>{flow(t["arch"])}<div class="rule"></div>'
            + f'<div class="code-label">{t["rpc_label"]}</div><div class="code">127.0.0.1:18090/json_rpc</div>'
            + f'<div class="code-label">{t["api_label"]}</div><div class="code">127.0.0.1:9140</div></div>'
            + f'<div class="label">{t["start_label"]}</div><div class="box">'
            + '<div class="code">zoka quantic-pq-wallet-rpc --network testnet</div>'
            + f'<p class="box-text">{esc(t["start_text"])}</p></div>'
            + stats(t["s3_stats"], 3) + f'<p class="small">{esc(t["s3_note"])}</p>')
    return frame(t, 4, body)


def page5(t: dict) -> str:
    rows = "".join(f'<tr><td class="m">{m}</td><td>{esc(d)}</td></tr>' for m, d in zip(METHODS, t["methods"]))
    body = (section(4, t["s4_title"], t["s4_lede"])
            + f'<div class="box"><table class="methods"><tr><th>{t["th"][0]}</th><th>{t["th"][1]}</th></tr>{rows}</table></div>'
            + f'<div class="box"><div class="card-label">{t["sec_label"]}</div>'
            + f'<div class="box-title" style="margin-top:2.5mm">{esc(t["sec_title"])}</div>'
            + f'<p class="box-text">{esc(t["sec_text"])}</p></div>')
    return frame(t, 5, body)


def page6(t: dict) -> str:
    def money(label, amount, block, steps, text):
        return (f'<div class="box"><div class="card-label">{label}</div><div class="amount-row">'
                f'<span class="amount">{amount}</span><span class="block">{block}</span></div>'
                f'{flow(steps)}<p class="box-text">{esc(text)}</p></div>')
    body = (section(5, t["s5_title"], t["s5_lede"])
            + money(t["dep_label"], t["dep_amount"], t["dep_block"], t["dep_flow"], t["dep_text"])
            + money(t["wd_label"], t["wd_amount"], t["wd_block"], t["wd_flow"], t["wd_text"])
            + stats(t["s5_stats"], 2) + f'<p class="small">{esc(t["s5_note"])}</p>')
    return frame(t, 6, body)


def page7(t: dict) -> str:
    cards = "".join(f'<div class="card"><div class="card-label">{esc(a)}</div><div class="card-title">{esc(b)}</div>'
                    f'<p class="card-text">{esc(c)}</p></div>' for a, b, c in t["s6_cards"])
    easy = "".join(f'<div><div class="easy-title">{esc(a)}</div><p class="easy-text">{esc(b)}</p></div>'
                   for a, b in t["easy"])
    body = (section(6, t["s6_title"], t["s6_lede"]) + f'<div class="cards4">{cards}</div>'
            + f'<div class="label">{t["easy_label"]}</div><div class="box"><div class="easy">{easy}</div></div>'
            + stats(t["s6_stats"], 3) + f'<p class="small">{esc(t["s6_note"])}</p>')
    return frame(t, 7, body)


def page8(t: dict) -> str:
    mats = "".join(f'<div class="mat"><div class="mat-tag{" p" if i else ""}">{a}</div>'
                   f'<div><div class="mat-title">{esc(b)}</div><div class="mat-sub">{esc(c)}</div></div></div>'
                   for i, (a, b, c) in enumerate(t["maturity"]))
    refs = "".join(f'<div class="ref"><span>{esc(name)}</span><a class="open" href="{LINKS[key]}">{t["open"]}</a></div>'
                   for name, key in t["refs"])
    body = (section(7, t["s7_title"], t["s7_lede"])
            + f'<div class="two" style="margin-top:5mm"><div class="card"><div class="card-label">{t["conn_label"]}</div>'
            + f'<div class="card-title">{esc(t["conn_title"])}</div><p class="card-text">{esc(t["conn_text"])}</p></div>'
            + f'<div class="card"><div class="card-label">{t["dist_label"]}</div><div class="card-title">{esc(t["dist_title"])}</div>'
            + f'<p class="card-text">{esc(t["dist_text"])}</p></div></div>'
            + stats(t["s7_stats"], 3) + f'<div class="label">{t["mat_label"]}</div><div style="margin-top:2mm">{mats}</div>'
            + f'<div class="label">{t["ref_label"]}</div><div style="margin-top:1.5mm">{refs}</div>'
            + f'<p class="small" style="margin-top:3mm">{esc(t["s7_note"])}</p>')
    return frame(t, 8, body)


def document(t: dict) -> str:
    pages = "".join(page(t) for page in (page1, page2, page3, page4, page5, page6, page7, page8))
    title = "Zoka Quantic — Technology Brief" if t["lang"] == "en" else "Zoka Quantic — Informe técnico"
    return f"""<!doctype html><html lang="{t["lang"]}"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{pages}</body></html>"""


def find_chrome() -> str:
    candidates = [
        os.environ.get("CHROME", ""),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
    ]
    for candidate in candidates:
        if candidate and pathlib.Path(candidate).is_file():
            return candidate
    raise SystemExit("Chrome not found: set CHROME to its path")


def print_pdf(chrome: str, page: pathlib.Path, out: pathlib.Path) -> None:
    # Chrome may hold a file of its profile for a moment after it exits.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run(
            [chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-first-run",
             f"--user-data-dir={profile}", "--virtual-time-budget=15000",
             f"--print-to-pdf={out}", page.as_uri()],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180,
        )
    reader = PdfReader(str(out))
    texts = [p.extract_text() or "" for p in reader.pages]
    if len(texts) != PAGES or any(not text.strip() for text in texts):
        raise SystemExit(f"{out.name}: expected {PAGES} pages with text, got {len(texts)}")
    print(f"{out.name}: {len(texts)} pages, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    chrome = find_chrome()
    for key in sys.argv[1:] or list(TEXT):
        texts = TEXT[key]
        page = HERE / f"update-{key}.html"
        page.write_text(document(texts), encoding="utf-8")
        print_pdf(chrome, page, ROOT / texts["file"])
