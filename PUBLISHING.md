# 维护主仓库与保留 v261103 下载的发布步骤

本次沿用 `m-july/Anthology-of-Chinese-Folk-Songs` 作为最新版本仓库，数据版本为 **v261103**。最新文件树只跟踪元数据、说明与工具，旧乐谱保留在历史提交中。已发布的 v261103 Release 和附件继续放在版本仓库，不迁移、不重新上传。

## 位置与用途

| 位置 | 用途 |
|---|---|
| `m-july/Anthology-of-Chinese-Folk-Songs` | 持续维护的主仓库；最新元数据、工具和使用说明 |
| `m-july/Anthology-of-Chinese-Folk-Songs-v261103` | 固定版本仓库；保留现有 v261103 Release，完成入口说明后可归档 |
| `J:\ACADEMIC\JianpuDigitization2025\DATASET-release\tmp_git\Anthology-of-Chinese-Folk-Songs` | 本地主仓库；本轮在这里调整并暂存，后续在这里提交、推送 |
| `J:\ACADEMIC\JianpuDigitization2025\DATASET-release\Anthology-of-Chinese-Folk-Songs-v261103-repo` | 本地版本仓库副本；归档前如需补充指向主仓库的说明，在这里修改并推送 |
| `J:\ACADEMIC\JianpuDigitization2025\DATASET-release\Anthology-of-Chinese-Folk-Songs-v261103-release-assets\upload` | 已发布附件的本地准备区；本次不修改、不重打包 |
| `J:\ACADEMIC\JianpuDigitization2025\DATASET-release\Anthology-of-Chinese-Folk-Songs v261103` | 正在使用的完整数据集；本次不修改，也不在这里执行发布命令 |

本地调整以旧主仓库提交 `9de9bbe30130a1373bee7ba64e357476320d7ece` 为基础，保留 `.git`、远程配置和全部既有历史。`lyrics-included/` 仅从索引移除，实际文件仍在，且已加入忽略规则。不要运行 `git clean -fdx` 等会删除这些本地保留文件的清理命令。

## 一、核对并发布主仓库

下面的提交和推送由维护者自行执行；本次本地准备没有执行 commit、push、fetch、远程建库、Release 修改或归档。

在上表中的**本地主仓库**运行：

```powershell
python -B tools/verify_release.py
git diff --cached --no-renames --shortstat
git diff --cached --no-renames -- README.md CHANGELOG.md PUBLISHING.md provenance.json
```

核对要点：

- 预期最新索引只有 **50 个文件**。大量 `D` 是 31,441 个旧乐谱文件从当前跟踪树移除，磁盘文件未删除，历史提交未改写。
- 上面的 `--no-renames` 避免对大量移除项做无意义的重命名匹配，不需要提高 `diff.renameLimit`。
- 14 卷的两个元数据视图各有 10,481 条记录，其中 10,479 条为非空乐谱；元数据内容、工具和省份下载清单与版本仓库来源一致。
- 所有 v261103 附件链接仍指向版本仓库。无需在主仓库创建同名 Release。
- `SHA256SUMS` 已更新以匹配当前主仓库文件。若再改说明，请按下文更新校验值。

本地改动已暂存。核对后按正常流程提交、推送即可，不需要强制推送，也不需要另建仓库或再次上传旧乐谱：

```powershell
git commit -m "Maintain v261103 metadata in main repository; retain release downloads"
git push origin main
```

若远程在此期间有新提交，先按正常流程同步并保留双方改动；不要用强制推送覆盖。主仓库的 `origin` 已保留，无需更换为版本仓库地址。

若 J: 盘报 `detected dubious ownership`，可只为本次命令指定已知路径，例如：

```powershell
$publishRepo = (Resolve-Path .).Path.Replace('\','/')
git -c "safe.directory=$publishRepo" status
```

其他 Git 命令同样可加 `-c "safe.directory=$publishRepo"`，无需修改全局安全设置。

## 二、补充版本仓库说明，然后归档

主仓库发布成功后，可在**版本仓库的 README 顶部**增加以下提示，保留原来的附件链接：

> This repository preserves the fixed v261103 dataset snapshot and its Release downloads. Ongoing maintenance, documentation and future versions are at [Anthology of Chinese Folk Songs](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs). The existing v261103 Release assets remain available here.

如果修改该 README，请在版本仓库中同步更新它自己的 `SHA256SUMS`（方法见下节），运行校验，再提交、推送。主仓库的校验清单不能复制过去。现有 Release 元数据 ZIP 是固定快照，无需为了这段维护提示重新打包或覆盖附件。

最后在 GitHub 的**版本仓库**进入 **Settings → General → Danger Zone → Archive this repository**，确认名称确实是 `Anthology-of-Chinese-Folk-Songs-v261103`。归档会使代码和 Releases 只读，保留已有下载；将来确需修改时可以取消归档。参阅 [GitHub 归档说明](https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories)。

不要删除版本仓库、Release、tag 或附件，也不要重命名它们。主仓库 README 与 `release-assets.json` 依赖这些固定下载地址。

归档后可检查主仓库 README 能否正常打开，并点开 [v261103 Release](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs-v261103/releases/tag/v261103) 和一个省份附件确认入口可用。本轮没有重新联网下载附件；此前的下载验收与本次本地文件验收是两项独立检查。

## 三、后续改文档时更新仓库校验清单

先暂存所需修改，再在**要更新的仓库根目录**执行下面的 PowerShell/Python 示例。它只按 Git 当前索引中的文件更新 `SHA256SUMS`，不会递归扫描被忽略的本地乐谱：

```powershell
$publishRepo = (Resolve-Path .).Path.Replace('\','/')
git -c "safe.directory=$publishRepo" add -A
@'
import hashlib
from pathlib import Path
import subprocess

root = Path.cwd().resolve()
names = subprocess.check_output([
    'git', '-c', 'safe.directory=' + root.as_posix(), 'ls-files', '-z'
]).decode('utf-8').strip('\0').split('\0')
assert names and not any(n.startswith('lyrics-included/') for n in names)
rows = []
for name in sorted(names):
    if name == 'SHA256SUMS':
        continue
    digest = hashlib.sha256()
    with (root / name).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    rows.append(f'{digest.hexdigest()}  {name}\n')
(root / 'SHA256SUMS').write_bytes(''.join(rows).encode('utf-8'))
'@ | python -B -
python -B tools/verify_release.py
git -c "safe.directory=$publishRepo" add SHA256SUMS
```

这段示例适用于仅维护说明等文件。修改数据、工具、下载清单或文件间的哈希引用时，还需要相应更新索引、分发记录并完整验证；实质数据修订应另立版本或修订号。

校验清单有两个用途：

- 仓库根目录 `SHA256SUMS`：校验这一份仓库快照中的文件，不包含其自身。
- Release 附件 `SHA256SUMS`：校验已发布 ZIP 和附件清单。它和元数据 ZIP 内部的仓库清单也不同。

本次主仓库文档与固定元数据 ZIP 的文档可以不同，各自使用配套清单。不要把附件清单覆盖到仓库根目录，也不要把旧元数据 ZIP 解压覆盖到已更新的主仓库中。

## 后续版本与下载方式

后续新版本在主仓库创建新的 tag/Release，上传对应版本的省份包和元数据包；届时更新 README、`release-assets.json`、分发记录和全部相关校验值。保持既有 v261103 固定下载地址不变。

新用户可使用 `git clone --depth 1 https://github.com/m-july/Anthology-of-Chinese-Folk-Songs.git` 获取最新文件，避免下载旧乐谱历史。完整克隆仍会包含历史数据，这是保留既有提交的结果。参阅 [Git 浅克隆说明](https://git-scm.com/docs/git-clone)。

使用数据时，选择主仓库或固定元数据 ZIP 作为元数据根目录；按需下载 11 个省份 ZIP，解压到同一乐谱根目录，也可通过 `--data-root` 将两者分开。原始扫描图像不分发；详细格式、质量限制和查询方法见 [README.md](README.md) 与 [metadata/QUALITY.md](metadata/QUALITY.md)。
