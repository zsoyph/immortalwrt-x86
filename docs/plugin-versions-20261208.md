# 插件版本核查（2026-12-08）

最新云构建：[run26成功](https://github.com/zsoyph/immortalwrt-x86/actions/runs/43676890756)，2026-11-15，源码37ab94b。Actions已无附件，不能取回该次固件。已拉取源码，保留r10菜单/首页修复。

**证据边界：下表是锁定配置预期版本和历史基线记录，不是最新固件解包清单。LuCI日期版本只代表打包源码，不等于独立语义版本。未能核验上游者明确标注，不当作“无更新”。**

## 全部应用（原42项+新猫番管理页）

| 包 | 版本记录 | 证据 |
|---|---|---|
| luci-app-adguardhome | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-argon-config | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-aria2 | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-autoreboot | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-bandix | 0.12.12-r5 | 配置精确断言 |
| luci-app-cifs-mount | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-daede | 1.15-r13 | 配置精确断言 |
| luci-app-ddns | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-ddns-go | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-diskman | 0.2.13-r1 | 历史基线manifest；待新成品核对 |
| luci-app-dockerman | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-easytier | 2.7.0-r1 | 历史基线manifest；待新成品核对 |
| luci-app-filemanager | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-firewall | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-frpc | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-frps | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-homeproxy | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-honk | 2026.10.29-r1 | 配置精确断言 |
| luci-app-minidlna | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-mwan3 | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-netdata | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-nikki | 1.26.2-r1 | 配置精确断言 |
| luci-app-oaf | 7.0-r2 | 配置精确断言 |
| luci-app-openclash | 0.48.002 | 配置精确断言 |
| luci-app-openlist | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-openvpn | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-package-manager | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-partexp | 2.0.5-r20260318 | 历史基线manifest；待新成品核对 |
| luci-app-passwall | 26.11.11-r1 | 配置精确断言 |
| luci-app-poweroffdevice | 2-r7 | 历史基线manifest；待新成品核对 |
| luci-app-quickstart | 0.12.10-r1 | 历史基线manifest；待新成品核对 |
| luci-app-samba4 | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-smartdns | 1.2025.47.2-r1 | 历史基线manifest；待新成品核对 |
| luci-app-sqm | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-store | 0.2.1-r1 | 历史基线manifest；待新成品核对 |
| luci-app-tailscale-community | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-ttyd | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-turboacc | 1.4-r2 | 历史基线manifest；待新成品核对 |
| luci-app-upnp | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-vlmcsd | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-wrtbwmon | 2.0.13-r1 | 历史基线manifest；待新成品核对 |
| luci-app-zerotier | 26.249.28459~d6167ea | 历史基线manifest；待新成品核对 |
| luci-app-maofan | 1.2.0-r1 | 配置精确断言 |

## 主要核心与主题

| 包 | 版本记录 | 已核验上游 |
|---|---|---|
| adguardhome | 0.107.80-r1 | [v1.0.2](https://github.com/AdguardTeam/AdGuardHome/releases/tag/v1.0.2) |
| honk | 0.1.0_beta6-r1 | [v0.1.0-beta.7](https://github.com/daeuniverse/honk/releases/tag/v0.1.0-beta.7) |
| appfilter | 7.0.2-r2 | [v7.0.2](https://github.com/destan19/OpenAppFilter/releases/tag/v7.0.2) |
| dae | 2026.10.18-r1 | [v2.1.3](https://github.com/daeuniverse/dae/releases/tag/v2.1.3) |
| daed | 2026.10.18-r2 | [v2.1.1](https://github.com/daeuniverse/daed/releases/tag/v2.1.1) |
| bandix | 0.12.12-r1 | [v0.12.12](https://github.com/timsaya/bandix/releases/tag/v0.12.12) |
| ddns-go | 6.17.8-r1 | [v6.18.0](https://github.com/jeessy2/ddns-go/releases/tag/v6.18.0) |
| ddns-scripts | 2.8.5-r1 | 未逐项核验/无独立版本 |
| frpc | 0.71.1-r1 | [v0.72.0](https://github.com/fatedier/frp/releases/tag/v0.72.0) |
| frps | 0.71.1-r1 | [v0.72.0](https://github.com/fatedier/frp/releases/tag/v0.72.0) |
| mihomo-meta | 1.19.34 | [v1.19.34](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.34) |
| xray-core | 26.11.9-r1 | [v26.11.9](https://github.com/XTLS/Xray-core/releases/tag/v26.11.9) |
| openlist | 4.2.9-r1 | [v4.2.10](https://github.com/OpenListTeam/OpenList/releases/tag/v4.2.10) |
| tailscale | 1.104.7-r1 | [v1.106.4](https://github.com/tailscale/tailscale/releases/tag/v1.106.4) |
| zerotier | 1.16.2-r1 | [1.16.2](https://github.com/zerotier/ZeroTierOne/releases/tag/1.16.2) |
| openvpn-openssl | 2.7.9-r2 | [v2.7.10](https://github.com/OpenVPN/openvpn/releases/tag/v2.7.10) |
| smartdns | 48.4-r1 | [Release48.5](https://github.com/pymumu/smartdns/releases/tag/Release48.5) |
| sing-box | 1.12.25-r1 | [v1.14.8](https://github.com/SagerNet/sing-box/releases/tag/v1.14.8) |
| netdata | 1.38.1-r3 | [v2.13.0](https://github.com/netdata/netdata/releases/tag/v2.13.0) |
| easytier-noweb | 2.7.0 | [v2.6.4](https://github.com/EasyTier/EasyTier/releases/tag/v2.6.4) |
| dockerd | 29.6.1-r1 | 未逐项核验/无独立版本 |
| samba4-server | 4.22.7-r3 | 未逐项核验/无独立版本 |
| shadowsocks-rust-sslocal | 1.24.0-r1 | 未逐项核验/无独立版本 |
| aria2 | 1.37.0-r3 | 未逐项核验/无独立版本 |
| minidlna | 1.3.3-r1 | 未逐项核验/无独立版本 |
| vlmcsd | 2020.03.30~e5990804-r8 | 未逐项核验/无独立版本 |
| quickstart | 0.13.0-r1 | 未逐项核验/无独立版本 |
| luci-theme-argon | 2.4.7-r20260824 | [v3.2.1](https://github.com/jerrykuku/luci-theme-argon/releases/tag/v3.2.1) |

## 更新候选，不自动升级

| 项目 | 当前记录 | 上游 | 建议 |
|---|---|---|---|
| AdGuard Home | 0.107.80 | 1.0.2 | 跨主版本，先测试配置迁移，暂不自动升级 |
| Honk | beta.6 | beta.7（预发布） | 可测试升级，先验证Doona/配置及eBPF |
| DDNS-Go | 6.17.8 | 6.18.0 | 优先候选 |
| FRP客户端/服务端 | 0.71.1 | 0.72.0 | 成对升级并核对远端FRPS兼容 |
| OpenList | 4.2.9 | 4.2.10 | 优先候选，核对存储驱动 |
| Tailscale | 1.104.7 | 1.106.4 | 核对Go版本及OpenWrt启动脚本后升级 |
| PassWall | 26.11.11 | 26.12.1-1 | 保留启动入口修复，验证配置变更链路 |
| SmartDNS | 48.4 | 48.5 | 优先候选，管理页兼容需测试 |
| OpenVPN | 2.7.9 | 2.7.10 | 优先候选 |
| Argon | 2.4.7（历史记录） | 3.2.1 | 此次新增猫番，不顺带升级Argon |
| sing-box | 1.12.25 | 1.14.8 | 配置格式跨度较大，继续暂缓 |
| Netdata | 1.38.1 | 2.13.0 | 遵从原要求冻结 |
| EasyTier | 2.7.0 | 最新稳定2.6.4 | 稳定号更低，不自动降级 |

## 猫番主题

新增luci-theme-maofan、luci-app-maofan、maofan-data、maofan-stun，均1.2.0-r1，锁定938b93a。保留原主题和当前默认选择，可在系统/系统/语言和界面切换。按上游25.12 ucode适配，不引入已被用户去掉的nlbwmon；使用内置统计后备路径。主题采集可能与现有Bandix统计口径不同，需成品实测。
