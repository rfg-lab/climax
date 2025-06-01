# slider widget tests.
# for coverage, run:
# coverage run -m pytest -s
# or if you want to include branches:
# coverage run --branch -m pytest
# followed by:
# coverage report -i


from climax._slider import Slider

def test_slider_value_clamping():
    slider = Slider(min=0, max=10, step=1)
    slider.value = 15
    assert slider.value == 10
    slider.value = -5
    assert slider.value == 0

def test_slider_step():
    slider = Slider(min=0, max=10, step=2)
    slider.value = 4
    assert slider.value == 4
    slider.action_slide_right()
    assert slider.value == 6
    slider.action_slide_left()
    assert slider.value == 4