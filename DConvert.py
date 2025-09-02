from docling.document_converter import DocumentConverter

source = r"D:\Mukul\DocEdge_workplace\AE_Workplace\PO\0030048611.pdf"  # document per local path or URL
converter = DocumentConverter()
result = converter.convert(source)
print(result.document.export_to_markdown())  




