import subprocess


def export_pdf(html, out):
    subprocess.run(["wkhtmltopdf", html, out], check=True)
