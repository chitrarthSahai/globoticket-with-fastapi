from pathlib import Path

import pytest

from globoticket.frontmatter import find_frontmatter_file

TEST_FM_PATH = Path(__file__).parent.parent / "product_info"

def test_find_frontmatter_file_exists():
    product_code = "123456"
    expected_file = TEST_FM_PATH / "dummy/123456.yml"
    result = find_frontmatter_file(product_code, TEST_FM_PATH)
    assert result == expected_file

def test_find_frontmatter_file_not_exists():
    product_code = "999999"
    with pytest.raises(FileNotFoundError):
        find_frontmatter_file(product_code, TEST_FM_PATH)