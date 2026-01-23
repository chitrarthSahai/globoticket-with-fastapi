from pathlib import Path
import yaml
import re
from typing import Any

FRONTMATTER_DIR = Path(__file__).parent.parent / "product_info"

def find_frontmatter_file(product_code: str, frontmatter_dir: Path) -> Path :
    """
    Find a file named product_code.yml in the given frontmatter directory.
    
    :param product_code: Product code of the event
    :type product_code: str
    :param frontmatter_dir: Directory containing frontmatter files
    :type frontmatter_dir: Path
    :return: Path to the frontmatter file
    :rtype: Path
    """
    try:
        files = list(frontmatter_dir.rglob(f"{product_code}.yml"))
        if not files:
            raise FileNotFoundError(f"No frontmatter file found for product code: {product_code}")
        return files[0].resolve()
    except FileNotFoundError as e:
        raise FileNotFoundError(f"No frontmatter file found for product code: {product_code}")
    

#Let's create a custom exception type
class InvalidFrontMatterError(Exception):
    """Exception raised for errors in the frontmatter format."""
    pass


FRONTMATTER_REGEX = re.compile(r'^---\s*\r?\n(?P<yaml>[\s\S]*?)\r?\n^---\s*$\r?\n?(?P<content>[\s\S]*)', re.M)


def parse_frontmatter(frontmatter: str) -> dict[str, Any]:
    """
    Parse frontmatter from a string.
    
    :param frontmatter: String containing frontmatter
    :type frontmatter: str
    :return: Dictionary with 'metadata' and 'content' keys
    :rtype: dict[str, Any]
    :raises InvalidFrontMatterError: If the frontmatter format is invalid
    """
    data: dict[str, Any] = {}
    match = FRONTMATTER_REGEX.match(frontmatter)
    if not match:
        raise InvalidFrontMatterError("Frontmatter format is invalid.")
    
    yaml_content = match.group('yaml')
    content = match.group('content')
    
    try:
        data = yaml.safe_load(yaml_content)
        data["content"] = content or ""
    except yaml.YAMLError as e:
        raise InvalidFrontMatterError(f"YAML parsing error: {e}")
    
    return data


def get_frontmatter(product_code: str) -> dict[str, Any]:
    """
    Get frontmatter data for a given product code.
    
    :param product_code: Product code of the event
    :type product_code: str
    :return: Dictionary with frontmatter data
    :rtype: dict[str, Any]
    :raises FileNotFoundError: If the frontmatter file is not found
    :raises InvalidFrontMatterError: If the frontmatter format is invalid
    """
    frontmatter_file_content = find_frontmatter_file(product_code, FRONTMATTER_DIR).read_text(encoding="utf-8")
    
    return parse_frontmatter(frontmatter_file_content)