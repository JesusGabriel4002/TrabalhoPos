"""Organiza pasta pipeline/ e cria .zip de entrega."""
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIPELINE = ROOT / "pipeline"
DADOS_SRC = ROOT / "dados"
RELATORIO = ROOT / "relatorio" / "relatorio_tecnico.pdf"
ZIP_NAME = "Integrante1_Sobrenome1_e_Integrante2_Sobrenome2.zip"

NOTEBOOK = ROOT / "trabalho_mineracao_dados.ipynb"
CSVS = [
    DADOS_SRC / "transfermarkt_raw.csv",
    DADOS_SRC / "dataset_final.csv",
    DADOS_SRC / "clusters_resumo.csv",
    DADOS_SRC / "metricas_classificacao.csv",
]


def conferir_arquivos():
    """Para antes de apagar pipeline/ e o .zip se faltar algum arquivo da entrega."""
    faltando = [
        str(path.relative_to(ROOT))
        for path in (NOTEBOOK, *CSVS, RELATORIO)
        if not path.exists()
    ]
    if faltando:
        raise SystemExit("Entrega não criada. Faltam: " + ", ".join(faltando))


def organizar_pipeline():
    dados_dst = PIPELINE / "dados"
    if PIPELINE.exists():
        shutil.rmtree(PIPELINE)
    dados_dst.mkdir(parents=True)

    shutil.copy2(NOTEBOOK, PIPELINE)
    for csv in CSVS:
        shutil.copy2(csv, dados_dst)

    print(f"Pipeline organizado em {PIPELINE}")


def criar_zip():
    zip_path = ROOT / ZIP_NAME
    if zip_path.exists():
        zip_path.unlink()

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in PIPELINE.rglob("*"):
            if path.is_file():
                arcname = path.relative_to(ROOT)
                zf.write(path, arcname)
        zf.write(RELATORIO, RELATORIO.relative_to(ROOT))

    print(f"ZIP criado: {zip_path} ({zip_path.stat().st_size / 1024:.0f} KB)")


def main():
    conferir_arquivos()
    organizar_pipeline()
    criar_zip()


if __name__ == "__main__":
    main()
