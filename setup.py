from cx_Freeze import  setup, Executable

executables = [Executable("main.py")]

setup(
    name="CrazyBirdPilot",
    version="1.0",
    description="Crazy Bird App",
    options={"build_exe":{"packages": ["pygame"]}},
    executables=executables
)