# Tools

`ayah.py` makes word timings for one reciter.

```
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install git+https://github.com/MahmoudAshraf97/ctc-forced-aligner.git uroman
# needs ffmpeg and ../text/quran-simple-tanzil.json copied to al/q.json

# per-ayah audio from EveryAyah (folder name), surahs 1-5:
python3 ayah.py MaherAlMuaiqly128kbps 1-5 out.json
# full-surah audio (base URL ending with /, files 001.mp3 ... 114.mp3):
FULL=https://server.example/reciter/ python3 ayah.py MyReciter 1-114 out.json
```

`merge2.py` merges outputs of several runs into one gzip file per reciter.
Tip: a free GitHub Actions runner (CPU) handles about 7 surah-chunks per reciter in parallel.
