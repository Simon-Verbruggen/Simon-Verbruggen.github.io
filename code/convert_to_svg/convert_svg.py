import pymupdf  # PyMuPDF

def pdf_to_svg(pdf_path, output_path, text_as_path=False):
    doc = pymupdf.open(pdf_path)
    svg = doc[0].get_svg_image(text_as_path=text_as_path)
    out = f"pdf_path"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Saved {output_path}")
    doc.close()

pdf_to_svg("code/TikZ/hat_functions/hat_functions_def/hat_functions.pdf", "assets/figures/hat_functions.svg")
pdf_to_svg("code/TikZ/overview_methods/FEM/total/standalone.pdf", "assets/figures/overview_methods/FEM/standalone.svg")
# radiation condition
pdf_to_svg("code/TikZ/overview_methods/radiation_condition/total/standalone.pdf", "assets/figures/radiation_condition/BEM/standalone.svg")
# FEM
pdf_to_svg("code/TikZ/overview_methods/FEM/total_bounding/standalone.pdf", "assets/figures/radiation_condition/FEM/standalone.svg")