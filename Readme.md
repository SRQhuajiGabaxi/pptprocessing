# PPT Processing 工具集

该项目用于批量解析、检测、清理并重新打包 `.pptx` 文件（PowerPoint 文档）。
通过中间 XML 结构，可以直接修改内部内容（如删除图片描述、检测关键字等）。

---

## 项目结构

```
pptprocessing/
├── ppt_to_xml.sh     # 将 .pptx 解压为 XML 文件夹
├── clean.py          # 删除所有 descr 属性
├── search.py         # 搜索指定关键词（需手动修改脚本内变量）
├── xml_to_ppt.sh     # 将修改后的 XML 文件重新打包为 .pptx
└── Readme.md         # 使用说明
```

---

## 使用流程

### 1. 解压 PPTX

```bash
bash ppt_to_xml.sh
```

执行后会在当前目录生成一个 `ppt_xml/` 文件夹，包含所有内部 XML 文件，例如：

```
ppt/
_rels/
docProps/
[Content_Types].xml
```

---

### 2. 检查和清理内容

#### （1）搜索关键词

```bash
python3 search.py
```

说明：
- `search.py` 会递归扫描指定目录下的所有 `.xml` 与 `.rels` 文件；
- **关键词需要手动在脚本内修改**（编辑 `search.py`，找到 `KEYWORDS = [...]` 一行进行修改）；
- 输出格式为：匹配到的文件路径与包含关键词的行。

#### （2）清理 descr 标签

```bash
python3 clean.py
```

说明：
- 自动遍历所有 `.xml` 文件；
- 删除形如  
  ```xml
  <p:cNvPr id="2" name="Image 0" descr="..."/>
  ```  
  中的 `descr="..."` 属性；
- 修改后会**覆盖原文件**，请提前备份。

---

### 3. 重新打包 PPTX

```bash
bash xml_to_ppt.sh
```

脚本会把 `ppt_xml/` 重新压缩为新的文件，例如：

```
example_new.pptx
```

---

## 注意事项

- `.pptx` 实质为 ZIP 文件，内部遵循 Office Open XML 格式；
- 删除某些标签（如 `.rels` 中的关系引用）可能导致文件损坏；
- 建议操作前备份；
- Word (`.docx`) 和 Excel (`.xlsx`) 文件结构类似，也可用类似方法处理。

---

## License

MIT License
