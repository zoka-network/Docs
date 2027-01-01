# Zoka Quantic — Docs

Short documents about **Zoka Quantic**, a private, post-quantum proof-of-work
network that runs today as a **testnet**. Test coins have no value.

## Bug Bounty Season 1 — results

One page, 30 December 2026: what was found, who found it, the release that
fixed it and the reward. 20 winners, 28 findings, 35,750 ZOKA, paid in mainnet
ZOKA. Names appear only where the researcher asked to be credited.

- **[Season 1 results — English](Zoka_Quantic_Bug_Bounty_Season_1_EN.pdf)** (PDF)
- **[Resultados de la Season 1 — Español](Zoka_Quantic_Bug_Bounty_Season_1_ES.pdf)** (PDF)

Winners claim at [zoka.network/#bounty/claim](https://zoka.network/#bounty/claim)
from mainnet block 5,000 to block 20,000.

## Technology Brief

Five pages: the cryptography by layers, the three wallets, the infrastructure
and how Zoka Quantic compares with other private networks.

- **[Technology Brief — English](Zoka_Quantic_Technology_Brief_EN.pdf)** (PDF)
- **[Informe técnico — Español](Zoka_Quantic_Technology_Brief_ES.pdf)** (PDF)

Updated **27 November 2026**: Testnet v3, proof v4 since block 10,000, node
5.1.1, ZSilent 5.1.2, ZKAPriv 4.0.2 and the web wallet 0.4.0. The version of
5 November (Testnet v2) stays in this repository's history.

`source/build-brief.py` builds both PDFs with a headless Chrome:
`python source/build-brief.py`.

## Technology Brief — 28 December 2026

Eleven pages, from node 5.3.1 to 5.6.1: network and storage performance, the
non-custodial mining pool, the security fixes of December and the mainnet
rehearsals.

- **[Technology Brief, 28 Dec 2026 — English](Zoka_Quantic_Technology_Brief_2026-12-28_EN.pdf)** (PDF)

## Release brief — 28 November 2026

Eight pages on the releases of November: STARK v4 (size, speed and the height-based
activation), the wallet server for exchanges and its live test, and the mining
and network work of 28 November (Zoka ID, a Stratum that only gives work to a
node in step with the network, xmrig-proxy and the peer list). Node and CLI
miner 5.1.4, ZSilent 5.1.6, ZKAPriv 4.1.1.

- **[Technology Brief, 28 Nov 2026 — English](Zoka_Quantic_Technology_Brief_2026-11-28_EN.pdf)** (PDF)
- **[Informe técnico, 28 nov 2026 — Español](Zoka_Quantic_Technology_Brief_2026-11-28_ES.pdf)** (PDF)

`python source/build-update.py` builds both, with every figure taken from the
node's repository.

## More documentation

- [Whitepaper](https://zoka.network/ZOKA_Quantic_Whitepaper.pdf) and
  [litepaper](https://zoka.network/ZOKA_Quantic_Litepaper.pdf), version 3.0
- [Internal security review](https://github.com/zoka-network/audit) of Testnet v3, November 2026
- [Exchange integration guide](https://github.com/zoka-network/zokanetwork/blob/main/docs/EXCHANGE-INTEGRATION.md)
- [How to verify a release](https://github.com/zoka-network/zokanetwork/blob/main/docs/release-verification.md)

---

### Español

Documentos breves sobre **Zoka Quantic**, una red de prueba de trabajo privada y
poscuántica que hoy funciona como **testnet**: sus monedas no tienen valor. El
informe técnico de cinco páginas está en
[español](Zoka_Quantic_Technology_Brief_ES.pdf) y en
[inglés](Zoka_Quantic_Technology_Brief_EN.pdf), actualizado al 27 de noviembre
de 2026. El informe de las versiones de noviembre, de ocho páginas, está en [español](Zoka_Quantic_Technology_Brief_2026-11-28_ES.pdf) y
en [inglés](Zoka_Quantic_Technology_Brief_2026-11-28_EN.pdf).

El informe del 28 de diciembre (del nodo 5.3.1 al 5.6.1, once páginas) está en
[inglés](Zoka_Quantic_Technology_Brief_2026-12-28_EN.pdf).

Los resultados del programa de recompensas, Season 1 (20 ganadores, 28
hallazgos, 35.750 ZOKA), están en
[español](Zoka_Quantic_Bug_Bounty_Season_1_ES.pdf) y en
[inglés](Zoka_Quantic_Bug_Bounty_Season_1_EN.pdf).

---

Created and maintained by **Natosh Zoka**. Creado y mantenido por **Natosh Zoka**.

[zoka.network](https://zoka.network) ·
[Wallet](https://wallet.zoka.network) ·
[Explorer](https://zokascan.cc) ·
[Faucet](https://faucet.zoka.network)
