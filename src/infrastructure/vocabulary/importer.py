import asyncio
import csv
import re
from io import StringIO
from pathlib import Path

from src.infrastructure.http.client import HttpClient

profiles = "https://raw.githubusercontent.com/openlanguageprofiles/olp-en-cefrj/master/"
dictionary = "https://raw.githubusercontent.com/Badestrand/russian-dictionary/master/"
catalog = Path(__file__).with_name("catalog.tsv")


async def download(client: HttpClient, url: str, delimiter: str):
    response = await client.request("GET", url, timeout=120)
    if response.status != 200:
        raise RuntimeError(f"Ошибка загрузки словаря {response.status}")
    return csv.DictReader(StringIO(response.body.decode("utf-8-sig")), delimiter=delimiter)


async def build(client: HttpClient) -> None:
    levels = {}
    for filename in ("cefrj-vocabulary-profile-1.5.csv", "octanove-vocabulary-profile-c1c2-1.0.csv"):
        for row in await download(client, profiles + filename, ","):
            for word in row["headword"].split("/"):
                levels.setdefault((word.strip(), row["pos"]), row["CEFR"])

    pairs = {}
    used = set()
    for pos in ("noun", "verb", "adjective"):
        for row in await download(client, dictionary + pos + "s.csv", "\t"):
            ru = row["bare"]
            en = re.split("[,;]", row["translations_en"], maxsplit=1)[0].strip().removeprefix("to ")
            if not re.fullmatch("[а-яё]{2,64}", ru) or not re.fullmatch("[a-z]{2,64}", en):
                continue
            level = levels.get((en, pos))
            if level and ru not in pairs and en not in used:
                pairs[ru] = (level, en)
                used.add(en)

    if {level for level, _ in pairs.values()} != {"A1", "A2", "B1", "B2", "C1", "C2"}:
        raise ValueError("Неполный набор уровней")
    temp = catalog.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8") as output:
        for ru, (level, en) in pairs.items():
            output.write(f"{level}\t{ru}\t{en}\n")
    temp.replace(catalog)


async def main() -> None:
    client = HttpClient()
    try:
        await build(client)
    finally:
        await client.aclose()


if __name__ == "__main__":
    asyncio.run(main())
