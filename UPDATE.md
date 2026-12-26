# Release contents

Generated from `mayankfct/log-collector-releases`. Last 5 releases, newest first. Do not edit by hand: this file is rewritten whenever a release is published or edited.

An updater takes the newest release that carries *its own* asset, so a release with few assets only updates those collectors. Hosts of the others stay on the last release that has their asset.

## Releases

| Release | Date | Title | Assets | Latest |
|---|---|---|---:|:---:|
| [v0.7.31](https://github.com/mayankfct/log-collector-releases/releases/tag/v0.7.31) | 2026-12-26 | windows-collector (compliance log types, nothing dropped, library security fixes) | 3 |  |
| [v0.7.30](https://github.com/mayankfct/log-collector-releases/releases/tag/v0.7.30) | 2026-12-22 | every collector (SOC pack additions, extra sources from the portal, AD account list, file-tailer fixes) | 38 | **Latest** |
| [v0.7.29](https://github.com/mayankfct/log-collector-releases/releases/tag/v0.7.29) | 2026-12-18 | ad-collector, winfileserver-collector and oraclelinux-collector (clean event values; a stopped collector comes back by itself) | 6 |  |
| [v0.7.28](https://github.com/mayankfct/log-collector-releases/releases/tag/v0.7.28) | 2026-12-18 | windows-collector (a stopped collector comes back by itself; the supervisor owns restarts) | 5 |  |
| [v0.7.27](https://github.com/mayankfct/log-collector-releases/releases/tag/v0.7.27) | 2026-12-11 | winfileserver-collector (Windows file servers: who changed which file, when and how) | 2 |  |

## Asset matrix

✅ present, ➖ not in that release.

| Collector | Platform | v0.7.31 | v0.7.30 | v0.7.29 | v0.7.28 | v0.7.27 |
|---|---|:---:|:---:|:---:|:---:|:---:|
| ad-collector | Windows | ➖ | ✅ | ✅ | ➖ | ➖ |
| ad-collector | Windows 7 / 2008 R2 | ➖ | ✅ | ✅ | ➖ | ➖ |
| azure-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| azure-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| azure-collector | Windows | ➖ | ✅ | ➖ | ➖ | ➖ |
| centos7-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| centos7-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| db-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| db-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| db-collector | Windows | ➖ | ✅ | ➖ | ➖ | ➖ |
| db-collector | Windows 7 / 2008 R2 | ➖ | ✅ | ➖ | ➖ | ➖ |
| linux-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| linux-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| log-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| log-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| log-collector | Linux x86_64 (legacy) | ➖ | ✅ | ➖ | ➖ | ➖ |
| log-collector | Windows | ➖ | ✅ | ➖ | ✅ | ➖ |
| log-collector | Windows 7 / 2008 R2 | ➖ | ✅ | ➖ | ✅ | ➖ |
| mongo-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| mongo-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| mongo-collector | Windows | ➖ | ✅ | ➖ | ➖ | ➖ |
| oraclelinux-collector | Linux ARM64 | ➖ | ✅ | ✅ | ➖ | ➖ |
| oraclelinux-collector | Linux x86_64 | ➖ | ✅ | ✅ | ➖ | ➖ |
| redhat-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| redhat-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| redhat-collector | Linux x86_64 (legacy) | ➖ | ✅ | ➖ | ➖ | ➖ |
| rocky-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| rocky-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| synology-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| synology-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| synology-collector | Windows | ➖ | ✅ | ➖ | ➖ | ➖ |
| trend-collector | Linux ARM64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| trend-collector | Linux x86_64 | ➖ | ✅ | ➖ | ➖ | ➖ |
| trend-collector | Windows | ➖ | ✅ | ➖ | ➖ | ➖ |
| windows-collector | Windows | ✅ | ✅ | ➖ | ✅ | ➖ |
| windows-collector | Windows 7 / 2008 R2 | ✅ | ✅ | ➖ | ✅ | ➖ |
| winfileserver-collector | Windows | ➖ | ✅ | ✅ | ➖ | ✅ |
| (checksums) | - | ✅ | ✅ | ✅ | ✅ | ✅ |

## Missing from each release

**Dropped** = was in an older release shown above but is not in this one (a real gap). **Added later** = first appears in a newer release (not a gap). Long lists show as a count; the matrix has the names.

| Release | Dropped: Windows `.exe` | Dropped: Linux | Dropped: other | Added later |
|---|---|---|---|---|
| v0.7.31 | partial release by design (windows-collector) | | | |
| v0.7.30 | none | none | none | none |
| v0.7.29 | partial release by design (ad-collector, oraclelinux-collector, winfileserver-collector) | | | |
| v0.7.28 | partial release by design (log-collector, windows-collector) | | | |
| v0.7.27 | partial release by design (winfileserver-collector) | | | |
