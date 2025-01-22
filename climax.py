from rich_pixels import Pixels

from textual.app import App, ComposeResult, RenderResult
from textual.containers import HorizontalGroup, VerticalScroll
from textual.widget import Widget
from textual.widgets import Footer, Header

class ImagePanel(Widget):
    def __init__(self, theimage):
        super().__init__()
        self.pixels = None

        if isinstance(theimage, str):
            self.pixels = Pixels.from_image_path(theimage)

    def render(self) -> RenderResult:
        return self.pixels

class climax(App):
    """a Command Line IMAge eXplorer."""

    BINDINGS = [("k", "toggle_dark", "Toggle dark mode")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield ImagePanel('cells_movie.tif')
        yield Footer()

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )


if __name__ == "__main__":
    app = climax()
    app.run()