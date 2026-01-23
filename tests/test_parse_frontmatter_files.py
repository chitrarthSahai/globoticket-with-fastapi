import pytest
from globoticket.frontmatter import parse_frontmatter


frontmatter_text = """---
name: The Love for Three Oranges
artist: The Magic Methods
published: false
image: oranges.jpg
---
L'amour des trois oranges, Op. 33, is a satirical French-language opera by Sergei Prokofiev. (Picture from wikipedia)
"""
def test_parse_frontmatter_files():
    result = parse_frontmatter(frontmatter_text)
    print(result)
    assert result["name"] == "The Love for Three Oranges"
    assert result["artist"] == "The Magic Methods"
    assert result["published"] is False
    assert result["image"] == "oranges.jpg"
    assert "L'amour des trois oranges" in result["content"]