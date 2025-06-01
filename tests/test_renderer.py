# image renderer widget tests.
# for coverage, run:
# coverage run -m pytest -s
# or if you want to include branches:
# coverage run --branch -m pytest
# followed by:
# coverage report -i


import numpy
from climax._renderer import HalfcellRenderer, _get_color

def test_halfcell_renderer_basic():
    img = numpy.zeros((4, 4, 3), dtype=int)
    renderer = HalfcellRenderer(img)
    segments = renderer.render(None)
    assert segments  # Should produce some segments

def test_get_color_basic():
    assert _get_color((0, 0, 0)) == "rgb(0,0,0)"
    assert _get_color((255, 255, 255)) == "rgb(255,255,255)"
    assert _get_color((128, 64, 32)) == "rgb(128,64,32)"