from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
import time
import os

def create_pdf_report(results, output_path):
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    styles = getSampleStyleSheet()
    flow = []

    for disc, info in results.items():

        flow.append(Paragraph(f"<b>Disciplina:</b> {disc}", styles["Heading2"]))
        flow.append(Paragraph(info["interpretacao"], styles["BodyText"]))
        flow.append(Spacer(1, 12))

        # Aguardar imagem existir
        wait_file(info["boxplot_mfa"])
        wait_file(info["boxplot_tx"])

        flow.append(Image(info["boxplot_mfa"], width=450, height=350))
        flow.append(Image(info["boxplot_tx"], width=450, height=350))

        flow.append(PageBreak())

    doc.build(flow)


def wait_file(path, timeout=10):
    t0 = time.time()
    while not os.path.exists(path):
        if time.time() - t0 > timeout:
            break
        time.sleep(0.2)
