# Збірка одного виконуваного файлу для Windows і Linux:
#   poetry run pyinstaller smart-budget.spec
a = Analysis(
    ["app/main.py"],
    pathex=[SPECPATH],
    datas=[("app/ui/styles.qss", "app/ui")],
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    name="smart-budget",
    console=False,
)
