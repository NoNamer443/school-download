import sys
from curl_cffi import requests
from lxml import html
import typer
from pathlib import Path
from urllib.parse import urljoin
from typing import cast

type Json = dict[str, Json] | list[Json] | str | int | float | None
URL = "https://nonamer443.github.io/school-download/"
app = typer.Typer()


def print_err_log(err_type: str, src: str, content: object) -> None:
    print(f"[err] {err_type=}, {src=}, {content=!r}", file=sys.stderr)


@app.command()
def download(path: Path = Path(".")) -> None:
    response = requests.get(URL)
    if response.status_code != 200:
        print_err_log("status_code", URL, response.status_code)
        return
    content_type = response.headers.get("Content-Type", None)
    if not isinstance(content_type, str) or not content_type.startswith("text/html"):
        print_err_log("content_type", URL, content_type)
        return

    tree = html.fromstring(response.content)
    xpath = cast(list[str], tree.xpath("//ul[@id=\"file-list\"]/li/a/@href"))
    for s in xpath:
        # print(i)
        x = requests.get(urljoin(URL, s))
        if x.status_code != 200:
            print_err_log("status_code", s, x.status_code)
            continue
        (path / Path(s).name).write_bytes(x.content)
        # print(s)


if __name__ == "__main__":
    app()
