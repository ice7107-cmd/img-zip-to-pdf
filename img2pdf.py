import os
import sys
import zipfile
import tempfile
import subprocess
import re
from pathlib import Path

IMG_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.bmp', '.webp', '.tiff', '.tif', '.gif'}


def natural_sort_key(s):
    return [int(c) if c.isdigit() else c.lower() for c in re.split(r'(\d+)', str(s))]


def extract_archive(archive_path: str, dest_dir: str):
    ext = Path(archive_path).suffix.lower()
    if ext == '.zip':
        with zipfile.ZipFile(archive_path, 'r') as zf:
            zf.extractall(dest_dir)
    elif ext == '.rar':
        subprocess.run(['bsdtar', 'xf', archive_path, '-C', dest_dir],
                       check=True, capture_output=True)
    else:
        print(f"错误: 不支持的压缩格式 '{ext}'，仅支持 .zip 和 .rar")
        sys.exit(1)


def images_to_pdf(image_paths: list[str], output_path: str):
    try:
        from PIL import Image
        from PIL import JpegImagePlugin
        import PIL.PdfImagePlugin
        _ = JpegImagePlugin._save
        _ = PIL.PdfImagePlugin
    except ImportError:
        print("错误: 未安装 Pillow，请运行: pip3 install Pillow")
        sys.exit(1)

    if not image_paths:
        print("错误: 压缩包中没有找到支持的图片文件")
        sys.exit(1)

    images = [Image.open(p).convert('RGB') for p in image_paths]
    first, *rest = images
    first.save(output_path, save_all=True, append_images=rest)
    print(f"PDF 已生成: {output_path} ({len(images)} 页)")


def main():
    if len(sys.argv) < 2:
        print(f"用法: python3 {sys.argv[0]} <压缩文件> [-o 输出路径]")
        sys.exit(1)

    archive = Path(sys.argv[1])
    if not archive.exists():
        print(f"错误: 文件不存在: {archive}")
        sys.exit(1)

    output = sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == '-o' else str(archive.with_suffix('.pdf'))

    with tempfile.TemporaryDirectory() as tmpdir:
        print(f"解压中: {archive.name}")
        extract_archive(str(archive), tmpdir)

        all_files = []
        for root, _, files in os.walk(tmpdir):
            for f in files:
                if Path(f).suffix.lower() in IMG_EXTENSIONS:
                    all_files.append(os.path.join(root, f))

        if not all_files:
            print("错误: 压缩包中未找到支持的图片文件")
            sys.exit(1)

        all_files.sort(key=natural_sort_key)
        print(f"找到 {len(all_files)} 张图片，生成 PDF...")
        images_to_pdf(all_files, output)


if __name__ == '__main__':
    main()
