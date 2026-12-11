# Quran Word Timings — word-by-word timestamps for 98 reciters

Word-level timestamps (start/end of every word, in milliseconds) for the **complete Quran (all 114 surahs, 6236 ayahs)** recited by **98 reciters**, ready for karaoke-style highlighting, word-by-word follow-along, memorization (hifz) apps and research.

**Keywords:** Quran word timings, Quran word-by-word timestamps, Quran audio word segments, ayah word alignment, forced alignment Quran, karaoke Quran highlighting, everyayah word timings, quranicaudio, mp3quran, Maher Al-Muaiqly word timings, Sudais word timings, Mansour Al-Salemi, Saad Al-Ghamdi, Yasser Al-Dosari, Nasser Al-Qatami, Warsh, Idrees Abkar, Adel Al-Kalbani, Muhammad Al-Luhaidan, Abdulbari Ath-Thubaiti, Khalid Al-Jaleel, Abdullah Khayyat, Alijon Qori.

- **Every word, every ayah, every surah** for each reciter listed below.
- **Breath repeats are included.** When a reciter stops for breath and restarts a few words back, the repeated words get a second segment, so highlighting can follow the reciter back.
- **Audio is not included.** The timings match public audio files (EveryAyah per-ayah files; full-surah files on QuranicAudio / mp3quran). For the 50 mp3quran reciters (ids ending in `_mq<number>`) every surah comes from the full-surah file and `"~s"` covers all 114 surahs. URL patterns are in `reciters.csv`.

## Quick start

```python
import json, gzip
t = json.loads(gzip.open("data/MaherAlMuaiqly128kbps.json.gz").read())
print(t["1:2"])   # [0, 1, 0, 317, 1, 2, 317, 978, ...]
```

Audio for that ayah: `https://everyayah.com/data/MaherAlMuaiqly128kbps/001002.mp3`

## Format

One gzip-compressed JSON file per reciter in `data/`:

```
{
  "surah:ayah": [w0, w1, start_ms, end_ms,  w0, w1, start_ms, end_ms, ...],
  ...,
  "~s": { "surah": [[ayah1_start_ms, ayah1_end_ms], [ayah2_start_ms, ayah2_end_ms], ...] }   // only some reciters
}
```

- Each group of 4 numbers is one segment: words `w0` up to (not including) `w1`, usually `w1 = w0 + 1`.
- `start_ms` / `end_ms` are **relative to the start of the ayah** (the start of the per-ayah audio file).
- **Word index:** split the ayah text in `text/quran-simple-tanzil.json` on spaces and **skip pause marks** (ۖ ۗ ۚ ۛ ۙ ۘ ۜ ۞ …); word 0 is the first real word. Same word order as most word-by-word Quran data.
- Segments are in time order. **The same word index can appear twice**: the reciter paused and repeated it. To highlight: take the latest segment whose `start_ms` ≤ current time.
- **`"~u"`** (rare): surah → base URL of the backup recording the timings were made from, when the main server failed. Use that recording for those surahs.
- **`"~s"`** (only for surahs played from full-surah audio): that surah is played from the **full-surah file** (`surah_audio` in `reciters.csv`). `"~s"` gives each ayah's start/end inside that file. Absolute word time in the file = ayah start + `start_ms`.

See `sample/` for small readable examples.

## Reciters

| Reciter | Style | File id | Ayahs with breath repeats | Audio used |
|---|---|---|---|---|
| Abdul Basit Abdus-Samad | warsh | `warsh_Abdul_Basit_128kbps` | 696 | surahs 2, 4, 11, 17, 18, 20, 21, 22, 24, 30, 31, 36, 38, 39, 40, 41, 42, 44, 45, 46, 52, 53, 55, 57, 58, 73, 74, 75, 79, 101, 107 from full-surah audio |
| Abdul Basit Abdus-Samad | murattal | `Abdul_Basit_Murattal_192kbps` | 507 | ayah-by-ayah audio |
| Abdul Basit Abdus-Samad (Mujawwad) | mujawwad | `Abdul_Basit_Mujawwad_128kbps` | 167 | ayah-by-ayah audio |
| Abdullah Al-Juhany | murattal | `Abdullaah_3awwaad_Al-Juhaynee_128kbps` | 39 | ayah-by-ayah audio |
| Abdullah Al-Matrood | murattal | `Abdullah_Matroud_128kbps` | 49 | ayah-by-ayah audio |
| Abdullah Basfar | murattal | `Abdullah_Basfar_192kbps` | 457 | ayah-by-ayah audio |
| Abdurrahman As-Sudais | murattal | `Abdurrahmaan_As-Sudais_192kbps` | 216 | ayah-by-ayah audio |
| Abu Bakr Ash-Shatri | murattal | `Abu_Bakr_Ash-Shaatree_128kbps` | 602 | ayah-by-ayah audio |
| Ahmed Al-Ajmi | murattal | `Ahmed_ibn_Ali_al-Ajamy_128kbps_ketaballah.net` | 120 | surahs 9 from full-surah audio |
| Ahmed Neana | murattal | `Ahmed_Neana_128kbps` | 468 | ayah-by-ayah audio |
| Akram Al-Alaqimi | murattal | `Akram_AlAlaqimy_128kbps` | 842 | ayah-by-ayah audio |
| Al-Husary (Muallim) | teacher | `Husary_Muallim_128kbps` | 1977 | ayah-by-ayah audio |
| Ali Al-Hudhaifi | murattal | `Hudhaify_128kbps` | 607 | ayah-by-ayah audio |
| Ali Hajjaj Al-Suesy | murattal | `Ali_Hajjaj_AlSuesy_128kbps` | 420 | ayah-by-ayah audio |
| Ali Jaber | murattal | `Ali_Jaber_64kbps` | 137 | surahs 19 from full-surah audio |
| Aziz Alili | murattal | `aziz_alili_128kbps` | 288 | ayah-by-ayah audio |
| Fares Abbad | murattal | `Fares_Abbad_64kbps` | 22 | surahs 98 from full-surah audio |
| Hani Ar-Rifai | murattal | `Hani_Rifai_192kbps` | 175 | ayah-by-ayah audio |
| Ibrahim Al-Akhdar | murattal | `Ibrahim_Akhdar_32kbps` | 436 | ayah-by-ayah audio |
| Ibrahim Al-Dosary | warsh | `warsh_ibrahim_aldosary_128kbps` | 355 | ayah-by-ayah audio |
| Karim Mansoori | murattal | `Karim_Mansoori_40kbps` | 190 | ayah-by-ayah audio |
| Khalid Al-Qahtani | murattal | `Khaalid_Abdullaah_al-Qahtaanee_192kbps` | 319 | ayah-by-ayah audio |
| Khalifa Al-Tunaiji | murattal | `khalefa_al_tunaiji_64kbps` | 183 | ayah-by-ayah audio |
| Maher Al-Muaiqly | murattal | `MaherAlMuaiqly128kbps` | 658 | ayah-by-ayah audio |
| Mahmoud Ali Al-Banna | murattal | `mahmoud_ali_al_banna_32kbps` | 609 | ayah-by-ayah audio |
| Mahmoud Khalil Al-Husary | mujawwad | `Husary_128kbps_Mujawwad` | 658 | ayah-by-ayah audio |
| Mahmoud Khalil Al-Husary | murattal | `Husary_128kbps` | 168 | ayah-by-ayah audio |
| Mansour Al-Salemi | murattal | `Mansour_Al-Salemi` | 415 | all surahs from full-surah audio |
| Mishary Alafasy | murattal | `Alafasy_128kbps` | 275 | ayah-by-ayah audio |
| Mohamed Siddiq Al-Minshawi | murattal | `Minshawy_Murattal_128kbps` | 443 | ayah-by-ayah audio |
| Mohamed Siddiq Al-Minshawi (Mujawwad) | mujawwad | `Minshawy_Mujawwad_192kbps` | 171 | ayah-by-ayah audio |
| Mohammad At-Tablawi | murattal | `Mohammad_al_Tablaway_128kbps` | 208 | ayah-by-ayah audio |
| Muhammad AbdulKareem | murattal | `Muhammad_AbdulKareem_128kbps` | 334 | surahs 2, 26, 30 from full-surah audio |
| Muhammad Ayyub | murattal | `Muhammad_Ayyoub_128kbps` | 556 | ayah-by-ayah audio |
| Muhammad Jibreel | murattal | `Muhammad_Jibreel_128kbps` | 368 | ayah-by-ayah audio |
| Muhsin Al-Qasim | murattal | `Muhsin_Al_Qasim_192kbps` | 9 | surahs 15 from full-surah audio |
| Mustafa Ismail | murattal | `Mustafa_Ismail_48kbps` | 201 | surahs 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 74, 78 from full-surah audio |
| Nabil Ar-Rifai | murattal | `Nabil_Rifa3i_48kbps` | 258 | surahs 27, 41, 72, 74, 102 from full-surah audio |
| Nasser Al-Qatami | murattal | `Nasser_Alqatami_128kbps` | 858 | ayah-by-ayah audio |
| Saad Al-Ghamdi | murattal | `Ghamadi_40kbps` | 667 | surahs 3 from full-surah audio |
| Sahl Yassin | murattal | `Sahl_Yassin_128kbps` | 606 | ayah-by-ayah audio |
| Salah Al-Budair | murattal | `Salah_Al_Budair_128kbps` | 303 | ayah-by-ayah audio |
| Salah Bukhatir | murattal | `Salaah_AbdulRahman_Bukhatir_128kbps` | 436 | ayah-by-ayah audio |
| Saud Ash-Shuraim | murattal | `Saood_ash-Shuraym_128kbps` | 240 | ayah-by-ayah audio |
| Shahriar Parhizgar | murattal | `Parhizgar_48kbps` | 196 | ayah-by-ayah audio |
| Yaser Salamah | murattal | `Yaser_Salamah_128kbps` | 442 | ayah-by-ayah audio |
| Yasser Al-Dosari | murattal | `Yasser_Ad-Dussary_128kbps` | 523 | ayah-by-ayah audio |
| Yassin Al-Jazaery | warsh | `warsh_yassin_al_jazaery_64kbps` | 592 | ayah-by-ayah audio |

**mp3quran reciters (full-surah audio, all 114 surahs):**

| Reciter | Style | File id | Ayahs with breath repeats | Audio used |
|---|---|---|---|---|
| Abdelbari Al-Toubayti | murattal | `Abdelbari_Al_Toubayti_mq49` | 145 | all surahs from full-surah audio (mp3quran) |
| Abdul Aziz Al-Ahmad | murattal | `Abdul_Aziz_Al_Ahmad_mq55` | 187 | all surahs from full-surah audio (mp3quran) |
| Abdulaziz Az-Zahrani | murattal | `Abdulaziz_Az_Zahrani_mq56` | 409 | all surahs from full-surah audio (mp3quran) |
| Abdullah Al-Kandari | murattal | `Abdullah_Al_Kandari_mq202` | 420 | all surahs from full-surah audio (mp3quran) |
| Abdullah Al-Mousa | murattal | `Abdullah_Al_Mousa_mq243` | 663 | all surahs from full-surah audio (mp3quran) |
| Abdullah Albuajan | murattal | `Abdullah_Albuajan_mq58` | 373 | all surahs from full-surah audio (mp3quran) |
| Abdullah Khayyat | murattal | `Abdullah_Khayyat_mq61` | 154 | all surahs from full-surah audio (mp3quran) |
| Abdulmohsin Al-Obaikan | murattal | `Abdulmohsin_Al_Obaikan_mq69` | 140 | all surahs from full-surah audio (mp3quran) |
| Abdulrahman Al-Majed | murattal | `Abdulrahman_Al_Majed_mq236` | 150 | all surahs from full-surah audio (mp3quran) |
| Abdulrahman Alshahhat | murattal | `Abdulrahman_Alshahhat_mq287` | 324 | all surahs from full-surah audio (mp3quran) |
| Abdulwadood Haneef | murattal | `Abdulwadood_Haneef_mq71` | 238 | all surahs from full-surah audio (mp3quran) |
| Abdulwali Al-Arkani | murattal | `Abdulwali_Al_Arkani_mq72` | 275 | all surahs from full-surah audio (mp3quran) |
| Adel Al-Khalbany | murattal | `Adel_Al_Khalbany_mq160` | 366 | all surahs from full-surah audio (mp3quran) |
| Ahmad Al-Hawashi | murattal | `Ahmad_Al_Hawashi_mq6` | 450 | all surahs from full-surah audio (mp3quran) |
| Ahmad Al-Nufais | murattal | `Ahmad_Al_Nufais_mq259` | 415 | all surahs from full-surah audio (mp3quran) |
| Ahmad Saber | murattal | `Ahmad_Saber_mq8` | 200 | all surahs from full-surah audio (mp3quran) |
| Ahmed Al-Trabulsi | murattal | `Ahmed_Al_trabulsi_mq201` | 115 | all surahs from full-surah audio (mp3quran) |
| Alijon Qori | murattal | `Alijon_Qori_mq21196` | 877 | all surahs from full-surah audio (mp3quran) |
| Bandar Balilah | murattal | `Bandar_Balilah_mq217` | 428 | all surahs from full-surah audio (mp3quran) |
| Dawood Hamza | murattal | `Dawood_Hamza_mq25` | 170 | all surahs from full-surah audio (mp3quran) |
| Emad Hafez | murattal | `Emad_Hafez_mq78` | 445 | all surahs from full-surah audio (mp3quran) |
| Hashim Abu Dalal | murattal | `Hashim_Abu_Dalal_mq280` | 49 | all surahs from full-surah audio (mp3quran) |
| Hatem Fareed Alwaer | murattal | `Hatem_Fareed_Alwaer_mq163` | 106 | all surahs from full-surah audio (mp3quran) |
| Ibrahim Al-Asiri | murattal | `Ibrahim_Al_Asiri_mq3` | 318 | all surahs from full-surah audio (mp3quran) |
| Ibrahim Aljormy | murattal | `Ibrahim_Aljormy_mq164` | 569 | all surahs from full-surah audio (mp3quran) |
| Idrees Abkr | murattal | `Idrees_Abkr_mq12` | 359 | all surahs from full-surah audio (mp3quran) |
| Jamaan Alosaimi | murattal | `Jamaan_Alosaimi_mq181` | 479 | all surahs from full-surah audio (mp3quran) |
| Khalid Al-Jileel | murattal | `Khalid_Al_Jileel_mq20` | 455 | all surahs from full-surah audio (mp3quran) |
| Khalid Almohana | murattal | `Khalid_Almohana_mq159` | 236 | all surahs from full-surah audio (mp3quran) |
| Mahmood Al-Rifai | murattal | `Mahmood_Al_rifai_mq165` | 442 | all surahs from full-surah audio (mp3quran) |
| Majed Al-Zamil | murattal | `Majed_Al_Zamil_mq139` | 564 | all surahs from full-surah audio (mp3quran) |
| Moeedh Alharthi | murattal | `Moeedh_Alharthi_mq197` | 46 | all surahs from full-surah audio (mp3quran) |
| Mohammad Rashad Alshareef | murattal | `Mohammad_Rashad_Alshareef_mq198` | 478 | all surahs from full-surah audio (mp3quran) |
| Mohammed Al-Lohaidan | murattal | `Mohammed_Al_Lohaidan_mq107` | 292 | all surahs from full-surah audio (mp3quran) |
| Mohammed Al-Muhasny | murattal | `Mohammed_Al_Muhasny_mq108` | 84 | all surahs from full-surah audio (mp3quran) |
| Mustafa Al-Lahoni | murattal | `Mustafa_Al_Lahoni_mq126` | 72 | all surahs from full-surah audio (mp3quran) |
| Mustafa Raad Al-Azawy | murattal | `Mustafa_raad_Alazawy_mq127` | 118 | all surahs from full-surah audio (mp3quran) |
| Nasser Alosfor | murattal | `Nasser_Alosfor_mq248` | 530 | all surahs from full-surah audio (mp3quran) |
| Neamah Al-Hassan | murattal | `Neamah_Al_Hassan_mq88` | 288 | all surahs from full-surah audio (mp3quran) |
| Omar Al-Darweez | murattal | `Omar_Al_Darweez_mq260` | 578 | all surahs from full-surah audio (mp3quran) |
| Raad Al-Kurdi | murattal | `Raad_Al_Kurdi_mq221` | 173 | all surahs from full-surah audio (mp3quran) |
| Rami Aldeais | murattal | `Rami_Aldeais_mq230` | 362 | all surahs from full-surah audio (mp3quran) |
| Salah Alhashim | murattal | `Salah_Alhashim_mq44` | 376 | all surahs from full-surah audio (mp3quran) |
| Saleh Al-Habdan | murattal | `Saleh_Al_Habdan_mq42` | 411 | all surahs from full-surah audio (mp3quran) |
| Tawfeeq As-Sayegh | murattal | `Tawfeeq_As_Sayegh_mq17` | 139 | all surahs from full-surah audio (mp3quran) |
| Wadeea Al-Yamani | murattal | `Wadeea_Al_Yamani_mq219` | 265 | all surahs from full-surah audio (mp3quran) |
| Yahya Hawwa | murattal | `Yahya_Hawwa_mq96` | 419 | all surahs from full-surah audio (mp3quran) |
| Yasser Al-Qurashi | murattal | `Yasser_Al_Qurashi_mq93` | 155 | all surahs from full-surah audio (mp3quran) |
| Yousef Alshoaey | murattal | `Yousef_Alshoaey_mq97` | 343 | all surahs from full-surah audio (mp3quran) |
| Zaki Daghistani | murattal | `Zaki_Daghistani_mq33` | 306 | all surahs from full-surah audio (mp3quran) |

`reciters.csv` / `reciters.json` list the audio URL patterns for each reciter (`{SSS}` = 3-digit surah, `{AAA}` = 3-digit ayah). Many EveryAyah folders also have a faster mirror at `mirrors.quranicaudio.com/everyayah/`.

## How they were made

1. Audio is aligned to the Quran text with a CTC forced aligner ([ctc-forced-aligner](https://github.com/MahmoudAshraf97/ctc-forced-aligner), MMS-300m, romanized Arabic), one surah at a time.
2. Long words and silences inside an ayah are checked for **breath repeats** (reciter stops and restarts a few words back). The best split is chosen by comparing alignment scores, and repeated words get a second segment.
3. For surahs without per-ayah files, the full-surah file is aligned and the ayah boundaries are taken from the alignment (`"~s"`).

The scripts are in `tools/` (`ayah.py`; runs on a free GitHub Actions CPU runner, about 1 hour per reciter-chunk). You can make timings for any other reciter with the same tool.

**Accuracy check.** For 11 reciters (Alafasy, Abdul Basit, Husary, Minshawi, Shuraym, Shatri, Hani Rifai, Tablawi, Abdul Basit Mujawwad, Minshawi Mujawwad, Husary Muallim) an independent set of word timings exists ([quran-align](https://github.com/cpfair/quran-align)). We made our own timings for these reciters too and compared word starts (≈770,000 words). A small calibration learned from that comparison (word starts +50 ms; ayah-start and restart words trimmed to 0.8× the expected length) was applied to **all** reciters. Agreement after calibration (checked on reciters not used for tuning as well):

| | median difference | < 0.1 s | < 0.2 s | < 0.5 s |
|---|---|---|---|---|
| before calibration | 87 ms | 53.6 % | 69.6 % | 86.8 % |
| after calibration | 64 ms | 60.5 % | 73.9 % | 88.9 % |

Agreement is highest for steady murattal recitations (Shuraym 91 % within 0.2 s) and lowest for slow mujawwad recitations (about 50 %), where ayah starts follow long silences. Neither data set is ground truth; ours also marks breath repeats, which the other set does not. Mistakes are possible, especially in Warsh (the text used is Hafs) and mujawwad recitations. Corrections are welcome as issues or pull requests.

## License

- **Timing data** (`data/`, `reciters.*`, `sample/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — free to use, share and adapt, including commercially; please credit **"Quran Word Timings (github.com/muslimappuz/quran-word-timings)"**.
- **Code** (`tools/`): MIT.
- **Quran text** (`text/`): from [Tanzil.net](https://tanzil.net) (Simple-Enhanced, Hafs), used under the Tanzil license — copy verbatim and keep the link to tanzil.net.
- Audio belongs to its reciters and publishers (EveryAyah, QuranicAudio, mp3quran) and is not part of this repository.

---

### Türkçe
Bu depo, 98 kari için Kur'an'ın tamamında (114 sure) **kelime kelime zamanları** içerir: her kelimenin başlangıç ve bitişi (milisaniye). Kari nefes alıp geriden tekrar okursa tekrar edilen kelimelerin ikinci zamanı da vardır. Karaoke tarzı takip ve ezber uygulamaları için. Biçim yukarıda; lisans CC BY 4.0 (kaynak belirterek serbest).

### Oʻzbekcha
Bu omborda 98 qori uchun butun Qurʼon (114 sura) boʻyicha **soʻzma-soʻz vaqtlar** bor: har bir soʻzning boshlanishi va tugashi (millisekund). Qori nafas olib orqaroqdan qayta oʻqisa, takrorlangan soʻzlarning ikkinchi vaqti ham bor. Litsenziya CC BY 4.0.

### العربية
يحتوي هذا المستودع على **توقيتات كلمة بكلمة** للقرآن الكريم كاملاً (114 سورة) لـ 98 قارئًا: بداية ونهاية كل كلمة بالمللي ثانية، مع إعادة الكلمات عند توقف القارئ للنفس. مناسب لتظليل الكلمات أثناء التلاوة وتطبيقات الحفظ. الترخيص: CC BY 4.0.
