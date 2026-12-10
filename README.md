<div align="left">

# EverVerity

**Systems, Security & Anti-Cheat Engineering**

Zero-trace forensic inspection engines, binary/archive analysis, Windows kernel lifecycle tooling, and Minecraft client infrastructure.

</div>

---

## Engineering Focus

- **Anti-Cheat & Forensic Tooling:** Ephemeral RAM-only inspection pipelines, NTFS USN Journal analysis, Windows Job Object process isolation, and native PE/DLL/JAR signature engines.
- **Client & Runtime Systems:** JVM bytecode/class-path inspection, Fabric client architecture, ring-buffer video capture, and automated server telemetry.
- **Distribution & Reliability:** Deterministic single-file packaging, strict zero-footprint verification, and low-overhead cross-platform deployment (Windows, Linux, Android).

---

## Projects (Ordered by Scope & Priority)

### Flagship Systems

| Priority | Project | Platform | Scope & Architecture | Status |
|---|---|---|---|---|
| **01** | **Kami Injection Fucker** | Windows / JVM / Native | Primary flagship project. Deep injection detection, runtime memory integrity verification, and native countermeasure architecture. | Upcoming Release |
| **02** | [**AtlasAC**](https://github.com/EverVerity/AtlasAC) | Windows x64 / Linux x64 | Zero-trace, RAM-only desktop forensic and anti-cheat inspection engine (`0 B` disk footprint, `4.7x` scan speedup, Windows Job Object isolation, `50 MB` standalone binary). | `v0.3.32` Active |
| **03** | [**AtlasAC-Mobile**](https://github.com/EverVerity/AtlasAC-Mobile) | Android | On-device mobile anti-cheat inspection, archive analysis, and structured session reporting engine. | `v4.7+` Active |

### Core Client & Media Projects

| Priority | Project | Platform | Scope & Architecture |
|---|---|---|---|
| **04** | [**volt**](https://github.com/EverVerity/volt) | Minecraft Fabric (Java) | Local instant replay ring-buffer, clip library, and full-screen in-game clip studio. |
| **05** | [**evatex-background**](https://github.com/EverVerity/evatex-background) | Minecraft Fabric (Modrinth) | Zero-install main menu video background engine with bundled/verified FFmpeg integration. |

### Infrastructure & Utilities

| Priority | Project | Stack | Purpose |
|---|---|---|---|
| **06** | [**AAC-Wiki**](https://github.com/EverVerity/AAC-Wiki) | HTML / CSS / JS | Static technical documentation and operational reference guide for AtlasOyuncu AAC. |
| **07** | [**RehberBot-TakipBot**](https://github.com/EverVerity/RehberBot-TakipBot) | Node.js / Mineflayer | Multi-mode automated guide and staff activity tracking bot suite with web panels. |
| **08** | [**-ReachDisplay-**](https://github.com/EverVerity/-ReachDisplay-) | Java / Fabric | Client-side combat reach, attack classification, latency telemetry, and CSV logger. |
| **09** | [**Linux-AFK-Bot**](https://github.com/EverVerity/Linux-AFK-Bot) | Node.js / Mineflayer | Minimal single-account AFK client with local web console for Linux servers. |

---

## Core Stack

```text
Languages   : Python · Java · JavaScript · C / Win32 API · Bash
Platforms   : Windows (Win32 / NTFS / Job Objects) · Linux x64 · Android
Domains     : Anti-Cheat · Digital Forensics · Binary/JAR Analysis · Fabric Modding
```
