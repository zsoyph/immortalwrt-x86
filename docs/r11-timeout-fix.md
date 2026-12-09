# r11 云构建超时修复（2026-12-09）

run48052786228达到360分钟上限，被取消于最后ext4 UEFI镜像gzip阶段。target/compile及package/compile均已结束；Rust host用时13990.06秒（约3小时53分），日志包含AMDGPU/ARM/AArch64/RISCV等多架构LLVM后端。

修复：保持Rust1.96.0及校验不变，继续从源码构建LLVM，但只构建本工程主机/目标需要的X86后端，并清空实验后端列表；独立BPF clang工具链不受此设置影响。安装pigz，通过IMAGE_GZIP仅替换image-commands中的gzip压缩命令，继承-f/-9/-n等原参数，用PIGZ限制并行线程为BUILD_JOBS。不改解压工具、固件格式、分区或包版本。构建脚本增加压缩/解压回环测试，最终仍核验所有镜像SHA256、分区、manifest和43应用。

局部源补丁git apply --check与Bash语法、check-project已验证。新云构建成功前不能宣称耗时目标已达成；仍保留6小时限制，不开通付费运行器。
