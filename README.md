# img-zip-to-pdf

将 ZIP/RAR 压缩包内的图片按文件名顺序合成为一个 PDF 文件。

适用于 OpenCode Agent Skill，也可作为独立命令行工具使用。

## 作为 OpenCode Skill 安装

### 方式一：克隆仓库

```bash
git clone https://github.com/<你的用户名>/img-zip-to-pdf.git
# 在项目中使用
cp -r img-zip-to-pdf/.opencode/skills/img-zip-to-pdf <你的项目>/.opencode/skills/
# 或全局使用
cp -r img-zip-to-pdf/.opencode/skills/img-zip-to-pdf ~/.config/opencode/skills/
```

### 方式二：手动创建

在项目的 `.opencode/skills/` 或 `~/.config/opencode/skills/` 下创建 `img-zip-to-pdf/` 目录，放入 `SKILL.md` 和 `img2pdf.py`。

## 前置依赖

```bash
pip3 install Pillow
# 如需 RAR 支持（可选）
brew install unrar   # macOS
apt install unrar    # Linux
```

## 独立使用

```bash
python3 img2pdf.py 图片包.zip
python3 img2pdf.py 图片包.zip -o 输出.pdf
```

## 支持的图片格式

jpg, jpeg, png, bmp, webp, tiff, tif, gif

## License

MIT
