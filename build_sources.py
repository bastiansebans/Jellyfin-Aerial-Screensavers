import os
import openpyxl
import re
import shutil
import subprocess
import sys
from pathlib import Path

# Updated Q_preference to reflect specific column names for quality, in priority order
Q_preference = ["4K", "HDR", "H264", "240p"]


# Original source
# https://docs.google.com/spreadsheets/d/1bboTohF06r-fafrImTExAPqM9m6h2m2lgJyAkQuYVJI/edit?pli=1&gid=1684411812#gid=1684411812
xlsx_file = "ATV- Screensavers.xlsx"
script_dir = Path(__file__).resolve().parent

def process_xlsx(file_path):
    """
    Reads an XLSX file, filters for rows with valid data and a link in the Location column,
    and returns structured data with selected quality.
    """
    filtered_rows_data = []
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active
    
    header_values = [str(cell.value).strip() if cell.value is not None else "" for cell in sheet[1]]

    for row_idx, row in enumerate(sheet.iter_rows(min_row=2), start=2):
        location = row[0].value
        name = row[1].value
        version = row[2].value

        if any(v is None for v in (location, name, version)):
            continue

        qualities = []

        for r in row[3::]:
            if r.value is not None\
            and r.hyperlink\
            and "http" in r.hyperlink.target:
                qualities.append({"quality": r.value, "url": r.hyperlink.target})

        if len(qualities) == 0:
            # print(f"No urls for {location} - {name} - {version}")
            continue

        quality = None
        url = None
        
        # print(f"{location} - {name} - {version}")

        for q in Q_preference:
            # print(f"Preference {q}")
            matches = [item for item in qualities if q in str(item.get("quality", ""))]
            if len(matches)>0:
                quality = matches[0]["quality"]
                url = matches[0]["url"]
                break

        if quality is None or url is None:
            print(f"{location} - {name} - {version}")
            print("No quality found!")
            continue

        folder_name = f"{location} - {name} - {version} - {quality}"
        safe_folder_name = re.sub(r'[<>:"/\\|?*]', "_", folder_name)
        print(safe_folder_name)


        target_dir = script_dir / "Screensavers" / safe_folder_name
        target_dir.mkdir(parents=True, exist_ok=True)


        sorttitle = name
        plot = f"Apple TV aerial screensaver of {location} {name}."
        studio = "Apple TV Screensavers"
        nfo_content = f"""<?xml version="1.0" encoding="utf-8"?>
        <movie>
          <title>{name}</title>
          <sorttitle>{sorttitle}</sorttitle>
          <plot>{plot}</plot>
          <tag>{quality}</tag>
          <studio>{studio}</studio>
        </movie>
        """
        strm_file = target_dir / f"{safe_folder_name}.strm"
        strm_file.write_text(url + "\n", encoding="utf-8")

        nfo_file = target_dir / "movie.nfo"
        nfo_file.write_text(nfo_content, encoding="utf-8")


        temp_frame = target_dir / "first_frame.png"
        poster_file = target_dir / "poster.jpg"
        backdrop_file = target_dir / "backdrop.jpg"

        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise RuntimeError("ffmpeg not found in PATH")

        cmd = [
            ffmpeg,
            "-loglevel", "error",
            "-y",
            "-an",
            "-sn",
            "-dn",
            "-i", url,
            "-frames:v", "1",
            str(poster_file),
        ]

        subprocess.run(cmd, check=True)
        shutil.copy2(poster_file, backdrop_file)

        print(f"Created: {poster_file}")
        print(f"Created: {backdrop_file}")

if __name__ == "__main__":
    data = process_xlsx(xlsx_file)
        
        # if data: # If there's any data after filtering
        #     print("\nFiltered data:")
        #     for item in data:
        #         print(f"{item['location']} - {item['name']} - {item['version']} - {item['quality']}")
        # else:
        #     print("\nNo rows containing valid data and a link were found or processed data is empty.")