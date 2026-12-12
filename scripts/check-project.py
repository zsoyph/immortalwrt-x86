#!/usr/bin/env python3
"""Fail early on configuration drift or accidentally bundled private data."""
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
lock = json.loads((root / 'sources.lock.json').read_text(encoding='utf-8'))
assert lock['version'] == '25.12.2' and lock['kernel'] == '6.12.103'
for name, source in lock['repositories'].items():
    assert re.fullmatch('[a-f0-9]{40}', source['commit']), name
    assert source['url'].startswith('https://github.com/') and source['url'].endswith('.git'), name
config = (root / 'configs/x86-64.config').read_text(encoding='utf-8')
selected = set(re.findall(r'^CONFIG_PACKAGE_([^=]+)=y$', config, re.M))
assert len(selected) == 729, len(selected)
# Atheros AR928X is a PCI/PCIe ath9k card. Keep the whole driver chain explicit
# so a defconfig refresh cannot silently drop a transitive dependency.
assert {'kmod-ath9k', 'kmod-ath', 'kmod-ath9k-htc', 'ath9k-htc-firmware',
        'kmod-mac80211', 'kmod-cfg80211', 'wireless-regdb',
        'ATH_DFS', 'MAC80211_DEBUGFS', 'MAC80211_MESH', 'hostapd-common',
        'kmod-ath9k-common', 'kmod-crypto-gcm', 'kmod-crypto-gf128',
        'kmod-crypto-ghash', 'kmod-random-core', 'ucode-mod-nl80211',
        'ucode-mod-rtnl', 'wifi-scripts'} <= selected
assert {'luci-app-partexp', 'luci-app-poweroffdevice', 'luci-i18n-partexp-zh-cn', 'luci-i18n-poweroffdevice-zh-cn'} <= selected, 'Partition expansion and poweroff with Chinese translations are required'
for makefile in (root / 'packages').glob('*/Makefile'):
    recipe = makefile.read_text(encoding='utf-8')
    assert re.search(r'\b(?:BuildPackage|KernelPackage)\b', recipe), f'Missing OpenWrt package scan signature: {makefile}'
assert len([name for name in selected if name.startswith('luci-app-') and '_' not in name]) == 43
assert {'luci-i18n-adguardhome-zh-cn', 'luci-app-turboacc', 'luci-i18n-turboacc-zh-cn', 'kmod-tcp-bbr', 'kmod-sched', 'kmod-lib-textsearch'} <= selected
assert 'luci-app-bbr' not in selected
assert not any('bandix-plus' in name or ('tables' in name and 'legacy' in name) for name in selected)
assert 'CONFIG_BPF_TOOLCHAIN_HOST=y' in config
assert 'CONFIG_BPF_TOOLCHAIN_HOST_PATH="/usr"' in config
assert 'CONFIG_TARGET_KERNEL_PARTSIZE=128' in config
assert 'CONFIG_TARGET_ROOTFS_PARTSIZE=4096' in config
po = (root / 'translations/adguardhome.zh_Hans.po').read_text(encoding='utf-8')
assert len(re.findall(r'^msgid ".+"$', po, re.M)) == 36
assert '未知版本' in po
for directory in ['packages', 'configs', 'files', 'patches', 'scripts', 'translations', 'docs', '.github', 'overlays', 'tools']:
    for file in (root / directory).rglob('*'):
        if not file.is_file() or '__pycache__' in file.parts:
            continue
        # Byte-wise read with replacement: ELF binaries (e.g. the patched
        # quickstart) must still be scanned without breaking on non-UTF-8 data.
        content = file.read_bytes().decode('utf-8', errors='replace')
        assert not re.search(r'192\.168\.100\.7|awol[0-9]{4}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|-----BEGIN (?:OPENSSH|RSA|EC) PRIVATE KEY-----', content), str(file)
print(json.dumps({'source_repositories': len(lock['repositories']), 'config_selected_symbols': len(selected),
                  'luci_apps': 43, 'translation_entries': 36,
                  'config_sha256': hashlib.sha256(config.encode()).hexdigest(), 'checks': 'passed'}))

updates = json.loads((root / "updates.lock.json").read_text(encoding="utf-8"))
for relative, digest in updates["overlay_sha256"].items():
    assert hashlib.sha256((root / relative).read_bytes()).hexdigest() == digest, relative
profile = (root / "files/etc/uci-defaults/99-custom-build-profile").read_text(encoding="utf-8")
assert "openclash passwall dae" not in profile
assert "/etc/init.d/passwall enable" in profile

honk = json.loads((root / 'honk.lock.json').read_text())
for path, digest in honk['package_sha256'].items():
    assert hashlib.sha256((root / path).read_bytes()).hexdigest() == digest, path
assert {'honk','luci-app-honk','luci-lib-daeuniverse','kmod-nft-queue','kmod-nfnetlink-queue'} <= selected

oaf = json.loads((root / 'oaf.lock.json').read_text())
assert {'appfilter','kmod-oaf','luci-app-oaf','luci-i18n-oaf-zh-cn'} <= selected
assert hashlib.sha256((root/'patches/oaf.patch').read_bytes()).hexdigest() == oaf['patch_sha256']
# The 25.12 ucode dispatcher ignores page.hidden, so the quickstart alias
# entry must be gone. The home card now links straight to /admin/services/oaf
# and its asset URLs are version-bumped so browsers drop the cached JS.
assert 'entry({"admin", "services", "appfilter"' not in (root/'patches/oaf.patch').read_text(encoding='utf-8')
qs_js = (root/'files/www/luci-static/quickstart/index.js').read_bytes()
assert qs_js.count(b'admin/services/appfilter') == 0
assert qs_js.count(b'admin/services/oaf') == 2
qs_view = (root/'files/usr/lib/lua/luci/view/quickstart/main.htm').read_text(encoding='utf-8')
assert qs_view.count('?v=0.12.10-r1qs2') == 3
guard = (root/'files/etc/uci-defaults/96-quickstart-nju').read_text(encoding='utf-8')
assert 'oaf-menu-guard' in guard and '/root/oaf-single-menu' in guard

# The rustc CI LLVM artifact for 1.96.0 is pruned upstream (HTTP 404), so the
# host rust recipe must build the LLVM sources shipped inside rustc-src instead.
assert '--set=llvm.download-ci-llvm=false' in (root/'patches/packages.patch').read_text(encoding='utf-8')

# quickstart registers its LuCI menu by probing the process and the resulting
# tree is cached in /tmp/luci-indexcache.*.json. Starting after uhttpd lets a
# fallback menu (Home -> admin/status) become sticky until the next reboot.
qs_init = (root/'files/etc/init.d/quickstart').read_text(encoding='utf-8')
assert 'START=42' in qs_init and 'rm -f /tmp/luci-indexcache.*.json' in qs_init
assert 'quickstart.init.patched-immortal' in (root/'files/etc/uci-defaults/96-quickstart-nju').read_text(encoding='utf-8')

assert '--set=llvm.targets=X86' in (root/'patches/packages.patch').read_text()
assert '--set=llvm.experimental-targets=' in (root/'patches/packages.patch').read_text()
assert '$(if $(IMAGE_GZIP)' in (root/'patches/core.patch').read_text()
