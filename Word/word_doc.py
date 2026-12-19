from  docx import Document

doc=Document()
doc.add_heading('Automated report',level=0)
doc.add_paragraph('This repoart was generated automatically using python.')
doc.add_paragraph('You can add multiple paragraphs, tables, and images.')
doc.save('report.docx')
