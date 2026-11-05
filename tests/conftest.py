import pytest

PAGE_ONE = """
<html><body>
  <div class="quote">
    <span class="text">“Primeira citação.”</span>
    <span>by <small class="author">Autor A</small></span>
    <div class="tags"><a class="tag">vida</a><a class="tag">amor</a></div>
  </div>
  <div class="quote">
    <span class="text">“Segunda citação.”</span>
    <span>by <small class="author">Autor B</small></span>
    <div class="tags"></div>
  </div>
  <nav><ul class="pager"><li class="next"><a href="/page/2/">Next</a></li></ul></nav>
</body></html>
"""

PAGE_TWO = """
<html><body>
  <div class="quote">
    <span class="text">“Terceira citação.”</span>
    <span>by <small class="author">Autor C</small></span>
    <div class="tags"><a class="tag">arte</a></div>
  </div>
</body></html>
"""


@pytest.fixture
def page_one_html() -> str:
    return PAGE_ONE


@pytest.fixture
def page_two_html() -> str:
    return PAGE_TWO
