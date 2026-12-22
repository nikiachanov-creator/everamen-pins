# EverAmen pin kit

Generator: `python3 kit/pin.py photo|verse OUT.jpg ...` (see the docstring). Needs Pillow.
Finished pins go in `pins/` and are served from
`https://raw.githubusercontent.com/nikiachanov-creator/everamen-pins/main/pins/<file>`.
Commit as nikiachanov-creator <nikiachanov@gmail.com>; push with `git -c push.negotiate=true push`.

## Buffer
- Organization 6b044beb1ed92f11286d5df0, timezone Europe/Sofia, free plan: max 10 scheduled posts.
- Pinterest channel 6b044cf48541f09ecb76e5d2.
- Slots: Mon 13:34/20:38, Tue 13:34/20:07, Wed 13:34/14:37, Thu 13:34/20:41, Fri 13:34/16:50, Sat 13:34, Sun 13:34.
- To schedule a draft: edit_post with mode customScheduled, dueAt (+02:00) AND saveToDraft false.
- Pinterest needs metadata.pinterest {boardServiceId, title, url}; images by URL: assets [{image:{url:"<raw URL>", metadata:{altText}}}] (upload_asset needs extra Buffer permissions and fails).

## Boards (own boards only; group boards got ~0 impressions)
- Christian Christmas 1120200176005770988 (verse pins, nativity)
- Christmas Printables 460845043059611190 (printables)
- Personalized & Meaningful Gift Ideas 460845043059609779 (songs)
- Do NOT use group boards: 512988282494127971, 53410014269862652, 331929503725318005, 274860452196972724, 489836965659736643.

## Products (Etsy shop EverAmenOfficial)
- Personalized song (year-round: birthday, anniversary, wedding, Valentine's): https://www.etsy.com/listing/4612041324/personalized-song-gift-your-story-turned
- Personalized Christmas song (only until ~Dec 20): https://www.etsy.com/listing/4636137960/personalized-christmas-song-gift-custom
- The First Christmas nativity activity book (34 pages, ages 4–9): https://www.etsy.com/listing/4624146469/nativity-activity-book-for-kids
- 52 Bible verse cards for kids: https://www.etsy.com/listing/4629729000/bible-verse-cards-for-kids-52-scripture
- Bible ABC coloring pages (26 letters, ages 3–7): https://www.etsy.com/listing/4629758421/bible-abc-coloring-pages-for-kids
- He Is Risen Easter activity book (35 pages, 11 coloring pages; pin from mid-January): https://www.etsy.com/listing/4630043191/easter-activity-book-for-kids-he-is

## Amazon paperbacks (by Ever Amen, live; also good pin destinations)
- The First Christmas, Bible activity book (paperback): https://www.amazon.com/dp/B0HWXH92LZ
- My Christmas Activity Book (paperback, secular, ages 4–9): https://www.amazon.com/dp/B0HWGM8SVB
- He Is Risen! and My Bible ABC paperbacks: in KDP review, not live yet.

## Photos in kit/photos
nativity_* (The First Christmas book), cards_* (verse cards), abc_* (Bible ABC), easter_* (He Is Risen),
song_woman_headphones.jpg (song), verse_background.jpg (used by the verse template).
