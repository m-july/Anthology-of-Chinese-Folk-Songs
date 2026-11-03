# 主仓库与 Releases 的维护说明

主仓库统一维护最新元数据、工具、文档和 Releases。当前发布页为 [v261104](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/tag/v261104)。**Release 标签是 v261104，数据版本与附件文件名仍是 v261103**；此次仅改变分发入口，没有重新运行识别或改写歌曲记录。

## 当前布局

- 持续维护的仓库：[https://github.com/m-july/Anthology-of-Chinese-Folk-Songs](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs)。
- 下载附件：上述 Release 中的 11 个省份乐谱 ZIP、1 个元数据 ZIP、`RELEASE_ASSETS.json` 和附件 `SHA256SUMS`，共 14 个文件。
- 本地主仓库：`J:\ACADEMIC\JianpuDigitization2025\DATASET-release\tmp_git\Anthology-of-Chinese-Folk-Songs`。
- 正在使用的完整数据集保持原路径；发布文档的维护在本地主仓库进行，不在完整数据集目录操作。

当前跟踪树含 50 个文件。旧乐谱留在 Git 历史中；本地 `lyrics-included/` 已忽略，可保留供本地使用。新的下载入口以 README 和 `release-assets.json` 为准。

## 本次修改后如何发布

本次只修改本地文件并验证，未提交、推送或修改任何远程内容。GitHub 已上传的 14 个附件，其服务器报告 SHA256 与原本地发布清单一致；无需为了更新下载入口再次上传这些 ZIP。

1. 在本地主仓库运行 `python -B tools/verify_release.py`，审查 `git diff --stat` 和说明文件。
2. 按正常流程 `git add -A`、commit、push 到主仓库 main；不需要强制推送。
3. 网页 Release 描述仍可能是旧文本：打开 [v261104](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/tag/v261104) 的编辑页面，用本仓库 `RELEASE_NOTES.md` 替换描述。标题可用 `Anthology of Chinese Folk Songs — v261104 (data v261103)`。
4. 既有 tag 和附件无需更改。编辑 Release 描述不会改变附件校验值；提交 main 分支也不会自动更新 tag 指向的源代码快照或 ZIP 内说明。

推荐人工操作命令：

```powershell
python -B tools/verify_release.py
git diff --stat
git add -A
git commit -m "Point dataset downloads to the main v261104 Release"
git push origin main
```

若 J: 盘报 `detected dubious ownership`，只为命令指定已知路径即可：

```powershell
$publishRepo = (Resolve-Path .).Path.Replace('\','/')
git -c "safe.directory=$publishRepo" status
```

其他 Git 命令同样可加 `-c "safe.directory=$publishRepo"`；无需修改全局安全设置。

## 固定附件与当前下载清单

已上传的元数据 ZIP 和 `RELEASE_ASSETS.json` 保留初始打包时的说明、来源字段和标签。它们用于追溯原始附件，不是当前下载 URL 的维护入口。本仓库的 `release-assets.json` 已更新为 v261104，并保留每个省份 ZIP 的文件名、大小和 SHA256。

如需使用最新说明和工具，优先克隆主仓库；使用固定元数据 ZIP 时，按 README 下载表获取同名省份包。不要把 ZIP 内的旧清单覆盖到更新后的仓库中。此次没有改写已发布附件的内部历史说明，也没有修改远程 Release 描述。

## 后续改文档时更新仓库校验清单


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

## 后续版本

未来版本都在主仓库创建 tag/Release，并更新 README、`release-assets.json`、分发记录及相关校验值。建议新版本的 Release tag、文件名和数据版本使用同一个版本号；当前 v261104 与 v261103 的区别已明确记录，无需为统一字符串改动既有记录。

新用户可用 `git clone --depth 1 https://github.com/m-july/Anthology-of-Chinese-Folk-Songs.git` 获取当前元数据和工具，避免下载历史乐谱。按需下载 11 个省份 ZIP，解压到同一乐谱根目录；也可通过 `--data-root` 将乐谱和元数据分开放置。

数据格式、查询方式和质量限制见 [README.md](README.md) 与 [metadata/QUALITY.md](metadata/QUALITY.md)。
