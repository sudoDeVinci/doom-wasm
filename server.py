from typing import Final, no_type_check, Callable
from flask import (
    Blueprint,
    Response,
    jsonify,
    redirect,
    render_template,
    request,
    send_from_directory,
    Flask
)

from pathlib import Path
from typing import Final
from werkzeug.wrappers import Response as ResponseWrapper

CWD: Final[Path] = Path(__file__).parent.absolute().resolve()
JS: Final[Path] = CWD / "js"
CSS: Final[Path] = CWD / "css"
ICONS: Final[Path] = CWD / "icons"
VIEWS: Final[Path] = CWD / "views"

AssetRouter = Blueprint("assets", __name__, template_folder=str(VIEWS), static_folder=str(CWD))

PageRouter = Blueprint(
    "pages", __name__, template_folder=str(VIEWS), static_folder=str(CWD)
)

@AssetRouter.route("/css", defaults={"filepath": ""}, methods=["GET"])
@AssetRouter.route("/css/<path:filepath>", methods=["GET"])
def css(filepath: str="") -> Response:
    return send_from_directory(CSS, filepath)


@AssetRouter.route("/js", defaults={"filepath": ""}, methods=["GET"])
@AssetRouter.route("/js/<path:filepath>", methods=["GET"])
def js(filepath: str="") -> Response:
    return send_from_directory(JS, filepath)


@AssetRouter.route("/icons", defaults={"iconpath": ""}, methods=["GET"])
@AssetRouter.route("/icons/<path:iconpath>", methods=["GET"])
def icons(iconpath: str="") -> Response:
    return send_from_directory(ICONS, iconpath)

@no_type_check
@PageRouter.route("/", methods=["GET"])
async def doom() -> Response | str:
    return render_template(
        "doom.html",
    )

@no_type_check
@PageRouter.route("/favicon.ico", methods=["GET"])
async def favicon() -> Response | str:
    return send_from_directory(
        ICONS, "favicon.ico", mimetype="image/vnd.microsoft.icon"
    )

@AssetRouter.route("/doom.wasm", methods=["GET"])
def doom_wasm() -> Response:
    """
    Serve the Doom WebAssembly module.
    This is used to run the Doom game in the browser.
    """
    return send_from_directory(JS, "doom.wasm", mimetype='application/wasm')



if __name__ == "__main__":
    app = Flask(__name__)
    app.register_blueprint(PageRouter)
    app.register_blueprint(AssetRouter)

    @app.context_processor
    def inject_builtins() -> dict[str, Callable]:
        return {"enumerate": enumerate}

    app.run(debug=False, port=5000, host="0.0.0.0")