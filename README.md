# 交互型反应表格 · Interactive Reaction Table

一个用于整理化学反应记录的 Codex 技能。每个反应占一行，首列显示 ChemDraw 导出的反应式，其余列可填写**分离产率、Rf、TLC 洗脱剂和比例**。支持本地 HTML，也可以生成适用于聊天内展示的表格。

## 支持的来源

| 来源 | 用途 |
| --- | --- |
| ChemDraw（CDX、CDXML） | 从可编辑结构开始，导出反应式并保留 CDXML。 |
| 图片、PDF 和实验文档 | 根据结构式重绘，并标出无法可靠确认的细节。 |
| LabArchives 或其他电子实验记录 | 读取指定范围的反应式和实验结果，记录来源。 |
| 用户提供的 SMILES、MOL 或 SDF | 将已知反应物和产物导入 ChemDraw，编排成反应式。 |

拟议反应和缺失反应式会显式标记。重排或更新表格时，稳定的反应 ID 用来保留已填写的值，包括主动清空的字段。

## 在 Codex 中安装

将本仓库克隆到用户的 Codex 技能目录，目录名使用 `interactive-reaction-table`。

```powershell
$skillRoot = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $HOME '.codex/skills' }
New-Item -ItemType Directory -Path $skillRoot -Force | Out-Null
git clone https://github.com/doubob688-lgtm/interactive-reaction-table.git (Join-Path $skillRoot 'interactive-reaction-table')
```

```sh
skill_root="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_root"
git clone https://github.com/doubob688-lgtm/interactive-reaction-table.git "$skill_root/interactive-reaction-table"
```

在新的 Codex 对话中调用：

> 用 $interactive-reaction-table 整理我提供的反应图。每个反应一行，首列用 ChemDraw 反应式，保存为可填写的 HTML，并附可编辑 CDXML。

## 本地生成表格

生成 HTML 需要 **Python 3.9+**。打开或导出原生 ChemDraw 图需要本机的 **ChemDraw**。如果你已有 ChemDraw 导出的 PNG 或 SVG，构建表格时可以直接嵌入。

```sh
python scripts/build_table.py examples/sample.json reaction-table.html
```

- 用浏览器打开生成的 HTML，直接编辑三个结果字段。是否能在重开文件后恢复内容取决于浏览器是否为该页面提供本地存储。
- 添加 `--inline` 生成 HTML 片段，适用于支持互动 HTML 和状态 API 的聊天界面。
- 更新已有表格时，保留原来的表格 ID 和反应 ID，用 `--replace` 写回同一个 HTML 路径。这样可以继续读取该页面原先的浏览器存储。
- 在清单中填入 CDXML 路径并添加 `--cdxml-zip reaction-schemes.zip`，导出可编辑的结构文件。
- 示例使用虚构记录和一张演示用 SVG，可以直接测试填写、恢复和打包 CDXML。第二行演示缺图标记。

详见 [清单格式](references/manifest.md) 和 [反应式绘制流程](references/chemistry-workflow.md)。
