import re
import subprocess

import pytest
import rhdt_mpl
import matplotlib.pyplot as plt


@pytest.mark.parametrize("columns, points", [(1, 246), (2, 510)])
def test_page_width(tmp_path, columns, points):
    fig, ax = plt.subplots(figsize=rhdt_mpl.figsize(columns))
    ax.set(xlabel="x", ylabel="y")
    fig.savefig(tmp_path / "f.pdf")
    plt.close(fig)
    info = subprocess.run(["pdfinfo", tmp_path / "f.pdf"], capture_output=True, text=True, check=True).stdout
    width = float(re.search(r"Page size:\s+([\d.]+)", info)[1])
    assert width == pytest.approx(points, abs=0.5)
