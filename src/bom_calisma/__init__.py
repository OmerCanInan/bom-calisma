"""BOM: 112 çağrı metnini, simüle edilen bir RISC-V işlemcide sınıflandırır."""


# NE İŞE YARAR: `uv run bom-calisma` komutu; servisi başlatır.
# KULLANAN: komut satırı (pyproject.toml, [project.scripts]).
def main() -> None:
    from .servis import main as servisi_baslat   # burada yüklenir: paketi içe aktarmak servisi yüklemesin
    servisi_baslat()
