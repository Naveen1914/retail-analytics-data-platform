import subprocess

steps = [
"transform.py",
"quality_check.py",
"aggregate_orders.py",
"kpi_report.py"
]

print("\nSTARTING PIPELINE\n")

for step in steps:

    print(f"\nRunning {step}\n")

    result = subprocess.run(
        ["python", step]
    )

    if result.returncode != 0:

        raise Exception(
            f"{step} FAILED"
        )

print("\nPIPELINE COMPLETED\n")