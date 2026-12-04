# 絵の「そのまま貼る一覧」

**まだの絵：80 枚**（済んだ絵 433 枚は、いちばん下に名前だけ）。上から順に作る。**1つの枠が1枚**。

- 枠の中の文を全部コピーして、ChatGPT に貼る。「添付」に書いたファイルを一緒に送る（リポジトリの中の場所。スマホなら GitHub の画面から保存して添付）
- できた絵は「保存名」の名前で保存して、まとめて Claude に送る（Claude は、立ち絵の背景を抜いた後に `scripts/shrink_portraits.py` で縮め、差分は `scripts/portrait_parts.py` で作る）。切り抜き・縮小・台帳への記入・ゲームへのつなぎは Claude がする
- 気に入らない時は、同じ文でもう一度作るか、「ここを直して」と一言足して作り直してよい
- 元の決まりは `docs/ART.md`（絵柄の共通部分・頭の文）。この一覧は `python3 scripts/art_queue.py` で作り直せる（届いた絵は DONE に足すと、下の「済んだ絵」に移る）
- まだ一覧にない物：探索の地図を見回る2頭身のカイ（`docs/ART.md` の 5-8 の 4.。歩く二頭身のハルトがうまくいってから）。

## まだの絵

- [AS. 新しい2-1：地面の絵6枚と、町工場・銭湯・雪の路地の部品5枚（段階328）](#as-新しい2-1地面の絵6枚と町工場銭湯雪の路地の部品5枚段階328)：11 枚
- [AR. 新しい1-2：地面の絵6枚と、昭和の商店街の部品の箱3枚（段階306）](#ar-新しい1-2地面の絵6枚と昭和の商店街の部品の箱3枚段階306)：7 枚
- [AP. 地面も部品で組む試し：裏通りの部品の箱（段階291）](#ap-地面も部品で組む試し裏通りの部品の箱段階291)：26 枚
- [AE. 新しい1-1 の仕掛け・宝箱の小物と部屋の絵（段階270）](#ae-新しい1-1-の仕掛け宝箱の小物と部屋の絵段階270)：1 枚
- [AC. 脇役のまばたき・口パク（基本の1枚）](#ac-脇役のまばたき口パク基本の1枚)：13 枚
- [AD. 口を開けた顔の、口を閉じた絵（口パク用）](#ad-口を開けた顔の口を閉じた絵口パク用)：22 枚

### AS. 新しい2-1：地面の絵6枚と、町工場・銭湯・雪の路地の部品5枚（段階328）

新しい1-2 に続いて、部屋の作り方の型（`docs/design/explore.md` の 2-7）で作る2つ目の区画（`docs/milestones/M3_explore_feel.md` の 18.）。時代は昭和44年（1969年）の冬、雪の町工場の路地。1-2 で落ち着いた形と同じく、地面の絵には建物も屋根も描かず（平らな地面だけ）、建物はすべて部品で頼む（上側に正面を向いた建物、手前に背の高い建物の裏）。晩ごとに朝・昼すぎ・夜と時刻が変わるので、曇った雪の日のくせのない明るさで頼み、時刻の色はゲームで重ねる。添付の作りの下書きは `docs/sketches/a21_v1/<部屋>_plan.png`（全体の図は `plan.png`）。上から順に作る（2枚目からは、1枚目に届いた2-1 の絵も添付すると、そろいやすい）

#### 1. 地面の絵：路地の入口

- 添付：`docs/sketches/a21_v1/alley_plan.png（作りの下書き）`、`public/assets/maps/a12h_gate_ground.webp（1-2 の入口の地面の絵。建物を描かない書き方・角度の見本。夕日の色はまねない）`
- 保存名：`ground_a21_alley.png`
- メモ：下書きは位置の目安。建物・塀は部品で置く

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, machines, drums, poles and people on top of it later as separate pictures.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the streets, the open areas and the exits; do not copy its blocks, grid or colors.
Era and place: a small back street of family-run metal workshops (machi-koba) in a Japanese town in the winter of 1969, on a snowy day. Thin fresh snow on the ground; the trodden paths show dark wet earth and old asphalt through the snow. Soft, even, overcast daylight with gentle cool blue-grey shadows (the game adds the morning, afternoon and night colors later, so keep the light neutral).
Scene: the ground of a narrow snowy back street of small workshops.
- A street of packed snow and old asphalt (about 7 steps tall) runs HORIZONTALLY across the middle, entering through the LEFT edge and ending near the right edge.
- Above the street (about 5 steps tall): a plain strip of old concrete with a little snow where a row of workshops and small shops will stand, facing down toward the street. On the right of it, a passage (about 4 steps wide) goes straight up and leaves through the TOP edge.
- Below the street (about 3 steps tall): a plain strip of snow-covered earth where the backs of houses will stand.
- Keep everything flat and open: NO buildings, roofs, walls, fences, poles, wires, drums, machines, benches, bicycles, people or text. Where the plan shows buildings or walls, paint only plain flat ground (they are added later as separate pictures and will cover it).
Absolutely no letters anywhere.
```

#### 2. 地面の絵：銭湯の前

- 添付：`docs/sketches/a21_v1/sento_plan.png（作りの下書き）`、`public/assets/maps/a12h_gate_ground.webp（1-2 の入口の地面の絵。建物を描かない書き方・角度の見本。夕日の色はまねない）`
- 保存名：`ground_a21_sento.png`
- メモ：下書きは位置の目安。建物・塀は部品で置く

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, machines, drums, poles and people on top of it later as separate pictures.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the streets, the open areas and the exits; do not copy its blocks, grid or colors.
Era and place: a small back street of family-run metal workshops (machi-koba) in a Japanese town in the winter of 1969, on a snowy day. Thin fresh snow on the ground; the trodden paths show dark wet earth and old asphalt through the snow. Soft, even, overcast daylight with gentle cool blue-grey shadows (the game adds the morning, afternoon and night colors later, so keep the light neutral).
Scene: the ground of a small snowy square in front of an old public bathhouse.
- An open square of trodden snow over old concrete (about 8 steps tall) runs HORIZONTALLY across the middle and leaves through the LEFT edge and the RIGHT edge (each about 4 steps wide).
- Above the square: plain strips of old concrete where the bathhouse (left) and two workshops (right) will stand facing down; between them, a short road (about 4 steps wide) goes straight up and leaves through the TOP edge.
- Below the square: a plain strip where the backs of houses will stand; on the right, a passage (about 4 steps wide) goes straight down and leaves through the BOTTOM edge.
- Keep everything flat and open: NO buildings, roofs, walls, fences, poles, wires, drums, machines, benches, bicycles, people or text. Where the plan shows buildings or walls, paint only plain flat ground (they are added later as separate pictures and will cover it).
Absolutely no letters anywhere.
```

#### 3. 地面の絵：銭湯の裏

- 添付：`docs/sketches/a21_v1/bath_plan.png（作りの下書き）`、`public/assets/maps/a12h_gate_ground.webp（1-2 の入口の地面の絵。建物を描かない書き方・角度の見本。夕日の色はまねない）`
- 保存名：`ground_a21_bath.png`
- メモ：下書きは位置の目安。建物・塀は部品で置く

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, machines, drums, poles and people on top of it later as separate pictures.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the streets, the open areas and the exits; do not copy its blocks, grid or colors.
Era and place: a small back street of family-run metal workshops (machi-koba) in a Japanese town in the winter of 1969, on a snowy day. Thin fresh snow on the ground; the trodden paths show dark wet earth and old asphalt through the snow. Soft, even, overcast daylight with gentle cool blue-grey shadows (the game adds the morning, afternoon and night colors later, so keep the light neutral).
Scene: the ground behind the same old public bathhouse, a little darker than the square.
- A back alley of trodden snow and dark earth (about 8 steps tall) enters through the LEFT edge and runs to the right.
- Upper left: a strip of bare earth and coal dust where a boiler shed and a chimney will stand (the snow has melted there).
- A little right of the middle, a shallow FROZEN PUDDLE of thick grey-blue ice crosses the whole alley from top to bottom (about 2 steps wide).
- Beyond the ice on the right: the alley continues and turns down into a short dead end that ends a little above the bottom edge.
- Lower left: a tiny hidden corner of snow-covered weeds.
- Keep everything flat and open: NO buildings, roofs, walls, fences, poles, wires, drums, machines, benches, bicycles, people or text. Where the plan shows buildings or walls, paint only plain flat ground (they are added later as separate pictures and will cover it).
Absolutely no letters anywhere.
```

#### 4. 地面の絵：雪の資材置き場

- 添付：`docs/sketches/a21_v1/yard_plan.png（作りの下書き）`、`public/assets/maps/a12h_gate_ground.webp（1-2 の入口の地面の絵。建物を描かない書き方・角度の見本。夕日の色はまねない）`
- 保存名：`ground_a21_yard.png`
- メモ：下書きは位置の目安。建物・塀は部品で置く

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, machines, drums, poles and people on top of it later as separate pictures.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the streets, the open areas and the exits; do not copy its blocks, grid or colors.
Era and place: a small back street of family-run metal workshops (machi-koba) in a Japanese town in the winter of 1969, on a snowy day. Thin fresh snow on the ground; the trodden paths show dark wet earth and old asphalt through the snow. Soft, even, overcast daylight with gentle cool blue-grey shadows (the game adds the morning, afternoon and night colors later, so keep the light neutral).
Scene: the ground of a snowy open yard where a workshop keeps its steel materials.
- An open yard of trodden snow over gravel fills most of the picture; it leaves through the RIGHT edge (in the middle, about 4 steps wide).
- Where the plan shows steel bar stacks, paint slightly darker, flattened snow with a few rusty stains, so paths wind between them.
- Upper left: the far corner of the yard, a little quieter and whiter. Lower left: a tiny hidden corner.
- Keep everything flat and open: NO buildings, roofs, walls, fences, poles, wires, drums, machines, benches, bicycles, people or text. Where the plan shows buildings or walls, paint only plain flat ground (they are added later as separate pictures and will cover it).
Absolutely no letters anywhere.
```

#### 5. 地面の絵：工場の門（16×16の部屋）

- 添付：`docs/sketches/a21_v1/gate_plan.png（作りの下書き）`、`public/assets/maps/a12h_gate_ground.webp（1-2 の入口の地面の絵。建物を描かない書き方・角度の見本。夕日の色はまねない）`
- 保存名：`ground_a21_gate.png`
- メモ：下書きは位置の目安。建物・塀は部品で置く

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, machines, drums, poles and people on top of it later as separate pictures.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
The attached colored plan shows WHERE the areas are (a 16 by 16 grid). Follow it closely for the streets, the open areas and the exits; do not copy its blocks, grid or colors.
Era and place: a small back street of family-run metal workshops (machi-koba) in a Japanese town in the winter of 1969, on a snowy day. Thin fresh snow on the ground; the trodden paths show dark wet earth and old asphalt through the snow. Soft, even, overcast daylight with gentle cool blue-grey shadows (the game adds the morning, afternoon and night colors later, so keep the light neutral).
Scene: the ground of the approach to a small factory gate (a 16 by 16 grid, drawn to fill the square image).
- A road of trodden snow (about 6 steps wide) comes in through the BOTTOM edge, goes straight up through the middle and leaves through the TOP edge.
- Across the middle, a strip of old concrete where the factory gate will stand.
- Above it: a small courtyard of swept concrete with a little snow at the edges, the full width of the room.
- Keep everything flat and open: NO buildings, roofs, walls, fences, poles, wires, drums, machines, benches, bicycles, people or text. Where the plan shows buildings or walls, paint only plain flat ground (they are added later as separate pictures and will cover it).
Absolutely no letters anywhere.
```

#### 6. 地面の絵：工場の中

- 添付：`docs/sketches/a21_v1/factory_plan.png（作りの下書き）`、`public/assets/maps/a12h_gate_ground.webp（1-2 の入口の地面の絵。建物を描かない書き方・角度の見本。夕日の色はまねない）`
- 保存名：`ground_a21_factory.png`
- メモ：工場の中は夜だけなので、夜の明かりで頼む。壁・機械は部品で置く

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, machines, drums, poles and people on top of it later as separate pictures.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the streets, the open areas and the exits; do not copy its blocks, grid or colors.
Era and place: a small back street of family-run metal workshops (machi-koba) in a Japanese town in the winter of 1969, on a snowy day. Thin fresh snow on the ground; the trodden paths show dark wet earth and old asphalt through the snow. Soft, even, overcast daylight with gentle cool blue-grey shadows (the game adds the morning, afternoon and night colors later, so keep the light neutral).
Scene: the floor INSIDE a small old metal workshop on a winter night, seen from above with the roof and walls removed.
- Old wooden floorboards, worn and stained with machine oil, fill the room. A short passage (about 4 steps wide) at the bottom center leaves through the BOTTOM edge.
- Where the plan shows lathes and workbenches, paint darker, oilier floor; leave the paths between them clean.
Lighting: warm yellow light from bare bulbs above (the bulbs are added later), dim at the corners.
- Keep everything flat and open: NO buildings, roofs, walls, fences, poles, wires, drums, machines, benches, bicycles, people or text. Where the plan shows buildings or walls, paint only plain flat ground (they are added later as separate pictures and will cover it).
Absolutely no letters anywhere.
```

#### 7. 部品：正面向きの建物（八百屋・煙草屋・町工場・銭湯）

- 添付：`public/assets/sprites/parts/a12f_yaoya.webp（1-2 の正面向きの店の部品。絵柄・角度・大きさ・幅の見本）`、`public/assets/sprites/parts/a12f_tobacco.webp（同じく見本）`
- 保存名：`parts_a21_fronts.png`
- メモ：通りの上側に並べる。1-2 の正面向きの店と同じ形

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
Layout: a grid of 2 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
Era: Japan, winter of 1969. Soft, even, overcast daylight; thin snow on roofs and on top of outdoor objects.
- Row 1, column 1: a small vegetable shop: a low two-story wooden shop house, its front wide open toward the bottom of the image, wooden crates of winter vegetables (daikon, cabbages, mandarins) under a short eave, snow on the roof, about 5 steps wide.
- Row 1, column 2: a tiny tobacco shop: a narrow two-story wooden shop house with a small glass sales window at the front counter and a red public telephone on the counter, snow on the roof, about 3 steps wide.
- Row 1, column 3: a small metal workshop (machi-koba): a two-story wooden building with tin siding, wide sliding glass doors at the front with warm light inside, metal shavings at the doorstep, snow on the roof, about 5 steps wide.
- Row 2, column 1: another small metal workshop: a one-story building with a saw-tooth roof and a small chimney pipe, a wooden sliding door half open, a few steel bars leaning by the door, snow on the roof, about 5 steps wide.
- Row 2, column 2: an old wooden public bathhouse (sento) seen from the FRONT: a tall heavy tiled roof with a decorative gable, a plain-colored fabric curtain (noren, no letters) over the entrance, a small attendant window beside it, snow on the roof, about 8 steps wide.
- Row 2, column 3: the front of a small factory building behind a wall: tin siding, a row of small windows with warm light, a tall chimney pipe, snow on the roof, about 6 steps wide. Every building faces the bottom of the image (its front is the side we see), exactly like the attached shop parts. Match the attached shop parts exactly in scale, view and style, but with winter snow instead of summer sunset. No letters, numbers or logos anywhere.
```

#### 8. 部品：通りの手前の並び（家の裏。雪）

- 添付：`public/assets/sprites/parts/a12b_wood.webp（1-2 の手前の家の裏の部品。絵柄・角度・大きさ・高さの見本）`、`parts_a21_fronts.png（上で作った正面向きの建物）`
- 保存名：`parts_a21_backs.png`
- メモ：通りの下側（手前）に並べる。塀は資材置き場・銭湯の裏の端にも使う

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
Layout: a grid of 2 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
Era: Japan, winter of 1969. Soft, even, overcast daylight; thin snow on roofs and on top of outdoor objects.
- Row 1, column 1: a two-story old wooden house seen from BEHIND: dark weathered boards, a heavy black tiled roof with snow, a back door with a short eave, a laundry pole with a few frozen towels, about 5 steps wide.
- Row 1, column 2: a two-story house seen from BEHIND covered in corrugated tin, a tin roof with snow, a small back window, a water barrel, about 5 steps wide.
- Row 1, column 3: a one-story row house seen from BEHIND: a low tiled roof heavy with snow, a back window with a bamboo blind, a pile of firewood by the wall, about 5 steps wide.
- Row 2, column 1: a two-story workshop seen from BEHIND: tin walls, a small back door, a rusty stovepipe, snow on the roof, about 5 steps wide.
- Row 2, column 2: a low concrete block wall with snow on top and moss in the cracks, left to right, about 5 steps wide.
- Row 2, column 3: a corrugated tin fence with snow on top, left to right, about 5 steps wide. Every building is seen from BEHIND (its back faces the bottom of the image), so it can stand in front of a street, exactly like the attached part. Match the attached part exactly in scale, view and style, but in winter. No letters, numbers or logos anywhere.
```

#### 9. 部品の箱：銭湯の裏・資材置き場・工場の門

- 添付：`parts_a21_fronts.png（上で作った正面向きの建物。絵柄・大きさの見本）`
- 保存名：`parts_a21_yard.png`
- メモ：銭湯の裏のボイラー・資材置き場・工場の門・銭湯の前の長いす

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
Layout: a grid of 3 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
Era: Japan, winter of 1969. Soft, even, overcast daylight; thin snow on roofs and on top of outdoor objects.
- Row 1, column 1: the back of an old public bathhouse: a small wooden boiler shed with THREE small iron fire doors in a row at the bottom (all closed and dark), about 6 steps wide.
- Row 1, column 2: a tall brick chimney of a bathhouse with a little snow on top, about 1 step wide and very tall.
- Row 1, column 3: a pile of split firewood, free-standing, snow on top, about 2 steps wide.
- Row 2, column 1: two rusty steel oil drums standing side by side with snow on their lids, about 2 steps wide.
- Row 2, column 2: a long stack of steel bars and pipes on wooden blocks, snow on top, about 5 steps wide and 2 steps deep.
- Row 2, column 3: a smaller stack of steel plates and angle bars, snow on top, about 4 steps wide.
- Row 3, column 1: a small factory gate: two square brick gate posts with a low sliding iron grille gate pulled OPEN to one side, about 8 steps wide, high enough to walk through.
- Row 3, column 2: a long plain wooden bench with the snow brushed off its seat, about 3 steps wide.
- Row 3, column 3: a wooden material shed seen from the front: a plain board wall, a tin roof covered in snow, a closed sliding door, about 6 steps wide. Match the attached parts exactly in scale, view and style. No letters, numbers or logos anywhere.
```

#### 10. 部品の箱：工場の中

- 添付：`parts_a21_fronts.png（上で作った正面向きの建物。絵柄・大きさの見本）`
- 保存名：`parts_a21_factory.png`
- メモ：工場の中の機械・作業台・奥の壁。裸電球は人より上に描く

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
Layout: a grid of 3 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
Era: Japan, winter of 1969. Soft, even, overcast daylight; thin snow on roofs and on top of outdoor objects.
- Row 1, column 1: an old small metal lathe on a cast iron stand, painted dull green, oily, about 3 steps wide.
- Row 1, column 2: an old drill press on a stand, painted dull green, about 2 steps wide.
- Row 1, column 3: a BIG old lathe, long and heavy, painted dark green, with a wooden stool in front of it, about 6 steps wide (the main machine of the workshop).
- Row 2, column 1: a wooden workbench with a vise, small files and a magnifying loupe on it, about 2 steps wide and 2 steps deep.
- Row 2, column 2: a cast iron pot-bellied stove (daruma stove) with a kettle on top and a short chimney pipe, about 1 step wide.
- Row 2, column 3: a wooden shelf full of small boxes of gears and screws, about 3 steps wide.
- Row 3, column 1: a bare light bulb hanging from a cord with a tin shade, glowing warm yellow (drawn alone, the cord ends at the top of the cell).
- Row 3, column 2: a metal trash bin full of metal shavings, about 1 step wide.
- Row 3, column 3: the inside of a wooden workshop wall: plain boards with two small frosted windows showing snow outside, tools hanging on nails, about 8 steps wide (the back wall of the room). Match the attached parts exactly in scale, view and style. Indoors at night: no snow on these objects, warm bulb light. No letters, numbers or logos anywhere.
```

#### 11. 部品の箱：雪の路地の小物

- 添付：`parts_a21_fronts.png（上で作った正面向きの建物。絵柄・大きさの見本）`
- 保存名：`parts_a21_props.png`
- メモ：路地の小物

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.
Layout: a grid of 3 rows by 4 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
Era: Japan, winter of 1969. Soft, even, overcast daylight; thin snow on roofs and on top of outdoor objects.
- Row 1, column 1: an old wooden utility pole with wires and a small street lamp, snow on the crossbar, about 1 step wide and very tall.
- Row 1, column 2: a sturdy black delivery bicycle with a big rear carrier, snow on the seat, about 2 steps wide.
- Row 1, column 3: a red street-side mailbox (cylindrical, old style), snow on top, about 1 step wide.
- Row 1, column 4: a small wooden stool with an old vacuum-tube radio on it (wooden case, round dial), about 1 step wide.
- Row 2, column 1: a low wooden board fence, left to right, snow on top, about 4 steps wide.
- Row 2, column 2: a snow-covered small pine tree in a pot, about 1 step wide.
- Row 2, column 3: a tin bucket and a snow shovel leaning together, about 1 step wide.
- Row 2, column 4: a pile of shoveled snow, about 2 steps wide.
- Row 3, column 1: a small wooden cart with a few sacks under a straw mat, snow on top, about 2 steps wide.
- Row 3, column 2: a stack of empty wooden vegetable crates with snow on top, about 1 step wide.
- Row 3, column 3: a bare winter tree with snow on its branches, about 2 steps wide.
- Row 3, column 4: a snowman with a tin bucket hat and charcoal eyes, about 1 step wide (small, made by children). Match the attached parts exactly in scale, view and style. No letters, numbers or logos anywhere.
```

### AR. 新しい1-2：地面の絵6枚と、昭和の商店街の部品の箱3枚（段階306）

部屋の作り方の型（`docs/design/explore.md` の 2-7）で作る最初の新しい区画。地面の絵には地面と遠くの屋根・木だけを描き、店や看板など立つ物は部品の箱で頼む。時代は昭和63年（1988年）の夏の夕暮れ。添付は、その部屋の作りの下書き（`docs/sketches/a12_v1/<部屋>_plan.png`）と、届いた1-1 の入口の地面の絵（`ground3_fest2_gate.png`。絵柄・角度・光の見本）。上から順に作る（2枚目からは、1枚目に届いた1-2 の地面の絵も添付すると、そろいやすい）

#### 12. 地面の絵：商店街の中ほど（店も描き込む）

- 添付：`docs/sketches/a12_v1/middle_plan.png（作りの下書き）`、`ground_a12_gate_clean.png（届いた入口の絵。絵柄と店のそろえ方の見本）`
- 保存名：`ground_a12_middle.png`
- メモ：入口と同じく店を描き込む。通りの上にかかる物は描かない

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Map illustration for a top-down 2D RPG on mobile. Square 1:1 image (1024×1024). Match the attached map illustration exactly in art style, camera angle, scale and dusk lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion.
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Match the attached shopping street entrance exactly in shop style, scale, tiles and lighting; this is the same street, further in.
Scene: the middle of the same small old shopping street in the summer of 1988, at sunset.
- The same narrow tiled pedestrian street (about 7 steps wide) comes in through the BOTTOM edge and runs straight up. Near the top it ends at old stone steps (about 4 steps wide) that climb up between trees and leave through the TOP edge toward a hill.
- IMPORTANT: build the shops exactly like in the attached entrance picture. Every shop stands along the street and its open shop front faces the STREET (the shops on the left face right, the shops on the right face left), seen at an angle from above. Do NOT turn the shop fronts toward the bottom of the image.
- Both sides are one continuous row of small two-story shops built wall to wall, with no gaps between them except the two alleys below: a watch and clock shop with clocks in the window, an electronics shop with boxy CRT televisions, a tiny tobacco shop with a red public telephone on the left; the front of an old public bathhouse with a short curtain, a futon shop and a pharmacy on the right. Awnings and noren stick out over the street.
- Exactly ONE narrow dark alley (about 2 steps wide) on each side, a little above the middle, between two shops: one leads to the LEFT edge, one to the RIGHT edge.
- At the BOTTOM edge, the street has the same width as the top of the attached entrance picture (about 7 steps), with the shop rows continuing to the bottom edge on both sides, so the two pictures join seamlessly.
- Do NOT draw lantern strings, banner poles or anything hanging across the street (they are added later as separate pictures).
- Keep the middle of the street open and empty so characters can walk there: NO people, no bicycles, no carts, no benches or crates in the street itself.
Absolutely no letters, numbers or logos anywhere (shop signs and banners are plain colors or simple shapes).
```

#### 13. 地面の絵：銭湯の裏

- 添付：`docs/sketches/a12_v1/bath_plan.png（作りの下書き）`、`ground3_fest2_gate.png（届いた1-1 の入口の地面の絵。絵柄・角度・光の見本）`
- 保存名：`ground_a12_bath.png`
- メモ：下書きは位置の目安

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place the shops, signs, utility poles, bicycles and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale and dusk lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Era and place: a small old shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset. Warm orange sunset light with long soft shadows; old worn asphalt with patched cracks, manhole covers, painted white road lines faded, concrete gutters along the edges.
Scene: the quiet back of an old public bathhouse (sento), a little darker than the shopping street.
- Top: a narrow path (about 4 steps wide) leaves through the TOP edge in the center; on both sides, strips for the backs of buildings.
- Upper left: the back yard of the bathhouse, packed earth with scattered wood chips and ash, where firewood and a boiler will stand.
- Middle: a back alley of packed earth and old concrete that leaves through the RIGHT edge (a little above the middle, about 4 steps wide).
- Lower left: a tiny hidden corner of weeds and damp earth behind the yard, enclosed by walls (no visible way in from the alley).
- Lower middle: the alley narrows and ends in a quiet dead end with weeds.
- The rest of the edges: tiled roofs, an old concrete block wall and bushes.
Keep everything inside the walkable area open ground: absolutely NO shops, buildings standing inside the area, signs, utility poles, vending machines, bicycles, crates, people or text. Absolutely no letters or text anywhere.
```

#### 14. 地面の絵：倉庫の路地

- 添付：`docs/sketches/a12_v1/store_plan.png（作りの下書き）`、`ground3_fest2_gate.png（届いた1-1 の入口の地面の絵。絵柄・角度・光の見本）`
- 保存名：`ground_a12_store.png`
- メモ：下書きは位置の目安

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place the shops, signs, utility poles, bicycles and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale and dusk lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Era and place: a small old shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset. Warm orange sunset light with long soft shadows; old worn asphalt with patched cracks, manhole covers, painted white road lines faded, concrete gutters along the edges.
Scene: a narrow back alley behind the shops where a candy shop keeps its storehouse.
- Top: strips for the backs of houses and shops along the top, with dark roofs above them at the very top edge.
- Middle: an open space of packed earth and old concrete (about 8 steps tall) where crates are unloaded, with a darker patch of earth on the left where a small storehouse will stand. It leaves through the RIGHT edge (a little above the middle, about 4 steps wide).
- Below it: strips for the backs of buildings, and in the center a long narrow alley (about 4 steps wide) going straight down and leaving through the BOTTOM edge.
- The rest of the edges: tiled roofs and old fences.
Keep everything inside the walkable area open ground: absolutely NO shops, buildings standing inside the area, signs, utility poles, vending machines, bicycles, crates, people or text. Absolutely no letters or text anywhere.
```

#### 15. 地面の絵：横丁

- 添付：`docs/sketches/a12_v1/lane_plan.png（作りの下書き）`、`ground3_fest2_gate.png（届いた1-1 の入口の地面の絵。絵柄・角度・光の見本）`
- 保存名：`ground_a12_lane.png`
- メモ：下書きは位置の目安

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place the shops, signs, utility poles, bicycles and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale and dusk lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Era and place: a small old shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset. Warm orange sunset light with long soft shadows; old worn asphalt with patched cracks, manhole covers, painted white road lines faded, concrete gutters along the edges.
Scene: a narrow side street off the shopping street, where a bicycle shop is.
- Top left: a strip of sidewalk where a row of small shops will stand facing down, dark roofs behind them at the top edge.
- Middle: a narrow street of old asphalt (about 6 steps tall) that leaves through the LEFT edge (a little above the middle, about 4 steps wide) and ends at the right.
- Lower middle: a short dead-end of packed earth going down.
- Far right: behind an old wooden fence with ONE missing board, a tiny hidden corner of weeds at the right edge (reached only through the gap in the fence).
- The rest of the edges: tiled roofs, fences and potted plants.
Keep everything inside the walkable area open ground: absolutely NO shops, buildings standing inside the area, signs, utility poles, vending machines, bicycles, crates, people or text. Absolutely no letters or text anywhere.
```

#### 16. 地面の絵：坂の上

- 添付：`docs/sketches/a12_v1/hill_plan.png（作りの下書き）`、`ground3_fest2_gate.png（届いた1-1 の入口の地面の絵。絵柄・角度・光の見本）`
- 保存名：`ground_a12_hill.png`
- メモ：下書きは位置の目安

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place the shops, signs, utility poles, bicycles and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale and dusk lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Era and place: a small old shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset. Warm orange sunset light with long soft shadows; old worn asphalt with patched cracks, manhole covers, painted white road lines faded, concrete gutters along the edges.
Scene: the top of a hill above the town, the place where the town can be seen at sunset.
- From the BOTTOM edge in the center, old stone steps (about 4 steps wide) climb straight up through bushes.
- At the top: a small open lookout of packed earth and a patch of old stone paving in the center, surrounded by a low hedge and bushes; beyond the hedge along the top edge, the distant rooftops of the town glow in the orange sunset.
- The rest of the edges: dense bushes and trees.
Keep everything inside the walkable area open ground: absolutely NO shops, buildings standing inside the area, signs, utility poles, vending machines, bicycles, crates, people or text. Absolutely no letters or text anywhere.
```

#### 17. 部品の箱2：店の裏・横丁の店・端と角

- 添付：`ground_a12_gate.png（届いた1-2 の入口の絵。門の見本・絵柄）`、`parts_stalls_front.png（届いた1-1 の屋台の表。大きさの見本）`
- 保存名：`parts_a12_backs.png`
- メモ：路地の部屋の店の裏・端と角

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 3 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: the back of a small shop seen from behind: a tiled roof, a back door, an air conditioner outdoor unit, a few crates, about 3 steps wide.
- Row 1, column 2: the back of another small shop: a tin roof, a back window, a gas meter, potted plants, about 3 steps wide.
- Row 1, column 3: the back of a small shop with a laundry pole and a bicycle leaning on the wall, about 3 steps wide.
- Row 2, column 1: a small bicycle shop seen from the FRONT (facing the bottom of the image): a few old bicycles lined up in front, tools and tires hanging inside, about 3 steps wide, for a side street.
- Row 2, column 2: a small old house seen from the FRONT with a sliding door and potted plants, about 3 steps wide, for a side street.
- Row 2, column 3: the END of a row of shops along a street that runs from the bottom to the top of the image: a plain end wall with a drainpipe facing the bottom of the image, about 4 steps deep and 1 step long, so a row of shops does not end abruptly.
- Row 3, column 1: only the dark tiled roofs of a row of shops seen from above (no walls), about 6 steps wide, for the edges of the map.
- Row 3, column 2: an old concrete block wall corner with moss (L shape), about 2 by 2 steps.
- Row 3, column 3: an old wooden board fence, left to right, about 4 steps wide, with ONE board missing leaving a narrow gap. Match the attached shopping street picture exactly in scale, view and style. Showa era (1988). No letters or numbers anywhere.
```

#### 18. 部品の箱3：商店街の小物

- 添付：`ground_a12_gate.png（届いた1-2 の入口の絵。門の見本・絵柄）`、`parts_stalls_front.png（届いた1-1 の屋台の表。大きさの見本）`
- 保存名：`parts_a12_props.png`

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 3 rows by 4 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: an old concrete utility pole with wires and a small street lamp, about 1 step wide and very tall.
- Row 1, column 2: the arch-shaped arcade gate exactly like the one in the attached shopping street picture: two square wooden posts with round lamps on top and a glowing arch across them (no letters), about 7 steps wide, the arch high enough to walk under.
- Row 1, column 3: an old drink vending machine (1988 style, no letters or logos), about 1 step wide.
- Row 1, column 4: a red street-side mailbox (cylindrical, old style), about 1 step wide.
- Row 2, column 1: a long red wooden bench (engawa-style) for in front of a candy shop, about 2 steps wide.
- Row 2, column 2: an old bicycle with a rear carrier (a sturdy black bicycle), about 2 steps wide.
- Row 2, column 3: a stack of wooden crates of ramune bottles, about 1 step wide.
- Row 2, column 4: a small wooden storehouse with a tin roof and a sliding door, about 3 steps wide.
- Row 3, column 1: the back of a public bathhouse: a tall brick chimney and a small boiler shed, about 3 steps wide.
- Row 3, column 2: a pile of firewood stacked against a wall, about 2 steps wide.
- Row 3, column 3: a low trimmed hedge with a short wooden railing for a hilltop lookout, about 4 steps wide.
- Row 3, column 4: a few potted plants and morning glories on a bamboo trellis, about 2 steps wide. Match the attached shopping street picture exactly in scale, view and style. Showa era (1988). No letters, numbers or logos anywhere.
```

### AP. 地面も部品で組む試し：裏通りの部品の箱（段階291）

地面の一枚絵を使わず、部品だけで裏通りを組む試し。今ある縁の部品（家・家の角・石垣・柵・茂み・木）に足りない物を3枚で頼む。添付は、届いた裏通りの地面の絵（`ground3_fest2_lane.png`。絵柄と光をそろえる見本）と、前の部品の絵（`parts_backyard1.png`。大きさの見本）。白い背景のままでよい

#### 19. 地面の絵：商店街の入口（横の通り）

- 添付：`docs/sketches/a12_v1/gate_plan.png（作りの下書き。横の通り）`、`ground3_fest2_gate.png（1-1 の入口の地面の絵。絵柄・角度・光の見本）`
- 保存名：`ground_a12h_gate.png`
- メモ：店は正面を向いた部品（parts_a12_shops_front.png の8軒）を通りの上側に並べる

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the shop buildings, lamps, banners and people on top of it later as separate pictures. Match the attached map illustration exactly in art style, camera angle, scale and sunset lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the street, the alley and the exits; do not copy its blocks, grid or colors.
Scene: the ground of a narrow shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset.
- A narrow pedestrian street of colorful interlocking tiles (about 6 steps tall) runs HORIZONTALLY across the middle of the image, from the LEFT edge to the RIGHT edge.
- Above the street (about 6 steps tall, from near the top): a plain strip of old concrete and pavement where a row of shops will stand, their fronts facing down toward the street. Behind it, only dark rooftops along the very top edge.
- Below the street (about 3 steps tall): a strip of old concrete where the backs of shops will stand. In it, a little left of the center, a narrow back alley (about 2 steps wide) goes straight down and leaves through the BOTTOM edge.
- The rest of the bottom part: dark rooftops of houses seen from above, a few trees.
- Keep everything flat and open: NO buildings, walls, awnings, lamps, poles, wires, vending machines, bicycles, people or text.
Absolutely no letters anywhere.
```

#### 20. 地面の絵：商店街の中ほど（横の通り）

- 添付：`docs/sketches/a12_v1/middle_plan.png（作りの下書き。横の通り）`、`ground_a12h_gate.png（上で作った入口の地面。そろえる見本）`
- 保存名：`ground_a12h_middle.png`
- メモ：入口の地面を見本に

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the shop buildings, lamps, banners and people on top of it later as separate pictures. Match the attached map illustration exactly in art style, camera angle, scale and sunset lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the street, the alley and the exits; do not copy its blocks, grid or colors.
Scene: the ground of the same shopping street, further along. Match the attached entrance ground exactly; the street continues from it.
- The same narrow tiled street (about 6 steps tall) runs HORIZONTALLY across the middle, from the LEFT edge to the RIGHT edge.
- Above the street: the same plain strip for a row of shops, with ONE gap in the center (about 4 steps wide) where old stone steps climb straight up between trees and leave through the TOP edge toward a hill.
- Below the street: the strip for the backs of shops, with a narrow back alley (about 2 steps wide) a little left of the center going straight down through the BOTTOM edge.
- The rest of the edges: dark rooftops and a few trees.
- Keep everything flat and open: NO buildings, walls, awnings, lamps, poles, wires, people or text.
Absolutely no letters anywhere.
```

#### 21. 地面の絵：商店街の入口（上からの視点で作り直し）

- 添付：`docs/sketches/a12_v1/gate_plan.png（作りの下書き）`、`ground_a12_gate_clean.png（届いた入口の絵。絵柄と店の見本。角度はまねない）`
- 保存名：`ground_a12_gate_top.png`
- メモ：開発者：もっと上からの視点で（70度ほど）。門・提灯・のぼりは部品で上に重ねる

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Map illustration for a top-down 2D RPG on mobile. Square 1:1 image (1024×1024). Match the attached picture exactly in art style, colors, shop design and sunset lighting, but use a HIGHER camera.
Camera: a steep top-down view, looking down at about 70 degrees (much higher than the attached picture). We see the roofs mostly from above, and the shop fronts facing the street only as narrow strips along the street. Vertical edges stay vertical, no wide-angle distortion, no perspective toward a vanishing point: the street keeps the same width from bottom to top.
The attached colored plan is a guide for WHERE the areas are (a 24 by 24 grid). Follow it closely for the street, the alleys and the exits; paint a natural, believable place, do not copy its blocks, grid or colors.
Scene: the entrance of a small, lively old shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset.
- One straight narrow pedestrian shopping street (about 7 steps wide), paved with old colored tiles, runs straight up from the lower part of the image and leaves through the TOP edge. No cars, no road markings, no curbs.
- Both sides are one continuous row of small two-story shops built wall to wall, their open fronts facing the street: vegetable shop, fish shop, candy shop on the left; rice shop, bookshop, hardware store on the right. Colorful awnings, noren and goods along the shop fronts.
- On the left, a little above the middle, ONE narrow alley (about 2 steps wide) between two shops runs straight from the street to the LEFT edge, clearly visible from above.
- At the bottom of the shopping street, a small open space with a few planters, and a road (about 6 steps wide) leaving through the BOTTOM edge.
- Do NOT draw an arcade gate, lantern strings, banner poles or anything hanging across the street (they are added later as separate pictures).
- Keep the street open and empty: NO people, bicycles, carts, benches or crates in the street.
Absolutely no letters, numbers or logos anywhere.
```

#### 22. 地面の絵：商店街の中ほど（上からの視点で作り直し）

- 添付：`docs/sketches/a12_v1/middle_plan.png（作りの下書き）`、`ground_a12_gate_top.png（上で作った入口の絵。角度と絵柄の見本）`
- 保存名：`ground_a12_middle_top.png`
- メモ：入口の上からの版を見本に

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Map illustration for a top-down 2D RPG on mobile. Square 1:1 image (1024×1024). Match the attached picture exactly in art style, colors, shop design and sunset lighting, but use a HIGHER camera.
Camera: a steep top-down view, looking down at about 70 degrees (exactly the same camera as the attached picture). We see the roofs mostly from above, and the shop fronts facing the street only as narrow strips along the street. Vertical edges stay vertical, no wide-angle distortion, no perspective toward a vanishing point: the street keeps the same width from bottom to top.
The attached colored plan is a guide for WHERE the areas are (a 24 by 24 grid). Follow it closely for the street, the alleys and the exits; paint a natural, believable place, do not copy its blocks, grid or colors.
Scene: the middle of the same shopping street, further in. Match the attached entrance picture exactly; this is the same street.
- The same straight narrow tiled street (about 7 steps wide) comes in through the BOTTOM edge (same width as the top of the attached entrance) and runs straight up. Near the top it ends at old stone steps (about 4 steps wide) that climb between trees and leave through the TOP edge toward a hill.
- Both sides are one continuous row of small two-story shops wall to wall, fronts facing the street: a watch and clock shop, an electronics shop with boxy CRT televisions, a tiny tobacco shop with a red public telephone on the left; the front of an old public bathhouse with a short curtain, a futon shop and a pharmacy on the right.
- A little above the middle, ONE narrow alley (about 2 steps wide) on each side, between two shops, runs straight from the street to the LEFT edge and to the RIGHT edge, clearly visible from above.
- Do NOT draw lantern strings, banner poles or anything hanging across the street.
- Keep the street open and empty: NO people, bicycles, carts, benches or crates in the street.
Absolutely no letters, numbers or logos anywhere.
```

#### 23. 部品：商店街の店の並び（3軒続き・左側）

- 添付：`docs/sketches/a12_v1/rough_by_dev.png（開発者のラフ絵。目指す雰囲気）`、`docs/sketches/a12_v1/street_narrow.png（並べ方の試し。細い通りの左右に店が連なる形）`、`ground3_fest2_gate.png（1-1 の入口の地面の絵。絵柄と光の見本）`
- 保存名：`parts_a12_rows.png`
- メモ：店を1軒ずつではなく、3軒続きの並びで頼む（屋根の線と光がそろい、すき間のない並びになる）。通りの右側は左右を返す

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of 2 separate map parts for a top-down 2D RPG on mobile, on a plain pure white background, side by side, each part complete and uncropped with white space around it. No ground, no street, no people.
Each part is a ROW OF THREE small shops built wall to wall, standing along the LEFT side of a narrow shopping street that runs from the bottom to the top of the image. The row is tall and narrow: about 5 steps wide (left to right) and about 12 steps long (top to bottom), the three shops stacked from top to bottom sharing walls, with one continuous roofline, no gaps between them.
Camera: a steep top-down view, about 70 degrees, with NO perspective (every shop at the same angle and scale). Match the attached 1-1 map picture in anime art style, cel shading and warm sunset lighting.
Orientation (very important): the shop FRONTS are on the RIGHT edge of the row, facing the street: along the right edge, colorful awnings stick out to the right, goods stands (fruit, vegetables, flowers, candy, books) stand in front, projecting vertical banners and signboards (blank, no letters), a lamp. The LEFT part of the row is only rooftops seen from above (old metal or tile roofs, a few air conditioners, TV antennas, a water tank). Do NOT show a front wall facing the bottom of the image; only the bottom shop of the row may show a short side wall at the very bottom.
Late Showa era (1988), the look of the attached rough picture: two-story mortar and wooden shops, cozy and crowded.
- Part 1 (left): a vegetable shop, a fish shop and a candy shop with a capsule toy machine.
- Part 2 (right): a watch and clock shop, an electronics shop with boxy CRT televisions, and a barber shop with a barber pole.
Absolutely no letters, numbers or logos anywhere.
```

#### 24. 部品：通りの手前の並び（店の裏側。背の高い建物）

- 添付：`docs/sketches/a12_v1/gate_h_kit3.png（入口に並べた写し。通りの広さと置き場所の見本）`、`parts_a12_shops_front.png（届いた正面向きの店。絵柄・角度・大きさの見本）`
- 保存名：`parts_a12_backs_tall.png`
- メモ：通りの手前の並び。手前（下）に向いた裏の壁と屋根が見える。家の部品（a12a_h*）は低すぎて広い通りに合わなかった

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 2 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: a three-story mortar shop building seen from BEHIND: its back wall faces the viewer with small windows, a back door, an air conditioner outdoor unit, a gas meter and pipes; along the top edge of its roof, the edge of a colorful awning and the top of a blank signboard of its shop front (which faces away, toward the street behind it) just peek out.
- Row 1, column 2: a two-story wooden shop house seen from BEHIND: tiled roof, a back door with a laundry pole and hanging clothes, potted plants and a bicycle against the wall; a blank signboard peeks over the far edge of the roof.
- Row 1, column 3: a three-story concrete building seen from BEHIND with a flat roof, a rooftop water tank and a TV antenna, a rusty outside staircase on its back wall, small lit windows.
- Row 2, column 1: a two-story mortar shop house seen from BEHIND: tin roof, stacked beer crates and empty bottles by the back door, a small lit window, drainpipes.
- Row 2, column 2: a three-story narrow building seen from BEHIND with a small balcony full of potted plants on the third floor, an air conditioner unit and laundry.
- Row 2, column 3: a two-story old wooden house seen from BEHIND with a tiled roof, a small tiled eave over the back door, a wooden fence and a persimmon tree branch. These buildings stand on the near (bottom) side of a wide shopping street that runs left to right ABOVE them, so the viewer sees their ROOFS and their BACK walls (facing the bottom of the image); their shop fronts face away, toward the street.
Every building has the same footprint: about 5 steps wide and 3 steps deep, and they are TALL: including the roof, each building is about 7 steps tall in the picture (about 1.4 times taller than wide), clearly taller than the shops in the attached shop sheet, so a row of them closes the bottom side of the wide street. They can be lined up left to right wall to wall.
Match the attached shop sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), sunset lighting and scale. Late Showa era (1988). No people, no ground. Absolutely no letters, numbers or logos anywhere.
```

#### 25. 部品の箱：昭和の商店街の電灯と小物（すずらん灯・ポスト・自販機など）

- 添付：`docs/sketches/a12_v1/game_gate_a.png（ゲームの画面。通りの広さと置き場所の見本）`、`parts_a12_shops_front.png（届いた正面向きの店。絵柄・角度・大きさの見本）`
- 保存名：`parts_a12_street_props.png`
- メモ：開発者：商店街らしい電灯や小物がない・提灯も違う → すずらん灯と昭和の商店街の小物、通りの上には提灯でなく三角の旗と夏の飾りを張る

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 4 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: a "suzuran" street lamp of a Japanese shopping street: a tall slim dark green iron post (about 4 steps tall) whose top splits into curved arms like a lily of the valley, holding five bell-shaped white glass globes that glow warmly; a small blank cloth banner (plain red and white, no letters) hangs from a bracket halfway up the post.
- Row 1, column 2: the same suzuran street lamp, with a hanging basket of summer flowers instead of the banner.
- Row 1, column 3: a red cylindrical Japanese post box on a short post, with a round top, about 1 step wide.
- Row 2, column 1: a pink public telephone on a small wooden stand with a tiny roof, the kind placed in front of a tobacco shop, about 1 step wide.
- Row 2, column 2: a boxy drink vending machine of the late 1980s, glowing from inside, with rows of small cans behind its glass, about 1.5 steps wide (blank, no letters or logos).
- Row 2, column 3: a blank wooden A-frame stand signboard and a small bench with a standing ashtray beside it.
- Row 3, column 1: a cluster of potted plants and morning glories in pots, with a watering can, the kind shopkeepers set out in front of their shop, about 2 steps wide.
- Row 3, column 2: three bicycles of the 1980s (a lady's bicycle with a front basket, a delivery bicycle with a big rear rack, a child's bicycle) parked side by side on their kickstands, about 3 steps wide.
- Row 3, column 3: stacked wooden and plastic crates of soda bottles and a small cooler box with ice, about 2 steps wide.
- Row 4, column 1: a small shaved-ice flag on a short pole (white cloth with blue waves and a red stripe, no letters) next to a wind chime stand with glass wind chimes, about 1 step wide.
- Row 4, column 2: a long string of small colorful triangular pennant flags hanging across a street, sagging gently, about 12 steps long, thin and airy (it will hang above people). Let it fill the whole cell width.
- Row 4, column 3: a long string of paper summer decorations: small colorful paper streamers and paper balls hanging from a rope across a street, sagging gently, about 12 steps long, thin and airy. Let it fill the whole cell width. These are the street lamps and small things of a lively Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era). The game places them along a wide street that runs left to right, in front of the attached shops, so the viewer sees each object from the front and a little from above, exactly like the attached shops.
Keep every object the right size against the attached shops: a person is about 1 step wide and 2 steps tall, a street lamp is clearly taller than a person but lower than the shop roofs.
Match the attached shop sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), warm sunset lighting and scale. Clean, crisp outlines including thin poles and strings. No people, no ground. Absolutely no letters, numbers or logos anywhere.
```

#### 26. 部品の箱：店先から通りにはみ出す物（八百屋の台・魚屋のトロ箱・ワゴンなど）

- 添付：`docs/sketches/a12_v1/game_gate_narrow.png（ゲームの画面。通りの広さと店の見本）`、`parts_a12_street_props.png（届いた商店街の小物。絵柄・角度・大きさの見本）`
- 保存名：`parts_a12_spill.png`
- メモ：開発者：道の真ん中が空きすぎ → 通りを狭めた次に、店先から道にはみ出す物で埋める（砂嵐から隠れる陰にもなる）

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 3 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: a greengrocer's low wooden stepped display stand set out in the street, with baskets and cardboard trays of tomatoes, cucumbers, eggplants, watermelons, corn and peaches, about 3 steps wide and 1.5 steps deep.
- Row 1, column 2: a fishmonger's low stand in the street with white styrofoam boxes full of crushed ice, whole fish, squid and shellfish, and a small rubber hose on the ground, about 3 steps wide.
- Row 1, column 3: a metal wire bargain wagon on small wheels full of folded towels, straw hats and rubber sandals, with a blank handwritten-style price card (no letters), about 2 steps wide.
- Row 2, column 1: a low wooden bench platform (engi) in front of a candy shop with a red cloth on it, a few glass jars of candy and a small tray of cheap sweets on top, about 3 steps wide.
- Row 2, column 2: a large wooden two-wheeled hand cart (rear cart) loaded with rice sacks and a few cases of drinks, its handle resting on the ground, about 3 steps wide.
- Row 2, column 3: a white chest-type ice cream freezer with a sliding glass lid, the kind in front of a candy shop in summer, about 1.5 steps wide (blank, no letters or logos).
- Row 3, column 1: a hardware store's display of household goods set out in the street: stacked metal washbasins and buckets, brooms and bamboo rakes leaning on a wooden rack, about 2 steps wide.
- Row 3, column 2: a wire rack of magazines and comic books in front of a bookshop, the covers colorful but blank (no letters), about 1.5 steps wide.
- Row 3, column 3: a florist's display of tin buckets full of summer flowers (sunflowers, gladiolus, chrysanthemums) on low wooden steps, about 2 steps wide. These are the goods and stands that the shops of a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era) set out into the street in front of them, so the street feels busy and lived-in. The game places them one or two steps in front of the attached shops, in a wide street that runs left to right, so the viewer sees each object from the front and a little from above, exactly like the attached small objects.
Keep every object the right size against the attached small objects: a person is about 1 step wide and 2 steps tall; these stands are low (about waist height), wide and solid enough to hide behind.
Match the attached small-objects sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), warm sunset lighting and scale. Clean, crisp outlines. No people, no ground. Absolutely no letters, numbers or logos anywhere.
```

#### 27. 通行人の二頭身：昭和の商店街の夕方（1-2）

- 添付：`talkers_chibi.png（写しの人の二頭身。絵柄・頭身・線の太さの見本）`、`crowd_chibi.png（1-1 の通行人の一覧。並べ方と大きさの見本）`
- 保存名：`crowd_a12_chibi.png`
- メモ：開発者：道の真ん中が空きすぎ → 狭める・店先の物の次に、行き交う人で埋める。1-1 の通行人と同じ並べ方（3行4列）。昭和63年の夏の普段着（縁日の浴衣は入れない）

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of chibi townspeople for a top-down 2D RPG on mobile. Match the attached chibi sheets EXACTLY in art style, two-heads-tall proportions, outline thickness and the size of the character in each cell.
Layout: a grid of 3 rows by 4 columns on a plain pure white background, every cell exactly the same size (square), one character in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. No ground, no shadow, no text, no grid lines.
Shoppers and townspeople in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era). Everyday summer clothes of the late 1980s, no festival clothes, no yukata. Mix of front views, side views and back views, as if seen walking along the shopping street:
- Row 1: a housewife in an apron carrying a bamboo shopping basket with a leek sticking out (side view, walking left); a salaryman in a short-sleeved white shirt and loose tie with a briefcase and his jacket over his arm (side view, walking right); an old woman with a cloth bag and a small parasol (front view); two elementary school boys in tank tops and shorts with an insect net and a bug cage (back view).
- Row 2: a man pushing a bicycle with a shopping bag hanging from the handlebar (side view, walking right); a high school girl in a summer sailor uniform with a school bag (side view, walking left); a fishmonger in a rubber apron and a twisted headband, calling out with one hand raised (front view); an old man in an undershirt and loose cotton trousers fanning himself with a round paper fan (front view).
- Row 3: a mother holding a small child's hand, the child holding an ice candy bar (side view, walking left); a young man with big headphones of a portable cassette player around his neck (back view); a girl in a sundress and straw hat eating an ice cream cone (front view); an elderly couple walking slowly side by side, the man holding a cane (side view, walking right).
Soft cel shading, clear dark outline so each character reads at a very small size. Absolutely no letters, numbers or logos anywhere.
```

#### 28. 地面の絵：商店街の中ほど（入口の地面を直す）

- 添付：`ground_a12h_gate2.png（開発者が作った、屋根のない入口の地面。これを直してもらう）`
- 保存名：`ground_a12h_middle2.png`
- メモ：（2026-11-30 やめた：石段だけ木が生えて雰囲気が違った。地面は入口の絵をそのまま使い、石段は部品 parts_a12_stairs.png で）

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Edit the attached ground illustration (the ground of a Japanese shopping street seen from a three-quarter top-down view, at sunset). Keep EVERYTHING exactly the same: the same size, camera angle, colors, light, the wide tiled street running left to right, the plain concrete strips above and below it, the narrow back alley going down through the bottom edge, and the same flat, empty look with no buildings.
Change only ONE thing:
- In the plain concrete strip ABOVE the street (the top part of the image), in the middle (a little right of the center, about 4 steps wide, the same width as the back alley at the bottom), add old worn stone steps that start at the upper edge of the street and climb straight up and leave through the TOP edge of the image, toward a hill. On both sides of the steps, a low old stone retaining wall with moss, and a few small bushes and the lower trunks of trees at the very top. The steps are seen from the same three-quarter view: we see the top of each step and its front face.
Everything else stays flat and empty: NO buildings, shops, awnings, lamps, poles, wires, people or text. Absolutely no letters anywhere.
```

#### 29. 部品：店と店の間を上る路地の階段（中ほどから坂の上へ）

- 添付：`docs/sketches/a12_v1/game_gate_crowd.png（ゲームの画面。通りと店の見本）`、`parts_a12_shops_front.png（届いた正面向きの店。絵柄・角度・大きさの見本）`
- 保存名：`parts_a12_stairs.png`
- メモ：中ほどの上の店の並びのすき間（4マス）にはめる。2つ目は3晩目まで閉じておく時の絵

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 1 rows by 2 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: a narrow stairway alley that climbs up between two shop buildings of a Japanese shopping street: old concrete steps about 4 steps wide, starting at the bottom edge of the object and climbing straight up away from the viewer, with an iron pipe handrail along the middle. On both sides, the plain side walls of two-story mortar buildings with drainpipes, a small frosted window, an air conditioner unit and a gas meter. At the top of the stairs, the steps turn out of sight; a utility pole with wires and the warm sunset sky glow above. About 4 steps wide and about 6 steps tall in the picture, with the bottom edge flat so it sits right on the street.
- Row 1, column 2: the same stairway alley, closed at the bottom by a temporary barrier: a low wooden sawhorse barricade with red and white stripes and a coil of rope across the first step (no letters). This stairway sits in a 4-step-wide gap between the shops of the attached street, so the shops stand right next to its left and right edges. It must look like part of the same ordinary town street in 1988 (late Showa era): concrete, mortar and iron, NO trees, NO bushes, NO stone retaining walls, NO shrine.
Match the attached shop sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom: we see the top of each step and its front face), warm sunset lighting and scale. No people, no ground around it. Absolutely no letters, numbers or logos anywhere.
```

#### 30. 地面の絵：商店街の中ほどの石段を描き直す

- 添付：`ground_a12h_middle_now.png（今の中ほどの地面。石段は段を細かくして継ぎ足した仮の絵。位置・幅・段の大きさの見本）`
- 保存名：`ground_a12h_middle5.png`
- メモ：届いた絵の石段の所だけを切り取って貼る（scripts/a12_middle_steps.py の代わり）。ほかの所が少し変わっていてもかまわない

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Edit the attached ground illustration (the ground of a Japanese shopping street at sunset, seen from a three-quarter top-down view). Keep EVERYTHING outside the stone stairway exactly the same.
Redraw ONLY the stone stairway at the top center (between the plain concrete areas, above the tiled street): it is currently made of two copies pasted one above the other, so it looks patched. Repaint it as ONE continuous, natural stairway:
- Exactly the same position, the same width and the same height on the image as now, from the upper edge of the street up to the top edge of the image.
- About 16 low, narrow stone steps of the same small size as now (each step much smaller than a person: a person is about 2 steps of the street grid tall, one stair step is about one seventh of a person), evenly spaced from bottom to top, with no landing and no break in the middle.
- On both sides, one straight, continuous low stone side wall (the same old stones as now), running parallel from bottom to top without any jog.
- The same sunset light and soft shadows as the rest of the image. Moss only in small amounts in the cracks. NO trees, NO bushes, NO leaves.
No people, no text. Absolutely no letters anywhere.
```

#### 31. 地面の絵：銭湯の裏（入口の下）

- 添付：`docs/sketches/a12_v1/bath_h_plan.png（作りの下書き）`、`ground_a12h_gate2.png（入口の地面。絵柄・角度・光の見本）`
- 保存名：`ground_a12h_bath.png`
- メモ：銭湯の煙突・ボイラー・薪・店の裏は部品で置く。上の脇道は入口の下の脇道（9〜13列）、右は倉庫の路地へ

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, chimneys, stands, lamps and people on top of it later as separate pictures. It is another place of the same town as the attached ground illustration of a shopping street (1988, sunset): match it EXACTLY in art style, camera angle, scale, colors and warm sunset lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the walkable ground, the exits and the strips where buildings will stand; do not copy its blocks, grid or colors.
Scene: the quiet back side of the shopping street, behind the shops, where an old public bathhouse (sento) stands. A little darker and calmer than the shopping street.
- Top (about 5 steps tall): a plain strip of old concrete where the backs of the shop buildings will stand, with a narrow alley of worn asphalt (about 5 steps wide) coming down from the TOP edge, a little left of the center.
- Across the middle (about 9 steps tall): a quiet back street of old cracked asphalt with a shallow concrete gutter along its upper side, running left to right and leaving through the RIGHT edge (a little above the middle). Its left end is closed by an old concrete block wall.
- Lower left of the center: an open yard of packed earth (about 8 by 3 steps) where firewood and a boiler will stand, and below it a plain concrete strip where the back of the bathhouse will stand.
- At the far lower left: a tiny hidden corner of packed earth with weeds (about 2 by 3 steps), reached only from the yard.
- Lower right: a small vegetable patch behind a low fence; the rest of the edges are dark rooftops and concrete block walls.
- Keep everything flat and open: NO buildings, chimney, firewood, boiler, poles, wires, people or text.
Absolutely no letters anywhere.
```

#### 32. 地面の絵：倉庫の路地（中ほどの下）

- 添付：`docs/sketches/a12_v1/store_h_plan.png（作りの下書き）`、`ground_a12h_gate2.png（入口の地面。絵柄・角度・光の見本）`
- 保存名：`ground_a12h_store.png`
- メモ：倉庫・木箱・店の裏は部品で置く。上の脇道は中ほどの下の脇道（9〜13列）、左は銭湯の裏へ

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, chimneys, stands, lamps and people on top of it later as separate pictures. It is another place of the same town as the attached ground illustration of a shopping street (1988, sunset): match it EXACTLY in art style, camera angle, scale, colors and warm sunset lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the walkable ground, the exits and the strips where buildings will stand; do not copy its blocks, grid or colors.
Scene: the back side of the shopping street behind the middle shops, where the candy shop keeps its warehouse. Quiet and a little darker than the shopping street.
- Top (about 5 steps tall): a plain strip of old concrete where the backs of the shop buildings will stand, with a narrow alley of worn asphalt (about 5 steps wide) coming down from the TOP edge, a little left of the center.
- Across the middle (about 7 steps tall): a back street of old cracked asphalt with a shallow concrete gutter, coming in from the LEFT edge (a little above the middle) and running to the right, where it is closed by an old concrete block wall.
- Lower right: an open loading yard of worn concrete and gravel (about 11 by 4 steps) with faded tire marks, and below it a plain concrete strip where the candy shop's warehouse will stand.
- Lower left: a small patch of weeds and a few flower pots; the rest of the edges are dark rooftops and block walls.
- Keep everything flat and open: NO buildings, warehouse, crates, poles, wires, people or text.
Absolutely no letters anywhere.
```

#### 33. 地面の絵：横丁（中ほどの右）

- 添付：`docs/sketches/a12_v1/lane_h_plan.png（作りの下書き）`、`ground_a12h_gate2.png（入口の地面。絵柄・角度・光の見本。通りの敷石を続ける）`
- 保存名：`ground_a12h_lane.png`
- メモ：店（自転車屋・花屋・床屋）と家の裏は部品で置く。左は中ほどの右（6〜14行）

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, chimneys, stands, lamps and people on top of it later as separate pictures. It is another place of the same town as the attached ground illustration of a shopping street (1988, sunset): match it EXACTLY in art style, camera angle, scale, colors and warm sunset lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the walkable ground, the exits and the strips where buildings will stand; do not copy its blocks, grid or colors.
Scene: a small side street (yokocho) that continues from the shopping street, a little narrower and quieter.
- Across the middle (about 9 steps tall): the SAME colorful interlocking tile paving as the attached shopping street, coming in from the LEFT edge and running to the right, where it ends at an old wooden fence and a concrete block wall (a dead end, about 2 steps before the right edge).
- Above it (about 3 steps tall): a plain strip of old concrete where a row of small shops will stand, facing down toward the street. At its right end, a narrow gap (about 1 step wide) in the block wall leads up to a tiny hidden corner of packed earth with weeds and a small old stone statue (jizo) at the top right.
- Below the street (about 3 steps tall): a plain strip of old concrete where the backs of houses will stand; below that, dark rooftops.
- Keep everything flat and open: NO buildings, shops, awnings, lamps, poles, wires, people or text.
Absolutely no letters anywhere.
```

#### 34. 地面の絵：坂の上（中ほどの上）

- 添付：`docs/sketches/a12_v1/hill_h_plan.png（作りの下書き）`、`ground_a12h_middle5.png（中ほどの地面。石段の見本と、絵柄・角度・光の見本）`
- 保存名：`ground_a12h_hill.png`
- メモ：ぬしの部屋。ベンチ・街灯は部品で置く。下の石段は中ほどの石段（12〜15列）の続き

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, chimneys, stands, lamps and people on top of it later as separate pictures. It is another place of the same town as the attached ground illustration of a shopping street (1988, sunset): match it EXACTLY in art style, camera angle, scale, colors and warm sunset lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the walkable ground, the exits and the strips where buildings will stand; do not copy its blocks, grid or colors.
Scene: the top of the hill above the shopping street, a small lookout where you can see the whole town at sunset. This is the climax place of the chapter: beautiful, open and a little lonely.
- From the BOTTOM edge (in the center, about 4 steps wide), the SAME stone stairway as the attached picture (many small low steps, straight stone side walls) continues up for about 9 steps of the grid.
- At the top of the stairs, a lookout plaza of packed earth and fine gravel opens out (about 20 steps wide and 8 steps tall), its lower sides curving in toward the stairs, edged with summer grass and a few low bushes.
- Along the upper edge of the plaza, an old wooden railing runs from left to right at the edge of the hill (it is part of the ground picture).
- Beyond the railing, at the top of the image (about 4 steps tall), far below: the rooftops of the town glowing in the sunset, the long roof line of the shopping street, a few utility poles and a distant river, small and soft, with the orange sky glow at the very top.
- Keep the plaza flat and open: NO benches, trees inside the plaza, lamps, people or text.
Absolutely no letters anywhere.
```

#### 35. 部品の箱：銭湯・ボイラー・薪・倉庫・入口の柱・石段の柵

- 添付：`docs/sketches/a12_v1/game_rooms4.png（ゲームの画面。銭湯の裏・倉庫の路地など。置き場所と大きさの見本）`、`parts_a12_backs_tall.png（届いた背の高い店の裏。絵柄・角度・大きさの見本）`
- 保存名：`parts_a12_back_props.png`
- メモ：銭湯は銭湯の裏の下の帯（見えるのは向こうの通りに面した正面と屋根。煙突は屋根の奥から空き地の側に立つ）、ボイラー・薪は空き地、倉庫は倉庫の路地の下の帯、入口の柱は入口の左の端の上下、柵は中ほどの石段の上り口（3晩目まで）

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 2 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: an old Japanese public bathhouse (sento) building of the late Showa era: a large wooden building with a big, heavy tiled gable roof with ornate curved eaves (like a temple roof), its FRONT facing the viewer with a wide entrance, a blank dark blue noren curtain (no letters), a small tiled porch and a bicycle; a tall red-brick chimney rises from BEHIND the roof, much taller than the building. About 9 steps wide and, including the chimney, about 10 steps tall in the picture.
- Row 1, column 2: a small boiler shed of a bathhouse: a low shed with a rusty tin roof and an open front, an old iron boiler with pipes and a pressure gauge inside, a pile of coal and a shovel in front, about 3 steps wide.
- Row 1, column 3: a big stack of firewood and old scrap lumber for the bathhouse boiler, neatly piled against a short wooden frame under a small tin roof, with a wheelbarrow and a hand saw beside it, about 4 steps wide.
- Row 2, column 1: a small old warehouse of a candy shop seen from BEHIND: rusty corrugated tin walls, a tin roof, a small wooden back door with a padlock, a ventilation window, a few empty soda crates and cardboard boxes stacked by the door; its big loading shutter faces away from the viewer. About 7 steps wide and about 5 steps tall in the picture.
- Row 2, column 2: one tall entrance pillar of a Japanese shopping street: a square concrete post painted cream with a decorative top, a round glowing lamp on top, and a blank vertical signboard (no letters) on its front, about 1.5 steps wide and about 6 steps tall. It stands alone (its partner stands across the street).
- Row 2, column 3: a temporary barrier that closes a stairway: two low wooden sawhorse barricades with red and white stripes side by side, a rope with small white paper strips hanging between them, about 4 steps wide (no letters). These are objects for the back streets of a Japanese shopping street on a summer evening in 1988 (late Showa era). The game camera looks down from the BOTTOM of the image, so every building shows its roof and the wall facing the viewer (the bottom of the image).
Match the attached parts sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), warm sunset lighting and scale (a person is about 1 step wide and 2 steps tall). No people, no ground. Absolutely no letters, numbers or logos anywhere.
```

#### 36. 部品：通りの手前の並びの続き（店の裏。背の高い建物6軒）

- 添付：`parts_a12_backs_tall.png（届いた背の高い店の裏6軒。絵柄・角度・大きさ・高さの見本。これと違う家にする）`、`docs/sketches/a12_v1/game_gate_shadow.png（ゲームの画面。並べた様子の見本）`
- 保存名：`parts_a12_backs_tall2.png`
- メモ：手前の家が5部屋で同じ6軒のくり返しになっていた。届いたら、部屋ごとにできるだけ違う家を並べる

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 2 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: a two-story shop building seen from BEHIND covered in pale green painted corrugated tin, a flat tin roof with a small wooden laundry deck on top and white sheets drying, a rusty iron back door and a small window with a bamboo blind.
- Row 1, column 2: a three-story narrow building seen from BEHIND with cream tile walls, a rooftop advertising tower frame (its blank sign faces away), a round water tank, small windows with iron grilles, and an outdoor unit of an air conditioner.
- Row 1, column 3: a two-story old wooden house seen from BEHIND with dark weathered boards, a heavy black tiled roof with a small skylight, a back door with a short wooden eave, a well pump and a big earthen water jar beside it, morning glories climbing a bamboo trellis.
- Row 2, column 1: a two-story mortar shop building seen from BEHIND with a big rusty sheet-metal extension at the back (a kitchen), a stovepipe chimney from its wall, stacked beer crates and a propane gas cylinder by the back door.
- Row 2, column 2: a three-story apartment-like building seen from BEHIND with an outside open corridor on each floor, a row of small doors, potted plants and a child's tricycle on the corridors, laundry on the railings.
- Row 2, column 3: a two-story shop house seen from BEHIND with a blue tin roof, a small enclosed back yard behind a low concrete block wall with a dog house, a bicycle, a laundry pole and a tall sunflower. These buildings stand on the near (bottom) side of a wide shopping street that runs left to right ABOVE them, so the viewer sees their ROOFS and their BACK walls (facing the bottom of the image); their shop fronts face away, toward the street.
They must look clearly DIFFERENT from every building in the attached sheet (different roof shapes, colors and materials, different things at the back), so the street does not repeat the same houses.
Every building has the same footprint as the attached buildings: about 4 to 5 steps wide and 3 steps deep, and the same height: including the roof, about 7 steps tall in the picture (about 1.4 times taller than wide). They can be lined up left to right wall to wall with the attached buildings.
Match the attached sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), sunset lighting and scale. Late Showa era (1988). No people, no ground. Absolutely no letters, numbers or logos anywhere.
```

#### 37. 部品の箱：地面に貼る物（昭和の商店街）

- 添付：`docs/sketches/a12_v1/top_cmp.png（ゲームの画面。通りの敷石と裏の道。大きさと色の見本）`、`parts_a12_street_props.png（届いた商店街の小物。絵柄・角度・光の見本）`
- 保存名：`parts_a12_decals.png`
- メモ：開発者に見た目を聞かれ「平らな地面が広く、のっぺりしている」と答えた。通りの敷石の上（水たまり・打ち水・チョークの落書き・落ち葉）、裏の道（マンホール・側溝・ひび割れ・タイヤの跡・かべぎわの草）に、まばらに貼る

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 3 rows by 3 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: a shallow irregular puddle of water on the ground reflecting the orange sunset sky, with a thin wet dark edge, about 3 steps wide and 1.5 steps deep.
- Row 1, column 2: a round cast-iron manhole cover with a simple raised pattern (no letters), set flush in the ground, about 1 step wide.
- Row 1, column 3: a wet darkened patch on paving stones where a shopkeeper has just sprinkled water (uchimizu), with a few small drops around it, about 3 steps wide and 1.5 steps deep.
- Row 2, column 1: children's chalk drawings on the ground: a hopscotch grid of squares and circles and a small smiling sun, in white, pink and yellow chalk (no letters, no numbers), about 3 steps wide and 2 steps deep.
- Row 2, column 2: a scattering of fallen leaves, a few flower petals, a crushed paper cup and two bottle caps lying flat on the ground, about 2 steps wide.
- Row 2, column 3: a long narrow concrete roadside gutter with a metal grate cover, horizontal, about 6 steps long and less than 1 step deep.
- Row 3, column 1: a patch of old cracked asphalt with small weeds and moss growing in the cracks, irregular shape, about 3 steps wide.
- Row 3, column 2: faint tire tracks and a small dark oil stain on asphalt where delivery trucks park, horizontal, about 4 steps long.
- Row 3, column 3: a thin row of small weeds and grass tufts growing along the base of a wall, lying along the ground, horizontal, about 5 steps long and less than 1 step deep. These are FLAT things that lie on the ground of a Japanese shopping street and its back streets on a summer evening in 1988 (late Showa era). The game draws them directly on the ground, under the people and buildings, so people walk over them.
Draw each one completely FLAT on the ground, seen from the same camera (about 50 degrees from the bottom), with NO height, NO standing parts and NO cast shadows. Soft edges that blend into the ground.
Match the attached sheet EXACTLY in anime art style, warm sunset lighting and scale (one step is about one person's shoulder width). No people. Absolutely no letters, numbers or logos anywhere.
```

#### 38. 1-2 の写しの人の二頭身（話せる人4人と清志さん）

- 添付：`public/assets/sprites/walk_akari.webp（歩く二頭身のあかり。絵柄と大きさの見本）`、`crowd_a12_chibi.png（届いた昭和の通行人。時代の服装と大きさの見本）`、`public/assets/portraits/past_kiyoshi_normal.webp（写しの清志。顔・髪・服の見本）`
- 保存名：`talkers_a12_chibi.png`
- メモ：上の段と下の段の左が、新しい1-2 の話せる写しの人（駄菓子屋のおばあちゃん・八百屋・たばこ屋・電器屋の子ども）。下の段の真ん中と右が、1晩目についていく清志さん（後ろ姿・横向きで歩く）。清志さんの顔は描かない（富美が覚えているのは後ろ姿だけ）

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of chibi characters for a top-down 2D RPG on mobile. Match the attached chibi sprite sheets EXACTLY in art style, two-heads-tall proportions, outline thickness and the size of the character in each cell.
Layout: a grid of 2 rows by 3 columns on a plain pure white background, every cell exactly the same size (square), one character standing in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. No ground, no shadow, no text, no grid lines.
These are people of a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era), seen in the warm sunset light. Everyday clothes of the late 1980s.
- Row 1, column 1: a small, kind old woman who runs a candy shop (dagashiya): white hair in a bun, a plain summer kimono-style top with a white apron (kappogi), holding a bottle of ramune. Front view, smiling, a small friendly gesture.
- Row 1, column 2: a loud, cheerful greengrocer in his fifties: a twisted towel headband, a dark apron with a big front pocket over a white undershirt, rubber boots, holding up a red tomato. Front view.
- Row 1, column 3: a quiet old tobacco shop keeper in his seventies: round glasses, a gray cardigan over a white shirt, a small cigarette box in his hand (no letters). Front view, a gentle nod.
- Row 2, column 1: an 8-year-old boy, the son of the electronics shop: short hair, a striped T-shirt and shorts, hugging a small portable transistor radio with both arms (no letters). Front view, beaming.
- Row 2, column 2: the man in the attached portrait (Kiyoshi, about 45 years old), seen from BEHIND (back view): the same hair and clothes as the portrait (a short-sleeved shirt and work trousers), shoulders a little stiff, walking away. We do not see his face.
- Row 2, column 3: the same man Kiyoshi seen from the SIDE, walking to the RIGHT with a steady stride, his face mostly turned away from the viewer.
Soft cel shading, clear dark outline so each character reads at a very small size. Absolutely no letters, numbers or logos anywhere.
```

#### 39. 思い出の一枚（1-2）：八百屋の前

- 添付：`public/assets/portraits/past_fumi_smile.webp（写しの富美）`、`public/assets/portraits/past_kiyoshi_normal.webp（写しの清志）`
- 保存名：`photo_m12_tomato.png`
- メモ：1晩目（入口）。清志さんが富美さんを迎えに行く前の支度

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A single nostalgic memory photograph for a story RPG. Landscape 4:3 image. It should look like an old printed photo taken in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era): warm faded sepia tones with only soft hints of the original colors, slight film grain, gentle light leaks and soft focus at the edges, as if remembered. Do not draw a photo frame or border; the picture fills the whole image.
The couple are the man and the woman in the attached portraits: Kiyoshi, a man of about 45, and Fumi, his wife of about 42, who has just come home from a month in hospital. Keep their hairstyles and clothes as in the portraits, drawn as small figures in a scene (not close-up portraits). Kiyoshi is always seen from behind or from the side with his face turned away, unless the scene says otherwise.
Scene: in front of a greengrocer's shop at sunset, with crates of vegetables and a mountain of red tomatoes. The cheerful greengrocer in a towel headband pushes a paper bag full of tomatoes into Kiyoshi's hands, laughing ("a gift for her homecoming"). Kiyoshi, seen from behind, bows his head a little, embarrassed. Shoppers blurred in the background.
Absolutely no letters or text anywhere, no watermark.
```

#### 40. 思い出の一枚（1-2）：倉庫の前の冷えたラムネ

- 添付：`public/assets/portraits/past_fumi_smile.webp（写しの富美）`、`public/assets/portraits/past_kiyoshi_normal.webp（写しの清志）`
- 保存名：`photo_m12_ramune.png`
- メモ：1晩目（倉庫の路地）。富美さんの好きなラムネ

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A single nostalgic memory photograph for a story RPG. Landscape 4:3 image. It should look like an old printed photo taken in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era): warm faded sepia tones with only soft hints of the original colors, slight film grain, gentle light leaks and soft focus at the edges, as if remembered. Do not draw a photo frame or border; the picture fills the whole image.
The couple are the man and the woman in the attached portraits: Kiyoshi, a man of about 45, and Fumi, his wife of about 42, who has just come home from a month in hospital. Keep their hairstyles and clothes as in the portraits, drawn as small figures in a scene (not close-up portraits). Kiyoshi is always seen from behind or from the side with his face turned away, unless the scene says otherwise.
Scene: behind a small candy shop, in front of an old tin warehouse at sunset. A small old woman in a white apron lifts two bottles of ramune out of a cooler box full of ice and hands them to Kiyoshi, seen from behind. Drops of water shine on the cold glass bottles.
Absolutely no letters or text anywhere, no watermark.
```

#### 41. 思い出の一枚（1-2）：荷台の座布団

- 添付：`public/assets/portraits/past_fumi_smile.webp（写しの富美）`、`public/assets/portraits/past_kiyoshi_normal.webp（写しの清志）`
- 保存名：`photo_m12_carrier.png`
- メモ：2晩目（横丁）。乗る人のために、だれかが用意した

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A single nostalgic memory photograph for a story RPG. Landscape 4:3 image. It should look like an old printed photo taken in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era): warm faded sepia tones with only soft hints of the original colors, slight film grain, gentle light leaks and soft focus at the edges, as if remembered. Do not draw a photo frame or border; the picture fills the whole image.
The couple are the man and the woman in the attached portraits: Kiyoshi, a man of about 45, and Fumi, his wife of about 42, who has just come home from a month in hospital. Keep their hairstyles and clothes as in the portraits, drawn as small figures in a scene (not close-up portraits). Kiyoshi is always seen from behind or from the side with his face turned away, unless the scene says otherwise.
Scene: a black, sturdy old bicycle parked on its stand in a narrow side street, in front of a small bicycle shop at sunset. A soft flat floor cushion (zabuton) with a faded flower pattern is carefully tied onto the rear carrier with a cord, so that someone can sit on it comfortably. No people in the picture, only the bicycle and the long evening shadows.
Absolutely no letters or text anywhere, no watermark.
```

#### 42. 思い出の一枚（1-2）：ラジオを抱えた男の子

- 添付：`public/assets/portraits/past_fumi_smile.webp（写しの富美）`、`public/assets/portraits/past_kiyoshi_normal.webp（写しの清志）`
- 保存名：`photo_m12_radio.png`
- メモ：2晩目（中ほど）。商店街じゅうが「おかえり」と迎える

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A single nostalgic memory photograph for a story RPG. Landscape 4:3 image. It should look like an old printed photo taken in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era): warm faded sepia tones with only soft hints of the original colors, slight film grain, gentle light leaks and soft focus at the edges, as if remembered. Do not draw a photo frame or border; the picture fills the whole image.
The couple are the man and the woman in the attached portraits: Kiyoshi, a man of about 45, and Fumi, his wife of about 42, who has just come home from a month in hospital. Keep their hairstyles and clothes as in the portraits, drawn as small figures in a scene (not close-up portraits). Kiyoshi is always seen from behind or from the side with his face turned away, unless the scene says otherwise.
Scene: in front of an electronics shop with boxy televisions in the window, at sunset. An 8-year-old boy hugging a small transistor radio waves happily at a bicycle passing by. On the bicycle, Kiyoshi pedals, seen from behind, and Fumi sits sideways on the cushion on the rear carrier, holding his shirt, smiling and waving back at the boy. Shopkeepers in the background turn to watch them, smiling.
Absolutely no letters or text anywhere, no watermark.
```

#### 43. 思い出の一枚（1-2）：最後の一枚

- 添付：`public/assets/portraits/past_fumi_smile.webp（写しの富美）`、`public/assets/portraits/past_kiyoshi_normal.webp（写しの清志）`
- 保存名：`photo_m12_last.png`
- メモ：3晩目（坂の上）。4枚そろえた人だけ。清志さんの顔が、ここで初めて見える（逆光で半分）

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A single nostalgic memory photograph for a story RPG. Landscape 4:3 image. It should look like an old printed photo taken in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era): warm faded sepia tones with only soft hints of the original colors, slight film grain, gentle light leaks and soft focus at the edges, as if remembered. Do not draw a photo frame or border; the picture fills the whole image.
The couple are the man and the woman in the attached portraits: Kiyoshi, a man of about 45, and Fumi, his wife of about 42, who has just come home from a month in hospital. Keep their hairstyles and clothes as in the portraits, drawn as small figures in a scene (not close-up portraits). Kiyoshi is always seen from behind or from the side with his face turned away, unless the scene says otherwise.
Scene: at the top of a gentle hill road above the town, at sunset, with the whole town glowing orange below. Kiyoshi, on the bicycle, has stopped pedaling and turns his head back over his shoulder toward Fumi sitting on the rear carrier; we see his face only in soft profile, half hidden by the backlight, a little embarrassed. Fumi looks at him, surprised, her eyes shining. The long shadows of the two stretch down the hill.
Absolutely no letters or text anywhere, no watermark.
```

#### 44. 部品：正面向きの店の続き（たばこ屋・自転車屋・花屋・床屋）

- 添付：`parts_a12_shops_front.png（届いた正面向きの店8軒。絵柄・角度・大きさ・幅の見本）`、`docs/sketches/a12_v1/game_gate_crowd.png（ゲームの画面。並べた様子の見本）`
- 保存名：`parts_a12_shops_front2.png`
- メモ：中ほどの上の店は、届いている時計屋・電器屋・金物屋に、たばこ屋を足して並べる。自転車屋は横丁、花屋・床屋はほかの部屋で使う

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right).
Layout: a grid of 2 rows by 2 columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
- Row 1, column 1: a small tobacco shop: a narrow two-story wooden shop house with a small glass sales window at the front counter, a pink public telephone on the counter, a blank red signboard and shelves of cigarette boxes (no letters) behind the glass.
- Row 1, column 2: a bicycle shop: a two-story mortar shop house with its front wide open, bicycles lined up and hanging inside, an air pump, tools and tires on the wall, a blank signboard.
- Row 2, column 1: a florist: a two-story shop house with a green awning, buckets of colorful summer flowers on low steps under the awning, potted plants, a blank signboard.
- Row 2, column 2: a barber shop: a two-story mortar shop house with a glass door, a red, white and blue spinning barber pole beside the door, a big window showing a barber chair, a blank signboard. These are shops of a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era). Each shop faces the viewer (its front faces the bottom of the image), exactly like the attached shop sheet.
Every shop has the same size as the shops in the attached sheet: about 5 steps wide, with the shop entrance on the LEFT side of the front and the shop's goods on the right side, like the attached shops.
Match the attached shop sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), warm sunset lighting and scale. No people, no ground. Absolutely no letters, numbers or logos anywhere.
```

### AE. 新しい1-1 の仕掛け・宝箱の小物と部屋の絵（段階270）

新しい1-1（デバッグメニューの「試しの切り替え」の「新しい1-1」）は、部屋の絵がなく、仕掛けと宝箱も仮の印（ひし形・四角）で、良さが伝わりにくかった（2026-11-23 開発者）。`docs/milestones/M3_explore_feel.md` の 7.。**先に小物の3枚**（届けばマス目の部屋のままでも絵に替わる）、**次に部屋の6枚**。小物は白い背景のまま送ってくれればよい（Claude が1つずつ切り出す）。部屋の絵は、毎回その部屋の下絵（`docs/sketches/a11_art/room_<部屋>.png`）と、絵柄の見本の今の入口の地図（`public/assets/maps/fest_gate.webp`）を添付する

#### 45. 部屋4：縁日の広場（作り直し）

- 添付：`map_fest2_gate.png（届いた縁日の入口の絵）`
- 保存名：`map_fest2_plaza.png`
- メモ：下絵は付けない。添付は、届いた縁日の入口の絵（絵柄をそろえるため）

```
Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

Top-down map illustration for a mobile RPG exploration scene. Square 1:1 image (1024×1024). No people and no characters. Match the art style, colors and lighting of the attached map illustration exactly (a Japanese summer shrine festival at dusk in the late Heisei era, warm lantern light).
Camera: ONE consistent three-quarter top-down view for everything in the image, like a classic console JRPG map: the camera looks down at about 50 degrees from the bottom of the image, so every object shows its top and its front side (the side facing the bottom of the image). Every tent, building, wall, stair, fence and crate is drawn from exactly this same angle and direction; nothing is seen from the side, from a different angle or in a different perspective. Vertical edges stay vertical, no wide-angle distortion.
Scale: a square grid of 24 by 24 steps will be laid over the image later. One step is about one person's shoulder width, about the size of one beer crate; a stall tent is about 3 steps wide, a door about 1 step wide. Keep every object at this one consistent scale.
Density: a real place is cramped and cluttered. Open ground is mostly 2 to 4 steps wide, with at most one small open space; things stand along the paths and in clusters, not only pushed against the edges of the image, and no large empty areas. Every thing has a reason to be where it is (stacked where the stall keepers would put it, cables running from a stall to where power is needed).
Scene: the lively central plaza of the shrine festival, the most festive place in the area. A wide, roughly round open plaza of old stone paving and packed earth, its edges shaped by festival stalls, trees and a low stone wall, not by straight borders.
Lower center: a tall wooden yagura (festival drum tower) wrapped in red-and-white cloth, with a big drum and paper lanterns hanging on the tower itself. Leave open ground on its left, on its right and just below it (the game puts three lanterns on posts there).
Top center: old stone steps climbing up through the trees toward the shrine woods, with a small open space at their foot (a resting spot).
Lower right: a narrow side passage between a stall and the trees, leading to a small hidden nook behind the yagura (the game blocks the passage with a crowd of people at first).
Upper left: a quiet corner in the deep shadow of a stall, where you could hide. Stalls stand around the edge of the plaza, never in the middle of the open ground.
Exits: one opening at the bottom edge in the center (to the entrance), the stone steps at the top edge in the center (to the woods), one opening at the left edge a little below the middle (to the back alley) and one opening at the right edge a little below the middle (to the east stalls). Every other edge of the image is closed (trees, fences, stalls or buildings), with no other way out.
Compose it as a believable, lived-in real place first, like a carefully hand-crafted map of a classic console JRPG, painted in this anime style. The walkable ground is simply the open ground between things: its edges are irregular and its width changes naturally (wider in front of stalls, narrow between crates or trees). Paths are shaped by stalls, tents, trees, fences, buildings, slopes and low stone retaining walls, NOT by neat hedges or curbs. Do not outline the paths with trimmed hedge walls, stone curbs or straight borders, and avoid a symmetrical, grid-like or maze-like layout. Add a little height variety (a few stone steps, a slope, a low wall) and small natural details on the non-walkable parts (grass tufts, roots, stones, cables, buckets, cardboard boxes).
Still keep it readable as a game map: walkable ground must be clearly distinguishable from non-walkable things at a glance, and every non-walkable thing has a solid, readable shape.
Nothing may hang over the walkable ground: no awnings, roofs, tree branches, cables or lantern strings above it, so characters walking there are never hidden.
Do NOT draw any of these, because the game places them as separate small pictures: treasure boxes, wooden crates with cloths, lanterns on posts, a generator, a hand cart, fox masks or mask display boards, a vending machine, a bamboo thicket, a broken wooden gate, wooden board walls across the paths, people or crowds. Leave plain open ground where the text says one of them will stand.
Absolutely no letters or text anywhere: signs, banners and posters are blank or have simple patterns only.
```

### AC. 脇役のまばたき・口パク（基本の1枚）

基本の1枚の絵をそのまま直して、目だけ閉じた絵と、口だけ開けた絵を作る（けんたと同じ作り方。`scripts/portrait_parts.py`）。台詞の多い人から順。目を閉じて笑っている絵（五郎・初江）は、まばたきが要らない。口を開けて笑っている絵は、口パクが要らない。表情違いが届いたら、その表情の分は後で足す。毎回その人の基本の1枚を添付する。構図が少しでも動いたら作り直す

#### 46. 写しのしおり：口を開けた絵（作り直し）

- 添付：`public/assets/portraits/past_shiori_normal.webp`
- 保存名：`past_shiori_talk_src.png`
- メモ：1回目は顔の向きと髪が元の絵からずれて使えなかった。「通常」の絵を添付して、顔と髪を動かさずに口だけ開けてもらう

```
Edit the attached image. Keep everything exactly the same: the same character, the same calm, gently smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: open it slightly, as in the middle of speaking a word (a small natural opening, teeth barely visible). Do not move or resize the face, do not change the eyes.
```

#### 47. 写しの勇夫：目を閉じた絵

- 添付：`public/assets/portraits/past_isamu_serious.webp`
- 保存名：`past_isamu_blink_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same serious expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the eyes: gently close both eyes, as in the middle of a natural blink (soft curved eyelid lines with eyelashes, the same eyebrows as now). Do not move or resize the face, do not change the mouth.
```

#### 48. 写しの勇夫：口を開けた絵

- 添付：`public/assets/portraits/past_isamu_serious.webp`
- 保存名：`past_isamu_talk_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same serious expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: open it slightly, as in the middle of speaking a word (a small natural opening, teeth barely visible). Do not move or resize the face, do not change the eyes.
```

#### 49. 写しの昇平：目を閉じた絵

- 添付：`public/assets/portraits/past_noboru_smile.webp`
- 保存名：`past_noboru_blink_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the eyes: gently close both eyes, as in the middle of a natural blink (soft curved eyelid lines with eyelashes, the same eyebrows as now). Do not move or resize the face, do not change the mouth.
```

#### 50. 写しの昇平：口を開けた絵

- 添付：`public/assets/portraits/past_noboru_smile.webp`
- 保存名：`past_noboru_talk_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: open it slightly, as in the middle of speaking a word (a small natural opening, teeth barely visible). Do not move or resize the face, do not change the eyes.
```

#### 51. 善次：目を閉じた絵

- 添付：`public/assets/portraits/zenji_smile.webp`
- 保存名：`zenji_blink_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the eyes: gently close both eyes, as in the middle of a natural blink (soft curved eyelid lines with eyelashes, the same eyebrows as now). Do not move or resize the face, do not change the mouth.
```

#### 52. 善次：口を開けた絵

- 添付：`public/assets/portraits/zenji_smile.webp`
- 保存名：`zenji_talk_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: open it slightly, as in the middle of speaking a word (a small natural opening, teeth barely visible). Do not move or resize the face, do not change the eyes.
```

#### 53. 写しの寿美：目を閉じた絵

- 添付：`public/assets/portraits/past_sumi_smile.webp`
- 保存名：`past_sumi_blink_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the eyes: gently close both eyes, as in the middle of a natural blink (soft curved eyelid lines with eyelashes, the same eyebrows as now). Do not move or resize the face, do not change the mouth.
```

#### 54. 写しの寿美：口を開けた絵

- 添付：`public/assets/portraits/past_sumi_smile.webp`
- 保存名：`past_sumi_talk_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: open it slightly, as in the middle of speaking a word (a small natural opening, teeth barely visible). Do not move or resize the face, do not change the eyes.
```

#### 55. 写しのおじいちゃん：目を閉じた絵

- 添付：`public/assets/portraits/past_grandpa_normal.webp`
- 保存名：`past_grandpa_blink_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same calm expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the eyes: gently close both eyes, as in the middle of a natural blink (soft curved eyelid lines with eyelashes, the same eyebrows as now). Do not move or resize the face, do not change the mouth.
```

#### 56. 写しのおじいちゃん：口を開けた絵

- 添付：`public/assets/portraits/past_grandpa_normal.webp`
- 保存名：`past_grandpa_talk_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same calm expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: open it slightly, as in the middle of speaking a word (a small natural opening, teeth barely visible). Do not move or resize the face, do not change the eyes.
```

#### 57. だいち：目を閉じた絵

- 添付：`public/assets/portraits/daichi_smile.webp`
- 保存名：`daichi_blink_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the eyes: gently close both eyes, as in the middle of a natural blink (soft curved eyelid lines with eyelashes, the same eyebrows as now). Do not move or resize the face, do not change the mouth.
```

#### 58. だいち：口を開けた絵

- 添付：`public/assets/portraits/daichi_smile.webp`
- 保存名：`daichi_talk_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: open it slightly, as in the middle of speaking a word (a small natural opening, teeth barely visible). Do not move or resize the face, do not change the eyes.
```

### AD. 口を開けた顔の、口を閉じた絵（口パク用）

元の絵が口を開けている表情は、話していても口が止まって見える（開発者と決めた：口を閉じた絵を足す）。ゲームは、話していない時にこの絵を重ね、話す間は重ねたり外したりして開け閉めする。台詞の多い順。大笑い・泣き顔のように、開いているのが自然な顔は頼まない。毎回その表情の絵を添付する。構図が少しでも動いたら作り直す

#### 59. みお：smileの口を閉じた絵（台本で204行）

- 添付：`public/assets/portraits/mio_smile.webp`
- 保存名：`mio_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 60. あかり：smileの口を閉じた絵（台本で85行）

- 添付：`public/assets/portraits/akari_smile.webp`
- 保存名：`akari_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same laughing with eyes closed expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 61. 富美：smileの口を閉じた絵（台本で35行）

- 添付：`public/assets/portraits/fumi_smile.webp`
- 保存名：`fumi_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 62. ゆうま：smileの口を閉じた絵（台本で32行）

- 添付：`public/assets/portraits/yuma_smile.webp`
- 保存名：`yuma_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 63. 写しの正雄：smileの口を閉じた絵（台本で26行）

- 添付：`public/assets/portraits/past_masaru_smile.webp`
- 保存名：`past_masaru_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same big proud smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 64. 写しのゆうま：smileの口を閉じた絵（台本で18行）

- 添付：`public/assets/portraits/past_yuma_smile.webp`
- 保存名：`past_yuma_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 65. 写しの静江：smileの口を閉じた絵（台本で18行）

- 添付：`public/assets/portraits/past_shizue_smile.webp`
- 保存名：`past_shizue_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same bright smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 66. 子りく：proudの口を閉じた絵（台本で16行）

- 添付：`public/assets/portraits/young_riku_proud.webp`
- 保存名：`young_riku_proud_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same proud grinning expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 67. 写しのひなの：smileの口を閉じた絵（台本で16行）

- 添付：`public/assets/portraits/past_hinano_smile.webp`
- 保存名：`past_hinano_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 68. 正雄：smileの口を閉じた絵（台本で15行）

- 添付：`public/assets/portraits/masaru_smile.webp`
- 保存名：`masaru_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 69. 子あかり：smileの口を閉じた絵（台本で14行）

- 添付：`public/assets/portraits/young_akari_smile.webp`
- 保存名：`young_akari_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 70. 写しの富美：smileの口を閉じた絵（台本で14行）

- 添付：`public/assets/portraits/past_fumi_smile.webp`
- 保存名：`past_fumi_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 71. 勇夫：smileの口を閉じた絵（台本で12行）

- 添付：`public/assets/portraits/isamu_smile.webp`
- 保存名：`isamu_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 72. 昇平：smileの口を閉じた絵（台本で11行）

- 添付：`public/assets/portraits/noboru_smile.webp`
- 保存名：`noboru_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 73. さき：smileの口を閉じた絵（台本で9行）

- 添付：`public/assets/portraits/saki_smile.webp`
- 保存名：`saki_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 74. しおり：smileの口を閉じた絵（台本で9行）

- 添付：`public/assets/portraits/shiori_smile.webp`
- 保存名：`shiori_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 75. 茂雄：smileの口を閉じた絵（台本で8行）

- 添付：`public/assets/portraits/shigeru_smile.webp`
- 保存名：`shigeru_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 76. 写しの千代：smileの口を閉じた絵（台本で8行）

- 添付：`public/assets/portraits/past_chiyo_smile.webp`
- 保存名：`past_chiyo_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 77. 写しの昇平：smileの口を閉じた絵（台本で8行）

- 添付：`public/assets/portraits/past_noboru_smile.webp`
- 保存名：`past_noboru_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same grinning expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 78. 写しのたいち：smileの口を閉じた絵（台本で8行）

- 添付：`public/assets/portraits/past_taichi_smile.webp`
- 保存名：`past_taichi_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same grinning expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 79. ペトラ：smileの口を閉じた絵（台本で5行）

- 添付：`public/assets/portraits/petra_smile.webp`
- 保存名：`petra_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

#### 80. 写しのしおり：smileの口を閉じた絵（台本で5行）

- 添付：`public/assets/portraits/past_shiori_smile.webp`
- 保存名：`past_shiori_smile_closed_src.png`

```
Edit the attached image. Keep everything exactly the same: the same character, the same teasing smiling expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.
```

## 済んだ絵

届いてゲームに入れた絵（指示文は `scripts/art_queue.py` と台帳 `src/data/assets.ts`）。

- **A. 小夜子（ヒロイン）**（2 枚）：小夜子の設定画、小夜子の胸から上の基本の1枚（微笑み）
- **B. 3章の人**（9 枚）：千代（今75歳。ひだまり荘）、昇平（今68歳。千代の弟）、写しの千代（昭和41年、15歳）、写しの菊（千代と昇平の母。昭和41年、40歳くらい）、写しの昇平（昭和41年、8歳）、しおり（今22歳。印刷会社の一年目）、とうや（今22歳。鉄道の保線の仕事）、写しのしおり（平成31年3月、15歳）、写しのとうや（平成31年3月、15歳）
- **C. 2章の残りの人**（7 枚）：写しの浩二（平成10年、12歳）、写しの正雄（平成10年、40代。浩二の父）、正雄（今70歳くらい。浩二の父）、寿美（今77歳。銭湯「松の湯」の女将）、写しの寿美（昭和44年、22歳。番台の娘）、だいち（今37歳。けんたのバンドのドラム）、さき（今37歳。けんたのバンドのベース）
- **D. 敵**（32 枚）：2-1 歯車ノイズ、2-1 ネジノイズ、2-1 真空管ノイズ、2-1 そろばんノイズ、2-1 旋盤のぬし（ボス）、2-2 ガラケーノイズ、2-2 写真シールノイズ、2-2 ラジカセノイズ、2-2 メトロノームノイズ、2-2 アンプのぬし（ボス）、2-3 ボールノイズ、2-3 電子ペットノイズ、2-3 メガホンノイズ、2-3 水筒ノイズ、2-3 スコアボードのぬし（ボス）、3-1 扇風機ノイズ、3-1 蚊取り線香ノイズ、3-1 トランジスタラジオノイズ、3-1 ちゃぶ台ノイズ、3-1 郵便ポストノイズ（番人）、3-1 汽車のぬし（ボス）、祭りの夜 提灯ノイズ、祭りの夜 風車ノイズ、祭りの夜 飴細工ノイズ、祭りの夜 蓄音機ノイズ、祭りの夜 やぐらのぬし（ボス）、3-2 イヤホンノイズ、3-2 自撮り棒ノイズ、3-2 タピオカノイズ、3-2 卒業証書の筒ノイズ、3-2 寄せ書きの色紙ノイズ（番人）、3-2 踏切のぬし（ボス）
- **E. 部屋の地図**（39 枚）：1-1 参道の入口、1-1 屋台の裏、1-1 屋台の裏通り、1-1 射的と金魚すくいの通り、1-1 社の裏の林、1-2 左の路地裏、1-2 右の電器屋の裏通り、1-2 坂の上の先、2-2 校門の前庭、2-2 模擬店の中庭、2-2 駐輪場、2-2 渡り廊下と音楽室の前、2-2 お化け屋敷の教室、2-2 体育館、2-3 土手の道、2-3 ベンチの裏の木陰、2-3 川べり、2-3 売店のテント、2-3 用具小屋の裏、2-3 ダイヤモンド、2-3 4晩目 書庫の通用口の廊下、2-3 4晩目 閲覧室、2-3 4晩目 奥の部屋（黒い扉）、2-3 4晩目 奥の書庫、3-1 村の駅前、3-1 田んぼ道、3-1 鎮守の森の石段、3-1 実家の庭、3-1 川べり、3-1 夕暮れの駅のホーム、3-2 校門の坂、3-2 体育館の裏、3-2 商店街、3-2 川の土手、3-2 夕暮れの踏切、祭りの夜 鳥居と参道、祭りの夜 屋台の通り、祭りの夜 やぐらの広場、祭りの夜 夜の端
- **F. 会話の背景**（14 枚）：施設の居間（夜、テレビの光だけ）、平成の高校の文化祭（秋の昼）、昭和41年の夏、山あいの村（昼）、昭和41年の夏、村の駅（夕暮れ）、ひだまり荘の部屋（窓辺）、ひだまり荘の部屋（窓辺・雨）、町の駅のホーム（夕方の前）、文化祭の学校の中庭（今）、大正十年の夏祭り（夜）、祭りの夜の端（砂の落ちる縁）、町の神社（今の昼）、平成31年3月、卒業式の帰り道（昼）、平成31年3月、夕暮れの踏切、駅の近くの踏切（今の夕方の前）
- **G. 1枚絵**（1 枚）：代打の一打（2-3）
- **H. スナップの写真**（14 枚）：スナップ：ソード、スナップ：ヘビーブロウ、スナップ：ファイアボール、スナップ：アイスニードル、スナップ：サンダーボルト、スナップ：ワイドショット、スナップ：リカバー、スナップ：クイックステップ、スナップ：サーチ、スナップ：ブレイクアーム、スナップ：ドロー、スナップ：ジョーカー、スナップ：アンコール、スナップ：ピンチヒッター
- **I. みお・小夜子の表情**（18 枚）：みお：真剣（93回）、みお：驚き（90回）、みお：考える（44回）、みお：心配（28回）、みお：大笑い（25回）、みお：むっ（22回）、みお：悔しい（18回）、みお：困り笑い（10回）、みお：照れ（8回）、みお：泣き笑い（3回）、小夜子：考える（41回）、小夜子：驚き（22回）、小夜子：笑顔（21回）、小夜子：真剣（20回）、小夜子：通常（8回）、小夜子：照れ（7回）、小夜子：さみしげ（5回）、小夜子：泣き笑い（2回）
- **J. 4-1「シロのいた夏」の人**（15 枚）：たいち（今16歳。高校1年）：通常、たいち：不機嫌、たいち：泣きそう、たいち：考える、たいち：驚き、たいち：笑顔、写しのたいち（平成30年の夏、10歳）：通常、写しのたいち：笑顔、写しのたいち：泣きそう、写しのたいち：真剣、写しのたいち：怒り、写しのたいち：驚き、写しのたいち：不機嫌、写しのおじいちゃん（平成30年の夏）：通常、写しのおじいちゃん：怒り
- **K. ハルト・あかりの足りない表情**（2 枚）：ハルト：考える、あかり：泣きそう
- **L. 拠点のタイル（思い出のギャラリー）**（9 枚）：タイル：記憶をたどる、タイル：星図、タイル：武器、タイル：ムーブメント、タイル：アルバム、タイル：並び、タイル：交換所、タイル：落とし物の棚、タイル：町の小話
- **M. みおの目を閉じた絵（まばたき用）**（10 枚）：みお：笑顔（目を閉じた絵）、みお：真剣（目を閉じた絵）、みお：驚き（目を閉じた絵）、みお：考える（目を閉じた絵）、みお：心配（目を閉じた絵）、みお：むっ（目を閉じた絵）、みお：悔しい（目を閉じた絵）、みお：困り笑い（目を閉じた絵）、みお：照れ（目を閉じた絵）、みお：泣き笑い（目を閉じた絵）
- **N. 早瀬（仲間）**（8 枚）：早瀬の設定画、早瀬の設定画（1枚目を直す）、早瀬の胸から上の基本の1枚（通常）、早瀬：考える（8回）、早瀬：苦笑い（5回）、早瀬：驚き（2回）、早瀬：怒り（2回）、早瀬：泣き笑い（1回）
- **O. 4章の敵**（12 枚）：4-1 虫かごノイズ、4-1 すいかノイズ、4-1 花火の燃えかすノイズ、4-1 水鉄砲ノイズ、4-1 お地蔵さまの前の砂嵐（番人）、4-1 川のぬし（ボス）、4-2 ハイパーヨーヨーノイズ、4-2 ポケベルノイズ、4-2 紙風船ノイズ、4-2 鳩時計ノイズ、4-2 開店祝いの花輪ノイズ（番人）、4-2 シャッターのぬし（ボス）
- **P. 4章の部屋の地図**（6 枚）：4-1 おじいちゃんの家の庭、4-1 物置、4-1 田んぼのあぜ道、4-1 用水路、4-1 川の浅瀬、4-2 開店の日の店内
- **Q. だいち・さきの描き直し（けんたと見分けやすく）**（2 枚）：だいち（描き直し）、さき（描き直し）
- **R. 洋服の小夜子（試着室）**（3 枚）：洋服の小夜子：照れ（基本の1枚）、洋服の小夜子：驚き、洋服の小夜子：微笑み
- **S. とうや・しおりのまばたき・口パク用**（4 枚）：とうや：目を閉じた絵、とうや：口を開けた絵、しおり：目を閉じた絵、しおり：口を開けた絵
- **T. 砂の底を掘る、二頭身のハルト**（1 枚）：掘る二頭身のハルト（4行×3列）
- **U. 砂の底を掘る、二頭身の仲間（あかり・みお・小夜子・早瀬）**（4 枚）：掘る二頭身のあかり、掘る二頭身のみお、掘る二頭身の小夜子、掘る二頭身の早瀬
- **W. 探索を一緒に歩く二頭身（段階267）**（5 枚）：歩く二頭身のハルト、歩く二頭身のあかり、歩く二頭身のみお、歩く二頭身の小夜子、歩く二頭身の早瀬
- **V. 砂の底のレアスナップ（段階219）**（3 枚）：スナップ「残像」（感覚記憶の層）、スナップ「うたかた」（短期記憶の層）、スナップ「回想」（エピソード記憶の層）
- **Y. 寄り道の町の人の表情違い（五郎・善次・初江）**（10 枚）：五郎：困り、五郎：驚き、五郎：照れ、五郎：泣き笑い、善次：微笑み、善次：照れ、善次：驚き、初江：微笑み、初江：困り、初江：驚き
- **Z. 立ち絵のない3人（写しの仁・写しの静江・写しの敏夫）**（13 枚）：写しの仁（平成9年の春、29歳。早瀬の若いころ）：通常、写しの静江（平成9年の春、27歳。早瀬の妻）：笑顔、写しの敏夫（昭和44年の冬、30代。工場の先輩の職人）：通常、写しの仁：驚き、写しの仁：真剣、写しの仁：困り、写しの静江：驚き、写しの静江：大笑い、写しの静江：考える、写しの静江：微笑み、写しの静江：泣き笑い、写しの静江：照れ、写しの静江：困り笑い
- **AA. 早瀬（仲間）のまばたき・口パク**（9 枚）：早瀬：通常（目を閉じた絵）、早瀬：考える（目を閉じた絵）、早瀬：苦笑い（目を閉じた絵）、早瀬：驚き（目を閉じた絵）、早瀬：怒り（目を閉じた絵）、早瀬：泣き笑い（目を閉じた絵）、早瀬：通常（口を開けた絵）、早瀬：考える（口を開けた絵）、早瀬：苦笑い（口を開けた絵）
- **AB. 脇役の表情違い（台本で使う表情だけ）**（94 枚）：勇夫：笑顔（台本で12回）、勇夫：さみしげ（台本で12回）、勇夫：考える（台本で11回）、勇夫：驚き（台本で3回）、勇夫：泣き笑い（台本で3回）、ペトラ：真剣（台本で13回）、ペトラ：困り（台本で10回）、ペトラ：驚き（台本で7回）、ペトラ：笑顔（台本で5回）、しおり：通常（台本で14回）、しおり：困り笑い（台本で12回）、しおり：驚き（台本で9回）、しおり：考える（台本で8回）、しおり：苦笑い（台本で7回）、しおり：微笑み（台本で4回）、しおり：さみしげ（台本で3回）、しおり：大笑い（台本で3回）、しおり：困り（台本で1回）、しおり：あせり（台本で1回）、浩二：苦笑い（台本で15回）、浩二：考える（台本で12回）、浩二：さみしげ（台本で11回）、浩二：通常（台本で9回）、浩二：驚き（台本で5回）、千代：微笑み（台本で15回）、千代：通常（台本で12回）、千代：さみしげ（台本で9回）、千代：考える（台本で8回）、千代：驚き（台本で7回）、千代：苦笑い（台本で2回）、千代：悲しい（台本で2回）、千代：泣き笑い（台本で2回）、千代：真剣（台本で1回）、けんた：苦笑い（台本で14回）、けんた：さみしげ（台本で8回）、けんた：考える（台本で7回）、けんた：照れ（台本で6回）、けんた：驚き（台本で4回）、けんた：泣き笑い（台本で2回）、けんた：大笑い（台本で1回）、カイ：通常（台本で20回）、カイ：見下す（台本で11回）、写しのとうや：通常（台本で12回）、写しの千代：通常（台本で11回）、写しの千代：泣き（台本で6回）、写しの千代：むっ（台本で4回）、写しの千代：真剣（台本で2回）、写しの千代：驚き（台本で1回）、写しの菊：泣き笑い（台本で1回）、写しのしおり：通常（台本で14回）、写しのしおり：むっ（台本で9回）、写しのしおり：真剣（台本で3回）、写しのけんた：泣き笑い（台本で1回）、正雄：通常（台本で6回）、正雄：苦笑い（台本で5回）、正雄：驚き（台本で2回）、正雄：さみしげ（台本で2回）、昇平：通常（台本で4回）、昇平：考える（台本で4回）、昇平：さみしげ（台本で4回）、昇平：困り笑い（台本で3回）、昇平：苦笑い（台本で2回）、昇平：照れ（台本で1回）、昇平：驚き（台本で1回）、とうや：通常（台本で7回）、とうや：驚き（台本で4回）、とうや：困り笑い（台本で3回）、とうや：考える（台本で2回）、とうや：苦笑い（台本で2回）、とうや：微笑み（台本で1回）、とうや：真剣（台本で1回）、とうや：大笑い（台本で1回）、写しの浩二：驚き（台本で3回）、写しの浩二：泣き笑い（台本で1回）、ひなの：さみしげ（台本で5回）、ひなの：驚き（台本で3回）、ひなの：むっ（台本で3回）、ひなの：困り（台本で2回）、ひなの：微笑み（台本で1回）、寿美：さみしげ（台本で7回）、寿美：考える（台本で3回）、寿美：驚き（台本で2回）、寿美：通常（台本で1回）、茂雄：通常（台本で3回）、茂雄：さみしげ（台本で3回）、茂雄：驚き（台本で2回）、茂雄：苦笑い（台本で2回）、茂雄：考える（台本で2回）、さき：驚き（台本で3回）、さき：考える（台本で3回）、さき：さみしげ（台本で3回）、さき：苦笑い（台本で1回）、さき：微笑み（台本で1回）、写しの勇夫：泣き笑い（台本で1回）
- **AC. 脇役のまばたき・口パク（基本の1枚）**（41 枚）：勇夫：目を閉じた絵、勇夫：口を開けた絵、ペトラ：目を閉じた絵、ペトラ：口を開けた絵、浩二：目を閉じた絵、浩二：口を開けた絵、千代：目を閉じた絵、千代：口を開けた絵、カイ：口を開けた絵、たいち：目を閉じた絵、たいち：口を開けた絵、写しのとうや：目を閉じた絵、写しのとうや：口を開けた絵、写しの千代：目を閉じた絵、写しの千代：口を開けた絵、写しの菊：目を閉じた絵、写しの菊：口を開けた絵、写しのしおり：目を閉じた絵、写しのけんた：目を閉じた絵、写しのけんた：口を開けた絵、正雄：目を閉じた絵、正雄：口を開けた絵、昇平：目を閉じた絵、昇平：口を開けた絵、写しのたいち：目を閉じた絵、写しのたいち：口を開けた絵、写しの正雄：目を閉じた絵、写しの浩二：目を閉じた絵、写しの浩二：口を開けた絵、ひなの：目を閉じた絵、ひなの：口を開けた絵、ノア：目を閉じた絵、ノア：口を開けた絵、寿美：目を閉じた絵、寿美：口を開けた絵、茂雄：目を閉じた絵、茂雄：口を開けた絵、写しの源三：目を閉じた絵、写しの源三：口を開けた絵、さき：目を閉じた絵、さき：口を開けた絵
- **AE. 新しい1-1 の仕掛け・宝箱の小物と部屋の絵（段階270）**（9 枚）：小物1：宝箱と屋台の裏の物、小物2：提灯とお面屋、小物3：人混み、小物4：鳥居（下をくぐる物）、部屋1：縁日の入口（届いた。このまま使う）、部屋6：社の森（届いた。このまま使う）、部屋2：屋台の裏（作り直し）、部屋3：屋台の裏通り（作り直し）、部屋5：東の屋台（作り直し）
- **AF. 地面の絵と部品で組む部屋（段階273 の試し：屋台の裏）**（3 枚）：地面の絵：屋台の裏（物を置かない地面だけ）、部品1：屋台の裏の大きな物、部品2：屋台の裏の小さな物
- **AG. 残りの5部屋の地面の絵と部品（段階274）**（8 枚）：地面の絵：縁日の入口、地面の絵：屋台の裏通り、地面の絵：縁日の広場、地面の絵：東の屋台、地面の絵：社の森、部品3：屋台と石の物、部品4：大きな屋台とやぐら、部品5：小さな物と草木
- **AH. 横向きの屋台と、頭の上の提灯のひも（段階275）**（2 枚）：部品6：横向き・角の屋台、部品7：頭の上の提灯のひも
- **AI. 案3：入口の地面の絵と、屋台の種類（段階276）**（4 枚）：地面の絵：入口（案3）、部品8：屋台の種類（正面）、部品9：屋台の裏（いろいろ）、部品10：通りの暮らしの物
- **AJ. 横向きの屋台（作り直し。段階277）**（1 枚）：部品11：横向きの屋台
- **AK. 案3：東の屋台の地面の絵（段階279）**（1 枚）：地面の絵：東の屋台（案3）
- **AL. 探索の地図に立つ写しの人（二頭身。段階280）**（1 枚）：写しの人の二頭身（6人）
- **AM. 案3：縁日の広場の地面の絵（段階282）**（1 枚）：地面の絵：縁日の広場（案3）
- **AN. 祭りのにぎわい：通行人と盆踊り（段階283）**（2 枚）：通行人の二頭身（12人）、盆踊りの踊り手（二頭身・8人）
- **AO. 案3：屋台の裏通りの地面の絵（段階288）**（1 枚）：地面の絵：屋台の裏通り（案3）
- **AP. 地面も部品で組む試し：裏通りの部品の箱（段階291）**（6 枚）：部品の箱1：地面の下敷き（つなぎ目の出ない模様）、1-2 の写しの人の二頭身：自転車屋の主人、部品の箱：商店街の上にかかる物（門・提灯のひも・のぼり）、部品：提灯のひも（長く、提灯を小さく）、部品の箱2：地面に貼る物、部品の箱3：裏通りの縁の部品
- **AQ. 思い出の一枚：新しい1-1 の4枚（段階301）**（5 枚）：思い出の一枚：鳥居の前、思い出の一枚：やぐらの陰、思い出の一枚：屋台の裏の囲い、思い出の一枚：池のほとり、思い出の一枚：最後の一枚（4枚そろえた人だけ）
- **AR. 新しい1-2：地面の絵6枚と、昭和の商店街の部品の箱3枚（段階306）**（2 枚）：地面の絵：商店街の入口（店も描き込む）、地面の絵：商店街の入口から、張り出した物を消す
- **W. 拠点のメニューの絵（段階226・227）**（6 枚）：砂の底（横長の帯）、星図・武器・ライブラリ・交換所・落とし物（縦長）。ムーブメント・アルバム・編成・町の小話の縦長は、今の横長の絵を使い回すと決めたので作らない（2026-11-17 開発者と）
- **X. 寄り道の町の人と寄り道のタイル**（4 枚。2026-11-17）：五郎（八百屋の主人）、善次（時計屋の常連）、初江（駄菓子屋のおばあさん）、拠点のタイル「寄り道」（縦長）
