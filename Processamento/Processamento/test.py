import subprocess

resultado = subprocess.run(
    [
        "mysqldump",
        "-u", "root",
        "-pPassword@123",
        "db_portfolio"
    ],
    capture_output=True,
    text=True
)

print(resultado.returncode)
print(resultado.stdout)
print(resultado.stderr)