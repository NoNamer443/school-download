from curl_cffi import requests
from lxml import html
import typer
from datetime import datetime
from pathlib import Path
import json
from urllib.parse import urljoin
from typing import cast

type Json = dict[str, Json] | list[Json] | str | int | float | None
URL = "https://nonamer443.github.io/school-download/"
app = typer.Typer()
REPLACE = str.maketrans({
    "/": "_",
    "\\": "_",
    ":": "_"
})


def write_err_log(obj: Json) -> None:
    with open(datetime.now().strftime("err_%Y-%m-%d_%H-%M-%S.log"), "w", encoding="UTF-8", newline="\n") as f:
        json.dump(obj, f)


@app.command()
def download(path: Path = Path(".")) -> None:
    response = requests.get(URL)
    if response.status_code != 200:
        write_err_log({
            "err_type": "status_code",
            "url": URL,
            "status_code": response.status_code
        })
        return
    content_type = response.headers.get("Content-Type", None)
    if not isinstance(content_type, str) or not content_type.startswith("text/html"):
        write_err_log({
            "err_type": "content_type",
            "url": URL,
            "content_type": content_type
        })
        return

    tree = html.fromstring(response.content)
    xpath = cast(list[str], tree.xpath("//ul[@id=\"file-list\"]/li/a/@href"))
    assert not isinstance(xpath, (float, int))
    for s in xpath:
        # print(i)
        x = requests.get(urljoin(URL, s))
        if x.status_code != 200:
            write_err_log({
                "err_type": "status_code",
                "url": s,
                "status_code": x.status_code
            })
            continue
        (path / Path(s).name).write_bytes(x.content)
        # print(s)


if __name__ == "__main__":
    app()