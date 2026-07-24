import os

import pytest

from main import main
from config.settings import REPORT_PATH


@pytest.mark.integration
def test_full_scenario_produces_report_and_pdf():
    main()

    assert os.path.exists(REPORT_PATH)
