This repository creates a stream library based on Apple Aerial Screensaver videos. The folder structure is intened to use with Jellyfin as a Library for playback.
Runnin `build_sources.py` creates a following folder structure
```
Screensavers
├── <Location> - <Day/Night> - <Quality> - <Version>
└── Dubai Skyline - Night - 4K HDR - 1b
    ├── Dubai Skyline - Night - 4K HDR - 1b.strm
    ├── movie.nfo 
    └── poster.jpg
```
Run this script in a desired location and point Jellyfin's library to Screensavers folder.
This solution stores only links to streams and metadata minimising the disk usage while being completely playable in Jellyfin interface.

Each video is saved into the stream file only once. The stream quality preference is hardcoded into the python script. You can alter the default behaviour by changing the order of the list in the variable `Q_preference`.

### Source
The source of the data is [Spreadsheet](https://docs.google.com/spreadsheets/d/1bboTohF06r-fafrImTExAPqM9m6h2m2lgJyAkQuYVJI/edit?pli=1&gid=1684411812#gid=1684411812) shared by _tylersemailforreal_.

### TODOs
- [ ] Improve CLI interface for clarity
- [ ] Add localization strings as subtitles
- [ ] Pull data directly from Apple's servers
