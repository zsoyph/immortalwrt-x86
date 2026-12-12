# Atheros AR928X 无线驱动支持（2026-12-12）

## 目标

在 x86/64 固件中补齐高通 Atheros **AR928X**（PCI/PCIe）无线网卡驱动，使插卡后可由 `ath9k` 正常识别并通过 LuCI / `iw` 配置，而不是只认到 PCI 设备却无无线接口。

## 启用内容

`configs/x86-64.config` 中主动启用 7 项，另把 `make defconfig` 自动拉入的 12 项依赖一并显式固化，共 19 项（选包符号 710 → 729，LuCI 应用数不变）。`scripts/prepare.py` 要求种子配置与 defconfig 解析后的包集合严格一致，所以自动依赖也必须写进种子，否则会在 step 6 报 `packages_extra` 断言失败（run#29 即因此失败）。

| 包 | 作用 |
| --- | --- |
| `kmod-ath9k` | AR928X 对应的 ath9k PCI/PCIe 驱动（主包） |
| `kmod-ath` | Atheros 公共无线框架，ath9k 依赖 |
| `kmod-mac80211` / `kmod-cfg80211` | mac80211 与 cfg80211 基础栈，ath9k 依赖 |
| `kmod-ath9k-htc` + `ath9k-htc-firmware` | 顺带覆盖 USB 接口的 ath9k 卡（AR9271 等），固件随包提供 |
| `wireless-regdb` | 信道法规数据库，避免 regulatory domain 缺失导致信道不可用 |
| 自动依赖（12 项） | `ATH_DFS`、`MAC80211_DEBUGFS`、`MAC80211_MESH`、`hostapd-common`、`kmod-ath9k-common`、`kmod-crypto-gcm`、`kmod-crypto-gf128`、`kmod-crypto-ghash`、`kmod-random-core`、`ucode-mod-nl80211`、`ucode-mod-rtnl`、`wifi-scripts` |

`iw` 原配置中已启用，不重复添加。AR928X 的校准数据/EEPROM 存放在卡自身，不需要额外 firmware 文件；`ath9k-htc-firmware` 只服务 USB 型号。

## 校验

- 源码侧 `scripts/check-project.py`：硬断言上述 19 个包同时选中，选包数为 729。
- 产物侧 `scripts/verify-output.py`：断言固件 manifest 含全部 7 个包，内核配置含 `CONFIG_ATH9K`，rootfs 中实际存在 `ath9k.ko`、`ath9k_htc.ko` 与 `htc_9271.fw`。任一缺失则云构建不上传固件。

## 边界与验证建议

本轮只做云端编包与文件校验，**没有插入真实 AR928X 做上机实测**。刷机后建议：

```sh
lspci -nn | grep -i atheros      # 确认 PCI 设备被识别
lsmod | grep ath9k               # 确认 ath9k / ath9k_hw / ath 已加载
iw dev                           # 确认出现 wlan* 接口
iw reg get                       # 确认 regulatory domain 非 00
```

若 `iw dev` 无接口，先看 `dmesg | grep -i ath9k` 的 EEPROM / calibration 报错，再判断是否为硬件或天线问题。该改动不影响有线网口规划、OAF、QuickStart、猫番主题与所有已锁定插件版本。
