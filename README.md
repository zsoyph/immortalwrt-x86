# r12 / ImmortalWrt 25.12.2 / Linux 6.12.121

基于 25.12 维护分支固定提交，继续提供 x86/64 的 BIOS、UEFI 和 ext4、squashfs 四种镜像。包版本记录见 [updates.lock.json](updates.lock.json)，源码提交见 [sources.lock.json](sources.lock.json)。

- sing-box 1.14.9 与 Shadowsocks Rust 1.25.0 解冻。同步更新 PassWall 和 HomeProxy，保留现有 PassWall 开机入口。
- QuickStart 0.18.0 从固定源码编译。保留南京大学 ImmortalWrt 软件源、开机首页和直达 OAF 的家长控制卡片。APK 软件源可达性检测访问实际索引，软件包验签由 apk 处理。
- Netdata、EasyTier、Docker、Samba 和 Nikki 管理页继续冻结。Mihomo 核心单独更新。
- Argon 3 将原 `luci-app-argon-config` 合并到主题包，设置页面仍随镜像安装。
- 官方 25.12.2 软件源的内核模块需与本固件的内核 ABI 匹配。已有驱动随固件内核一起编译。
- 扩充 x86 有线、USB 网卡和无线驱动。包含 Intel、Realtek、Marvell/Aquantia、Broadcom、Mellanox、MediaTek、Qualcomm 的常见型号和所需固件。`wpad-openssl` 提供加密热点和客户端功能，具体频段及工作模式取决于网卡和驱动。[选包清单](configs/network-driver-packages.list)

云端核对固件、包版本、分区和内核模块。网卡实机识别、无线链路和插件运行状态需要部署后验证。

## r11 猫番主题 1.2.0

基于2026-11-15成功云构建37ab94b，保留r10的OAF单菜单、QuickStart修复和所有锁定插件版本。新增猫番主题、管理页、数据后端和STUN工具，保留原主题，LuCI中可切换。未批量升级旧插件；Netdata/EasyTier继续冻结。版本核查见 docs/plugin-versions-20261208.md。

## 无线驱动补充

新增高通 Atheros **AR928X**（PCI/PCIe）驱动链：`kmod-ath9k` + `kmod-ath` + `kmod-mac80211` / `kmod-cfg80211`，顺带 `kmod-ath9k-htc` 与 `ath9k-htc-firmware`（覆盖 USB AR9271 等），并启用 `wireless-regdb` 提供信道法规；`iw` 原本已启用。AR928X 的 EEPROM 在卡上，不需要额外固件。选包符号 710 → 729，应用数不变，详见 [ath9k 支持说明](docs/ath9k-support.md)。本轮只做云端编包与文件校验，未插卡实测。

# ImmortalWrt x86/64 r9：OAF + Honk

[![Build](https://github.com/zsoyph/immortalwrt-x86/actions/workflows/build-immortalwrt.yml/badge.svg)](https://github.com/zsoyph/immortalwrt-x86/actions/workflows/build-immortalwrt.yml)

当前版本 **25.12.2 / Linux 6.12.103**，新增 OpenAppFilter/OAF 官方源码 **7.0.2**（v7.0.2 已正式发布）。锁定源码提交，针对本内核自行编译，不混装其他固件kmod。42个应用、706选包，原41应用含Honk及冻结版本完整保留。Netdata/EasyTier不升级。

## OAF 使用

菜单【服务 → 应用过滤】只有一个入口；quickstart 首页「家长控制」直接指向 `/admin/services/oaf`，静态资源版本串已 bump 以避免浏览器缓存旧 JS。包升级还原官方文件后由首启守卫自动恢复，详见 [单菜单修复](docs/oaf-menu-fix.md)。默认不启用appfilter启动项；需要使用时在【系统 → 启动项】启用并启动appfilter，再配置过滤规则。包中已建立配置文件。特征识别受加密、特征库和代理/eBPF绕行影响，不承诺识别全部Honk/DAE代理流量。

后端7.0.2-r2，LuCI7.0-r2，kmod-oaf6.12.103-r1；本地修订用于配置安装及加速设置适配。OAF“关闭加速”只处理流量卸载，不自动关闭TurboACC的全锥形或BBR。源码和适配见 [oaf.lock.json](oaf.lock.json)、[r9说明](docs/r9-oaf.md)、[适配补丁](patches/oaf.patch)。GPL许可证和原作者引用保留。

为排除旧feed同名配方，准备脚本只移除旧open-app-filter的feed入口；新内核模块、后端、LuCI分别来自同一锁定官方源码，后端使用custom/oaf-daemon。其余已选插件保留。

## 本轮升级（r10）

| 项目 | 变更 | 锁定依据 |
| --- | --- | --- |
| ddns-scripts | 2.8.4-r8 → 2.8.5-r1 | immortalwrt/packages `12ec335d`（11-10，net/ddns-scripts 整目录） |
| luci-app-partexp | `236187c` → `ef79d6b8` | sirpdboy 合入 overlay 拷贝修复，仅改 `root/usr/bin/partexp` |
| Go 1.27 工具链 | 1.27.3 → 1.27.4 | 上游 `db68036` 两行补丁，本地 overlay 固定；供 Tailscale 1.104.7 使用 |
| Tailscale | 1.104.6-r2 → 1.104.7-r1 | 官方 11-12 release，`go.mod` 要求 Go 1.27.4；源码包 hash 本地复算 |
| Honk | beta.3 → beta.6 | 官方 11-08 预发布，x86_64 静态 musl full 包，Doona rc.6 源码归档同步 |

ddns-scripts 取自滚动 master（相对稳定分支有服务商脚本增删），云端只校验包版本，未做 DDNS 上机实测；Honk beta.6 为预发布版，配置新增 `global.syslog_*` 等可选项，现有 `config.dae` 保持兼容。本轮未改动 OAF、OpenClash、PassWall、AGH、Xray、Mihomo、ddns-go、OpenList、OpenVPN、netdata、EasyTier 及 Tailscale 的 init/ucode 逻辑。

## 云编译与产物

[Actions](https://github.com/zsoyph/immortalwrt-x86/actions/workflows/build-immortalwrt.yml) 可手动运行，main配置变更自动触发。成功后在该次运行Artifacts下载 **immortalwrt-25.12.2-x86-64-r9-oaf-运行编号**，保留14天，诊断日志7天。仅所有成品校验通过后上传固件，不自动发布Release，不刷机部署，不需局域网凭据。

四种ext4/squashfs BIOS/UEFI整盘镜像，启动128MiB/根4096MiB；默认192.168.1.1、root、初始空密码。原生fw4/nftables，iptables-nft兼容且无legacy；TurboACC BBR/FQ/IPv4全锥形默认开，软件/硬件/SFE卸载默认关。标准Bandix、AdGuard中文和PassWall系统启动入口修复保留。

云端核对完整基线包、42应用、升级/冻结版本、分区、SHA256、内核/eBPF、Honk及OAF模块/菜单/中文资源/默认设置。未做本轮云端隔离启动或流量识别测试；历史本地测试不能代替。

## 构建

    bash scripts/install-dependencies.sh
    python3 scripts/check-project.py
    python3 scripts/prepare.py
    bash scripts/build.sh

依赖来源见 [sources.lock.json](sources.lock.json)、[updates.lock.json](updates.lock.json)、[Honk锁](honk.lock.json)。引用和许可见 [致谢](ACKNOWLEDGEMENTS.md)。

---

# 沿用的 r8 Honk 说明（历史）

Honk **v0.1.0-beta.3（预发布版）**，保留 r7 完整应用及锁定版本、PassWall 启动入口修复，Netdata/EasyTier不升级。系统25.12.2/Linux6.12.103，41应用/702选包，128/4096MiB分区。

采用官方已编译 x86_64 静态 musl full 包（真实eBPF+嵌入式Doona）打包进固件，不宣称本项目从Rust重编核心。菜单【服务/Honk】，默认关闭；系统入口enable以保留配置触发链路。启动拒绝与DAE/DAED并行，不修改其UCI。Doona仅回环127.0.0.1:9527，SSH转发访问；Clash API回环19090。

官方来源和SHA256见 [honk.lock.json](honk.lock.json)，[适配说明](docs/r8-honk.md)。核心GPL及Doona第三方声明随固件保留。DAED使用Go1.27.3修复旧配方编译器版本不足。

云端产物 immortalwrt-25.12.2-x86-64-r9-oaf-运行编号 保留14天，诊断7天。只在全部成品检查成功后上传固件。云端未做本轮隔离启动和Honk实际流量测试，历史本地测试不能代替。

---

# ImmortalWrt x86/64 r8 Honk 云编译

[![Build](https://github.com/zsoyph/immortalwrt-x86/actions/workflows/build-immortalwrt.yml/badge.svg)](https://github.com/zsoyph/immortalwrt-x86/actions/workflows/build-immortalwrt.yml)

ImmortalWrt **25.12.2 / Linux 6.12.103**，x86/64。r6 用 **TurboACC 1.4** 替换独立 BBR 页面，保留标准 Bandix、AdGuard Home LuCI 中文、分区扩容、关机及其余已选插件。完整源码提交锁定在 [sources.lock.json](sources.lock.json)。

## 云编译与下载

打开 [Actions](https://github.com/zsoyph/immortalwrt-x86/actions/workflows/build-immortalwrt.yml)，选择 **Run workflow**。main 的构建配置或源码变化也会触发。成功后在本次运行的 Artifacts 下载 `immortalwrt-25.12.2-x86-64-r9-oaf-运行编号`，保留 **14 天**；诊断日志保留 7 天。不自动发布 Release、不刷机，不需要个人令牌或局域网编译机凭据。云端使用 GitHub 托管 Ubuntu 24.04，工作流只申请 contents:read。

## 本版配置

| 项目 | 内容 |
| --- | --- |
| 镜像 | ext4、squashfs，分别提供 BIOS/UEFI 整盘镜像 |
| 分区 | 引导 128 MiB，根分区 4096 MiB |
| 默认访问 | 192.168.1.1，root，初始密码为空，首次登录后设置 |
| 网口规划 | eth0 作为 WAN，其余网口全部桥接进 br-lan 作为 LAN；WAN 协议保留出厂或用户既有配置（PPPoE 账号不被覆盖），单网口机型保持全 LAN |
| 默认软件源 | 南京大学 ImmortalWrt 镜像（25.12.2 / apk），配置在 `/etc/apk/repositories.d/distfeeds.list` |
| QuickStart | 出厂内置补丁版 0.13.0：清华槽位改「南京大学」、检测模板改 immortalwrt、跳过 apk 仓库不存在的 `.asc` 校验；首启备份 + rc.local 守卫防包升级回退；启动序号 42（早于 uhttpd 50）且启动时清 LuCI 菜单缓存，避免首页跳「状态-概览」 |
| 防火墙 | 原生 firewall4/nftables；保留 iptables-nft 兼容层，禁用 legacy |
| 网络加速 | 网络 → Turbo ACC 网络加速；默认开启 BBR + FQ、IPv4 全锥形 NAT |
| 流量卸载 | 软件、硬件、SFE 默认关闭，IPv6 全锥形默认关闭；不编译 SFE |
| 应用 | 41 个 LuCI 应用；702 个包相关配置符号含构建选项，成品包核对完整基线且新增 Honk 依赖 |

固件默认使用南京大学 ImmortalWrt 镜像。QuickStart 首启向导的网络检测原本会去拉 `<源>/packages.adb.asc` 签名文件，而 25.12.2 的 apk 仓库（官方、南大、iStore 兼容源）都不提供该文件，结果任何源都会误报「软件源错误」；内置二进制把「校验失败→报错」的跳转跳过，网络与 DNS 检测保留。补丁工具见 [tools/patch_quickstart_nju.py](tools/patch_quickstart_nju.py)，首启脚本会把补丁版备份到 `/root/quickstart.patched-immortal` 并装好守卫，只在 `apk upgrade` 把 quickstart 还原成官方原版时自动恢复。⚠️ 补丁按 quickstart 0.13.0（基线 `0.13.0-r1`）的字节偏移制作；若 feed 升级了 quickstart，须先从新版本的 apk 包解出原始二进制（本版原包 md5 `d510ae81ed99e30f1ab0ff1fcb204689`）重跑补丁脚本，不要直接沿用这个二进制。

QuickStart 首页偶发跳「状态 → 概览」是两层竞态叠加：`controller/quickstart.lua` 用 `pgrep quickstart` 决定注册真首页还是 `redirect_fallback`，而新版 LuCI 会把菜单树按文件 hash 缓存到 `/tmp/luci-indexcache.*.json`。开机瞬间若 quickstart（原 `START=92`，晚于 uhttpd 的 50）还没起来就被访问，坏菜单被固化；进程起来后缓存 hash 不变仍命中，直到下次重启才可能恢复。固件内置的 `/etc/init.d/quickstart` 把 `START` 提前到 **42**，并在 `start_service()` 末尾清掉菜单缓存自愈；首启脚本会重建 rc.d 链接（应对保留 `/etc` 的 sysupgrade 遗留 S92），把 init 备份到 `/root/quickstart.init.patched-immortal`，rc.local 守卫在包升级把脚本覆盖回官方版时自动恢复。

TurboACC 基于 chenmozhijin 的 firewall4 分支，固定上游提交，保留 GPL-3.0 许可证。没有运行替换 firewall4/nftables 的上游安装器。适配说明与完整差异见 [配置说明](docs/turboacc-profile.md) 和 [适配补丁](docs/turboacc-immortalwrt-adaptation.diff)。准备脚本会将该差异应用到锁定上游并逐文件核对打包源码。BBR 作用于本机建立的 TCP 连接，普通 LAN 转发不保证提速。流量卸载保持关闭以保留 Bandix、dae 的统计与转发路径。

## 菜单与应用

| 分类 | 主要应用 |
| --- | --- |
| 状态 | 默认状态项，Netdata 最后 |
| 系统 | 软件包、Argon 配置、终端、计划重启、关机、分区扩容 |
| 服务 | AdGuard Home、SmartDNS、DDNS、DDNS-Go、HomeProxy、OpenClash、PassWall、Nikki、DAE/DAED、Honk、vlmcsd、UPnP |
| VPN | OpenVPN、Tailscale、ZeroTier、FRP 客户端/服务端、EasyTier；WireGuard 协议支持 |
| NAS | 磁盘/文件管理、Samba4、远程 CIFS 挂载、OpenList、Aria2、MiniDLNA |
| Docker | 独立一级菜单 |
| 网络 | 接口、路由、防火墙、SQM、多 WAN、wrtbwmon、标准 Bandix、TurboACC |
| 首页/商店 | QuickStart、iStore |

不包含独立 luci-app-bbr、Bandix Plus、PassWall2、AdBlock Fast、Transmission、nlbwmon、acme、https-dns-proxy、irqbalance、banIP。Open-Box 按官方后安装方案处理。

## 构建与验证

在独立 Ubuntu 环境使用非 root 用户：

```sh
bash scripts/install-dependencies.sh
python3 scripts/check-project.py
python3 scripts/check-padding.py
python3 scripts/prepare.py
bash scripts/build.sh
```

prepare 拒绝覆盖已有工作目录；可指定 `--work /new/path`，build.sh 同步传入此路径。下载、工具链、内核与软件包分阶段构建，最终单路打包。镜像零填充改为稀疏复制与按相同块边界扩展，避免为 4GiB 块申请巨量内存；输入边界测试与旧 dd 方法逐字节比对。实际分区和镜像哈希仍须通过成品检查。

rust 宿主工具链（供 Shadowsocks-Rust 等使用）原本会下载 rustc CI 的预编译 LLVM，但该 CI 产物会被上游定期清理，1.96.0 对应的地址已返回 404，且官方 dist 不再发布 `rust-dev` 组件。[适配补丁](patches/packages.patch) 关闭 `llvm.download-ci-llvm`，改用 `rustc-1.96.0-src` 自带的 `src/llvm-project` 本地编译 LLVM（已核验源码在包内），并让 runner 安装 `ninja-build` 加速；代价是每次全新构建多一段 LLVM 编译时间，但不再依赖会被删除的外部产物。

本次云构建核验四镜像、分区、SHA256、包清单、移除项、BBR/FQ/eBPF、TurboACC 页面/中文资源/默认值，以及旧独立 BBR 页面和服务确实移除。只有通过后才上传固件。云构建 **不做启动、实际 NAT/代理/吞吐运行测试**，报告明确记录为 false。本地 r6 编译成功不代表本次云任务已通过。历史 r4 测试仅作背景，见 docs/baseline-r4。

## 已知限制

- HTTPS 默认未监听 443。
- squashfs 的 Docker 需要独立 ext4 数据目录。
- OpenClash 独立核心需要按上游说明安装。
- 曾有实际飞牛虚拟机仅出现 lo 的问题，尚未定位，不能视为已修复。
- 未验证本版 Secure Boot、真实代理/VPN 节点、全锥形 NAT 行为或长期负载。

来源和致谢见 [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)。上游软件与补丁保留各自许可证。
