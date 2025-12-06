# PdfIlluReplace 中文Readme

当 PDF 中出现 `<$imagepage:"path">` 时，将在该页上添加位于 `"path"` 的图片。

配合 Scrivener 编纂使用，以弥补 Scrivener 无法让图片独占整页的问题。
需要你在文档中自行添加分页符，确保该页只有这一段占位符，以避免有用的文字被替换掉。

用法：

```
python main.py input.pdf image_directory
```

其中 `input.pdf` 是要处理的文档，`image_directory` 是外部图片所在的文件夹。
文档中的路径应使用相对路径。
需要PyMuPDF。

# PIlluReplace English Readme

When `<$imagepage:"path">` appears in a PDF, that page will be replaced with the image located at `"path"`.

Use this together with Scrivener’s Compile feature to work around its inability to make an inserted image occupy a full page.
You must manually insert a page break and ensure that the placeholder is the only content on that page, otherwise useful text may be lost.

Usage:

```
python main.py input.pdf image_directory
```

`input.pdf` is the document you want to process, and `image_directory` is the folder where the external images are stored.
Paths inside the document should use relative paths.

Need PyMuPDF.