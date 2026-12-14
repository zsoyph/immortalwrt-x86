# r12 构建复用优化

基于成功提交07fe8e8，不改变811选包、42应用、内核/插件版本和最终固件校验。新增Rust dist归档缓存，Host/Compile可复用自编译的rustc/cargo/std/llvm-tools/src发行归档，Host/Install保持原样。

GitHub cache只精确匹配OS/ARCH和sources.lock、updates.lock、完整.config、patches、overlays与helper。缓存manifest另有输入identity和逐文件SHA256，损坏/输入不匹配时完整回退源码编译。仅保存成功的Rust发行包，不缓存庞大源码/中间目标，不使用未核验预编译下载，不缓存凭据。

首次冷构建仍需完整构建Rust，后续命中才绕过其约3小时源码构建，节省幅度以云日志实测为准。其他主机工具和目标包暂无编译结果缓存。保持最终make -j1，避免并行镜像内存风险；通过logs/phases.time记录下载、工具、工具链、内核、软件包、最终world独立墙钟耗时，进一步观察重复编译。

本地已验证缺失cache回退、保存/恢复、输入不一致拒绝、校验和损坏拒绝、Bash/Python语法、项目检查及Rust补丁应用；完整cloud尚待运行。缓存不会用于证明运行测试通过。
