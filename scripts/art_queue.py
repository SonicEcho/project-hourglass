"""絵の「そのまま貼る一覧」（docs/ART_QUEUE.md）を作る（2026-10-25。ChatGPT Plus で、待っている絵をまとめて作るため）。

使い方: python3 scripts/art_queue.py
  指示文の元は docs/ART.md（頭の文・決まり）。ここに、まだ指示文のなかった3章の人・敵・部屋・背景を足し、
  1枚ごとに「頭の文＋本文＋締めの文」をつないだ形で書き出す。ART.md を直したら、ここも合わせて作り直す
"""

STYLE = 'Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.'
STYLE_ENEMY = 'Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting. No text, no watermark, no signature.'

P = 'public/assets/portraits/'
REF_TEEN = P + 'akari_smile.webp'
REF_CHILD = P + 'young_akari_smile.webp'


def portrait(face, body, child=False):
    ref = 'the attached reference portrait of the little girl in the yukata, with the same childlike proportions' if child else 'the attached reference portrait of the girl in the cardigan'
    return f'''{STYLE}

Chest-up character portrait for visual-novel style dialogue scenes. Vertical 2:3 image. Front view, facing the viewer, {face}.
Framing: from just above the top of the head down to mid-chest. The head sits in the upper third of the image. Use exactly the same framing, size and camera distance as {ref}.
Pose: both arms relaxed down at the sides, hands outside the frame. No props.
Background: plain pure white, no shadow, no gradient.
{body}'''


def background(scene):
    return f'''{STYLE}

Background art for a visual novel dialogue scene. Vertical 9:16 image. No people.
{scene}
Keep the lower third of the image simple, because a dialogue box will cover it. Absolutely no letters or text anywhere: signs, posters and labels are blank or have simple patterns only.'''


def enemy(era, body, boss=False):
    big = 'A large boss monster, filling most of the image. ' if boss else ''
    return f'''{STYLE_ENEMY}

Enemy art for a turn-based mobile JRPG battle screen. Square 1:1 image. A single creature, full body, centered, front three-quarter view, plain pure white background, no shadow, no ground. Match the art style of the attached enemy art exactly.
It is a "sandstorm": a monster born from a stolen happy memory that is wearing away. Its body is made of the objects below, partly dissolving into black-and-white TV static noise and drifting grains of sand at the edges, with a few colors of its era ({era}). Eerie but not gory, readable as a small silhouette on a phone screen.
Use a few large, clearly recognizable objects rather than many small ones, so each object's shape reads clearly at a glance.
{big}Body: {body}'''


EDGE = {'top': ('top', 'width'), 'bottom': ('bottom', 'width'), 'left': ('left', 'height'), 'right': ('right', 'height')}


def room(scene, exits, tall, closed='walls, buildings, fences or trees'):
    size = 'Vertical image (1024×1536).' if tall else 'Square 1:1 image (1024×1024).'
    edges = ' '.join(f'An opening at the center of the {s} edge, one sixth of the image {EDGE[s][1]} wide, leading out of the image.' for s in exits)
    return f'''{STYLE}

Top-down map illustration for a mobile RPG exploration scene. {size} A nearly overhead view with only a slight tilt, flat projection without strong perspective, so a square grid can be laid over it. No people and no characters.
{scene}
{edges} All other edges are closed by {closed}.
Follow the attached layout sketch exactly: light areas are walkable ground, dark areas are buildings and obstacles, blue marks the openings. Walkable areas must be clearly distinguishable from non-walkable objects. Absolutely no letters or text anywhere: signs, banners and posters are blank or have simple patterns only.'''


ITEMS = []  # (章の見出し, [(番号, 名前, 添付, 保存名, 指示文, メモ)])

# 届いてゲームに入れた絵（保存名）。一覧では見出しに「済」を付ける
DONE = {'parts_a22_curtain_col.png', 'parts_a22_chairs_green.png', 'parts_a22_chairs.png', 'parts_a22_gym.png', 'parts_a22_haunted.png', 'parts_a22_bikes.png', 'parts_a22_stalls.png', 'parts_a22_school.png', 'ground_a22_gym.png', 'ground_a22_classroom.png', 'ground_a22_corridor.png', 'ground_a22_bikes.png', 'ground_a22_courtyard.png', 'ground_a22_gate.png', 'parts_a21_factory_open.png', 'photo_m21_last.png', 'photo_m21_loupe.png', 'photo_m21_yutanpo.png', 'photo_m21_bandai.png', 'photo_m21_run.png', 'talkers_a21_chibi.png', 'crowd_a21_chibi.png', 'parts_a21_props.png', 'parts_a21_factory.png', 'parts_a21_yard.png', 'parts_a21_backs.png', 'parts_a21_fronts.png', 'ground_a21_factory.png', 'ground_a21_gate.png', 'ground_a21_yard.png', 'ground_a21_bath.png', 'ground_a21_alley.png', 'ground_a21_sento.png', 'talker_a12_bikeshop.png', 'parts_a12_lanterns.png', 'parts_a12_over.png', 'ground_a12_gate_clean.png', 'ground_a12_gate.png', 'photo_m_last.png', 'photo_m_gate.png', 'photo_m_yagura.png', 'photo_m_shooting.png', 'photo_m_pond.png', 'kit_lane_ground.png', 'kit_lane_decals.png', 'kit_lane_edges.png', 'ground3_fest2_lane.png', 'crowd_chibi.png', 'bon_dancers.png', 'ground3_fest2_plaza.png', 'talkers_chibi.png', 'ground3_fest2_east.png', 'parts_stalls_side.png', 'ground3_fest2_gate.png', 'parts_stalls_front.png', 'parts_stalls_back.png', 'parts_street.png', 'parts_fest_d.png', 'parts_fest_e.png', 'ground_fest2_gate.png', 'ground_fest2_lane.png', 'ground_fest2_plaza.png', 'ground_fest2_east.png', 'ground_fest2_woods.png', 'parts_fest_a.png', 'parts_fest_b.png', 'parts_fest_c.png', 'ground_fest2_backyard.png', 'parts_backyard1.png', 'parts_backyard2.png', 'a11_props1.png', 'a11_props2.png', 'a11_props3.png', 'a11_torii.png', 'map_fest2_gate.png', 'map_fest2_woods.png', 'map_fest2_backyard.png', 'map_fest2_lane.png', 'map_fest2_east.png', 'walk_hero.png', 'walk_akari.png', 'walk_mio.png', 'walk_sayoko.png', 'walk_hayase.png', 'dig_hero.png', 'dig_akari.png', 'dig_mio.png', 'dig_sayoko.png', 'dig_hayase.png', 'sayoko_sheet.png', 'sayoko_smile.png', 'chiyo_smile.png', 'noboru_smile.png', 'past_chiyo_smile.png', 'past_kiku_normal.png', 'past_noboru_smile.png', 'shiori_smile.png', 'toya_smile.png', 'past_shiori_smile.png', 'past_toya_smile.png', 'past_koji_normal.png', 'past_masaru_smile.png', 'masaru_smile.png', 'sumi_smile.png', 'past_sumi_smile.png', 'daichi_smile.png', 'saki_smile.png', 'gear_noise.png', 'screw_noise.png', 'tube_noise.png', 'abacus_noise.png', 'lathe_boss.png', 'flip_phone_noise.png', 'sticker_noise.png', 'boombox_noise.png', 'metronome_noise.png', 'amp_boss.png', 'ball_noise.png', 'pet_noise.png', 'megaphone_noise.png', 'jug_noise.png', 'scoreboard_boss.png', 'fan_noise.png', 'coil_noise.png', 'radio_noise.png', 'table_noise.png', 'postbox_noise.png', 'train_boss.png', 'lantern_noise.png', 'pinwheel_noise.png', 'candy_noise.png', 'phonograph_noise.png', 'yagura_boss.png', 'earphone_noise.png', 'selfie_noise.png', 'tapioca_noise.png', 'diploma_noise.png', 'yosegaki_noise.png', 'crossing_boss.png', 'map_fest_woods.png', 'map_fest_backyard.png', 'map_fest_east.png', 'map_fest_west.png', 'map_fest_gate.png', 'map_showa_alley.png', 'map_showa_lane.png', 'map_showa_hill.png', 'map_school_courtyard.png', 'map_school_bikes.png', 'map_school_classroom.png', 'map_school_corridor.png', 'map_school_gym.png', 'map_riverside_levee.png', 'map_riverside_bank.png', 'map_riverside_bench.png', 'map_riverside_diamond.png', 'map_riverside_shed.png', 'map_riverside_stand.png', 'map_archive_corridor.png', 'map_archive_reading.png', 'map_archive_vault.png', 'map_archive_stacks.png', 'map_village_station.png', 'map_village_paddy.png', 'map_village_shrine.png', 'map_village_house.png', 'map_village_river.png', 'map_village_platform.png', 'map_grad_slope.png', 'map_grad_gym_back.png', 'map_grad_street.png', 'map_grad_levee.png', 'map_grad_crossing.png', 'map_matsuri_torii.png', 'map_matsuri_stalls.png', 'map_matsuri_yagura.png', 'map_matsuri_edge.png', 'bg_home_tv_dark.png', 'bg_school_festival.png', 'bg_village_1966.png', 'bg_village_dusk.png', 'bg_care_home.png', 'bg_care_home_rain.png', 'bg_station_now.png', 'bg_school_fair.png', 'bg_taisho_festival.png', 'bg_taisho_edge.png', 'bg_shrine_now.png', 'bg_grad_2019.png', 'bg_grad_dusk.png', 'bg_crossing_now.png', 'cg_pinch_hit.png', 'snap_sword.png', 'snap_heavyBlow.png', 'snap_iceChip.png', 'snap_thunderChip.png', 'snap_wideShot.png', 'snap_recover.png', 'snap_quickStep.png', 'snap_search.png', 'snap_breakArm.png', 'snap_draw.png', 'snap_joker.png', 'snap_encore.png', 'snap_pinchHitter.png', 'snap_fireChip.png', 'mio_serious.png', 'mio_surprised.png', 'mio_thinking.png', 'mio_worried.png', 'mio_laugh.png', 'mio_pout.png', 'mio_frustrated.png', 'mio_wry.png', 'mio_shy.png', 'mio_teary.png', 'sayoko_thinking.png', 'sayoko_surprised.png', 'sayoko_serious.png', 'sayoko_laugh.png', 'sayoko_normal.png', 'sayoko_shy.png', 'sayoko_lonely.png', 'sayoko_teary.png', 'akari_tearful.png', 'hero_thinking.png', 'hayase_sheet.png', 'hayase_sheet_draft.png', 'tile_hunt.png', 'tile_growth.png', 'tile_weapon.png', 'tile_navi.png', 'tile_album.png', 'tile_party.png', 'tile_exchange.png', 'tile_lost.png', 'tile_talks.png', 'mio_blink_src_smile.png', 'mio_blink_src_serious.png', 'mio_blink_src_surprised.png', 'mio_blink_src_thinking.png', 'mio_blink_src_worried.png', 'mio_blink_src_pout.png', 'mio_blink_src_frustrated.png', 'mio_blink_src_wry.png', 'mio_blink_src_shy.png', 'mio_blink_src_teary.png', 'map_school_gate.png', 'taichi_normal.png', 'taichi_sullen.png', 'taichi_tearful.png', 'taichi_thinking.png', 'taichi_surprised.png', 'taichi_smile.png', 'past_taichi_normal.png', 'past_taichi_smile.png', 'past_taichi_tearful.png', 'past_taichi_serious.png', 'past_taichi_angry.png', 'past_taichi_surprised.png', 'past_taichi_sullen.png', 'past_grandpa_normal.png', 'past_grandpa_angry.png', 'hayase_normal.png', 'hayase_thinking.png', 'hayase_wry.png', 'hayase_surprised.png', 'hayase_angry.png', 'hayase_teary.png', 'bugcage_noise.png', 'watermelon_noise.png', 'firework_noise.png', 'watergun_noise.png', 'jizo_noise.png', 'river_boss.png', 'yoyo_noise.png', 'pager_noise.png', 'paperballoon_noise.png', 'cuckoo_noise.png', 'wreath_noise.png', 'shutter_boss.png', 'map_summer_garden.png', 'map_summer_shed.png', 'map_summer_ridge.png', 'map_summer_canal.png', 'map_summer_shallows.png', 'map_opening_shop.png', 'goro_smile.png', 'zenji_smile.png', 'tome_smile.png', 'tile_side_tall.png', 'daichi_smile_v2.png', 'saki_smile_v2.png', 'sayoko_western_shy.png', 'sayoko_western_surprised.png', 'sayoko_western_smile.png', 'toya_blink_src.png', 'toya_talk_src.png', 'shiori_blink_src.png', 'shiori_talk_src.png', 'snap_digZanzo.png', 'snap_digUtakata.png', 'snap_digKaiso.png', 'goro_troubled.png', 'goro_surprised.png', 'goro_shy.png', 'goro_teary.png', 'zenji_shy.png', 'zenji_surprised.png', 'tome_gentle.png', 'tome_troubled.png', 'tome_surprised.png', 'zenji_gentle.png', 'past_jin_normal.png', 'past_shizue_smile.png', 'past_toshio_normal.png', 'past_jin_surprised.png', 'past_jin_serious.png', 'past_jin_troubled.png', 'past_shizue_surprised.png', 'past_shizue_laugh.png', 'past_shizue_thinking.png', 'past_shizue_gentle.png', 'past_shizue_teary.png', 'past_shizue_shy.png', 'past_shizue_awkward.png', 'hayase_blink_src_normal.png', 'hayase_blink_src_thinking.png', 'hayase_blink_src_wry.png', 'hayase_blink_src_surprised.png', 'hayase_blink_src_angry.png', 'hayase_blink_src_teary.png', 'hayase_talk_src_normal.png', 'hayase_talk_src_thinking.png', 'hayase_talk_src_wry.png', 'isamu_smile.png', 'isamu_lonely.png', 'isamu_thinking.png', 'isamu_surprised.png', 'isamu_teary.png', 'petra_serious.png', 'petra_troubled.png', 'petra_surprised.png', 'petra_smile.png', 'shiori_normal.png', 'shiori_awkward.png', 'shiori_surprised.png', 'shiori_thinking.png', 'shiori_wry.png', 'shiori_gentle.png', 'shiori_lonely.png', 'shiori_laugh.png', 'shiori_troubled.png', 'shiori_flustered.png', 'koji_wry.png', 'koji_thinking.png', 'koji_lonely.png', 'koji_normal.png', 'koji_surprised.png', 'chiyo_gentle.png', 'chiyo_normal.png', 'chiyo_lonely.png', 'chiyo_thinking.png', 'chiyo_surprised.png', 'chiyo_wry.png', 'chiyo_sad.png', 'chiyo_teary.png', 'chiyo_serious.png', 'kenta_wry.png', 'kenta_lonely.png', 'kenta_thinking.png', 'kenta_shy.png', 'kenta_surprised.png', 'kenta_teary.png', 'kenta_laugh.png', 'kai_normal.png', 'kai_scornful.png', 'past_toya_normal.png', 'past_chiyo_normal.png', 'past_chiyo_crying.png', 'past_chiyo_pout.png', 'past_chiyo_serious.png', 'past_chiyo_surprised.png', 'past_kiku_teary.png', 'past_shiori_normal.png', 'past_shiori_pout.png', 'past_shiori_serious.png', 'past_kenta_teary.png', 'masaru_normal.png', 'masaru_wry.png', 'masaru_surprised.png', 'masaru_lonely.png', 'noboru_normal.png', 'noboru_thinking.png', 'noboru_lonely.png', 'noboru_awkward.png', 'noboru_wry.png', 'noboru_shy.png', 'noboru_surprised.png', 'toya_normal.png', 'toya_surprised.png', 'toya_awkward.png', 'toya_thinking.png', 'toya_wry.png', 'toya_gentle.png', 'toya_serious.png', 'toya_laugh.png', 'past_koji_surprised.png', 'past_koji_teary.png', 'hinano_lonely.png', 'hinano_surprised.png', 'hinano_pout.png', 'hinano_troubled.png', 'hinano_gentle.png', 'sumi_lonely.png', 'sumi_thinking.png', 'sumi_surprised.png', 'sumi_normal.png', 'shigeru_normal.png', 'shigeru_lonely.png', 'shigeru_surprised.png', 'shigeru_wry.png', 'shigeru_thinking.png', 'saki_surprised.png', 'saki_thinking.png', 'saki_lonely.png', 'saki_wry.png', 'saki_gentle.png', 'past_isamu_teary.png', 'isamu_blink_src.png', 'isamu_talk_src.png', 'petra_blink_src.png', 'petra_talk_src.png', 'koji_blink_src.png', 'koji_talk_src.png', 'chiyo_blink_src.png', 'chiyo_talk_src.png', 'kai_talk_src.png', 'taichi_blink_src.png', 'taichi_talk_src.png', 'past_toya_blink_src.png', 'past_toya_talk_src.png', 'past_chiyo_blink_src.png', 'past_chiyo_talk_src.png', 'past_kiku_blink_src.png', 'past_kiku_talk_src.png', 'past_shiori_blink_src.png', 'past_kenta_blink_src.png', 'saki_blink_src.png', 'saki_talk_src.png', 'past_kenta_talk_src.png', 'masaru_blink_src.png', 'masaru_talk_src.png', 'noboru_blink_src.png', 'noboru_talk_src.png', 'past_taichi_blink_src.png', 'past_taichi_talk_src.png', 'past_masaru_blink_src.png', 'past_koji_blink_src.png', 'past_koji_talk_src.png', 'hinano_blink_src.png', 'hinano_talk_src.png', 'noa_blink_src.png', 'noa_talk_src.png', 'sumi_blink_src.png', 'sumi_talk_src.png', 'shigeru_blink_src.png', 'shigeru_talk_src.png', 'past_genzo_blink_src.png', 'past_genzo_talk_src.png'}


def section(title, note=''):
    ITEMS.append((title, note, []))


def add(name, attach, save, prompt, memo=''):
    ITEMS[-1][2].append((name, attach, save, prompt, memo))


# ---- A. 小夜子 ----
section('A. 小夜子（ヒロイン）', '見た目はまだ決まっていない。下の設定画の文は、脚本（`docs/script/3-matsuri.md` の 2.：大正10年の夏、16歳、旧家の娘、浴衣に赤い鼻緒の下駄、月の形の簪）から書いたたたき台。設定画を見て、髪・浴衣の色・柄を決めてから、胸から上の1枚を作る')
add('小夜子の設定画', [REF_TEEN], 'sayoko_sheet.png', f'''{STYLE}

Character design sheet of an original anime-style girl for a mobile turn-based JRPG, full body front view, standing in a graceful pose, plain off-white background, clean lineart with soft cel shading, teenage proportions about 6.5 heads tall. Same art style as the attached reference portrait.
Character: Sayoko, a 16-year-old daughter of an old, strict family in a Japanese town in the summer of 1921 (Taisho era), who has secretly slipped out alone to the summer shrine festival on her first free night. Graceful and polite, with a slightly old-fashioned elegance, but bursting with curiosity, a playful sparkle in her eyes. Underneath, a quiet sadness, as if she has already accepted that her night will end.
Hair: long straight black hair, half-up and pinned with a small silver hairpin shaped like a crescent moon, the rest falling down her back, neat blunt bangs.
Eyes: large dark eyes with a soft reddish-brown tint, long lashes.
Outfit: a deep indigo summer yukata with a pattern of white bellflowers (kikyo) and a few pale glowing fireflies, a crimson obi, wooden geta sandals with bright red straps (hanao), a small drawstring pouch (kinchaku) on her wrist. Everything appropriate for the Taisho era, no modern items.
Color palette: hair #1E1A24, yukata #24305A, flowers #F2F0E6, obi #B8323C, red straps #D23A3A, moon hairpin #D8DCE8, skin #F6E0CF.
Additional views on the same sheet: back view, 4 facial expressions (gentle smile, curious wide-eyed delight, quiet lonely smile, surprised), close-up of the crescent moon hairpin.
Absolutely no letters, numbers or text anywhere.''', '気に入るまで作り直してよい。決まったら、この設定画を下の1枚に添付する')
add('小夜子の胸から上の基本の1枚（微笑み）', ['sayoko_sheet.png（上で決めた設定画）', REF_TEEN], 'sayoko_smile.png',
    portrait('a gentle, graceful smile', 'Character: Sayoko. Keep her design exactly as in the attached character sheet: long straight black hair half-up with a small silver crescent moon hairpin, blunt bangs, large dark eyes with a soft reddish-brown tint, a deep indigo yukata with white bellflowers and a crimson obi.'),
    '表情違い（笑顔・通常・考える・驚き・真剣・さみしげ・照れ・泣き笑い）は Gemini で（`docs/ART.md` の 5-3 の 14）')

# ---- B. 3章の人 ----
section('B. 3章の人', '「写し」の人は、ゲームの中でセピアに色を付けるので、ふつうの色で作る。見本は構図をそろえるため（大人・中高生はあかりの笑顔、子どもは子どものあかり）')
B = [
    ('千代（今75歳。ひだまり荘）', 'a gentle, refined smile', 'Character: Chiyo, a 75-year-old Japanese woman living in a small care home in a quiet regional town. Elegant and polite, a warm but slightly lonely smile. Short soft white hair neatly permed, small gold-rimmed glasses, a pale lavender knitted cardigan over a cream blouse, a thin silver chain. She once worked in a Tokyo electronics factory at fifteen; her hands are small and careful.', False, 'chiyo_smile.png'),
    ('昇平（今68歳。千代の弟）', 'an easygoing, warm grin', 'Character: Noboru, a 68-year-old Japanese man from a mountain farming village, Chiyo\'s younger brother, visiting the town. Sun-tanned, weathered face, short gray crew-cut hair, kind crinkled eyes, a slightly gap-toothed grin. A faded checked work shirt with rolled sleeves under a plain gray vest. Laid-back and unhurried, a simple countryman.', False, 'noboru_smile.png'),
    ('写しの千代（昭和41年、15歳）', 'a bright, slightly forced cheerful smile', 'Character: young Chiyo, a 15-year-old Japanese girl in the summer of 1966, coming home to her mountain village for the first time after starting factory work in Tokyo. Keep a face that could grow into a gentle, refined old woman. Black hair in two short braids, a crisp white short-sleeve blouse, a navy skirt. She acts cheerful and grown-up, but her eyes are a little homesick.', False, 'past_chiyo_smile.png'),
    ('写しの菊（千代と昇平の母。昭和41年、40歳くらい）', 'a calm, quiet expression with her mouth firmly closed', 'Character: Kiku, a Japanese farming woman around 40 in the summer of 1966, a widow who works her mountain fields alone. Sun-tanned skin, strong hands, black hair tied back tightly under a faded indigo cotton head scarf (tenugui), a dark indigo work kimono top with tied-back sleeves. Few words and blunt manners, but deep, steady eyes that care.', False, 'past_kiku_normal.png'),
    ('写しの昇平（昭和41年、8歳）', 'a huge excited grin', 'Character: young Noboru, an 8-year-old Japanese village boy in the summer of 1966, overjoyed that his big sister is coming home. Very short buzz-cut black hair, sun-tanned skin, a scraped nose, a plain white sleeveless undershirt (running shirt) and a straw hat hanging on his back.', True, 'past_noboru_smile.png'),
    ('しおり（今22歳。印刷会社の一年目）', 'a bright, slightly flustered smile', 'Character: Shiori, a 22-year-old Japanese woman in her first year at a small local printing company in a quiet regional town. Short neat dark-brown bob with one side tucked behind her ear, lively eyes, a talkative, quick face. A light beige cardigan over a white collared blouse, a plain staff lanyard (blank card, no letters).', False, 'shiori_smile.png'),
    ('とうや（今22歳。鉄道の保線の仕事）', 'a calm, easygoing smile', 'Character: Toya, a 22-year-old Japanese man who works on railway track maintenance. Slightly messy black hair, sleepy relaxed eyes, a gentle, laid-back face. A dark navy work jacket with a reflective stripe over a gray T-shirt, no logos. The kind of person who listens to the end before he speaks.', False, 'toya_smile.png'),
    ('写しのしおり（平成31年3月、15歳）', 'a teasing smile, trying to hide that she is embarrassed', 'Character: young Shiori, a 15-year-old Japanese middle school girl on her graduation day in March 2019, the same person as the 22-year-old office worker. Short dark-brown hair, a navy sailor-style school uniform with a red scarf, a small corsage of paper flowers with a ribbon pinned on her chest (graduation). Sharp-tongued to hide her shyness.', False, 'past_shiori_smile.png'),
    ('写しのとうや（平成31年3月、15歳）', 'a soft, easygoing smile', 'Character: young Toya, a 15-year-old Japanese middle school boy on his graduation day in March 2019. Slightly messy black hair, relaxed eyes. A black gakuran school uniform whose buttons were almost all taken by younger students as keepsakes; only the second button from the top is still there. A corsage of paper flowers on his chest, one white earbud cable hanging from his collar.', False, 'past_toya_smile.png'),
]
for name, face, body, child, save in B:
    add(name, [REF_CHILD if child else REF_TEEN], save, portrait(face, body, child))

# ---- C. 2章の残りの人 ----
section('C. 2章の残りの人', '写しの浩二・写しの正雄は、浩二の立ち絵も添付する（顔を似せるため）')
C = [
    ('写しの浩二（平成10年、12歳）', [REF_CHILD, P + 'koji_smile.webp'], 'past_koji_normal.png', 'a nervous, unsure face, biting his lip', 'Character: young Koji, the same man as the attached adult portrait but 28 years earlier: a 12-year-old boy on a little league baseball team in the summer of 1998, always on the bench. Keep the same face features so he is clearly the same person. Short black hair, a slightly dirty white baseball uniform with navy trim that is a little too big for him, a baseball cap. No letters or numbers on the uniform or cap.', True),
    ('写しの正雄（平成10年、40代。浩二の父）', [REF_TEEN, P + 'koji_smile.webp'], 'past_masaru_smile.png', 'a big, warm, proud smile', 'Character: Masaru, Koji\'s father, a Japanese man in his 40s in the summer of 1998, a cheerful working dad watching his son\'s little league game. A face that resembles the attached portrait (his son as an adult), sun-tanned skin, short black hair, a faded polo shirt with a towel around his neck. No letters or logos.', False),
    ('正雄（今70歳くらい。浩二の父）', [REF_TEEN, 'past_masaru_smile.png（上で作った絵）'], 'masaru_smile.png', 'a loud, cheerful grin', 'Character: Masaru, the same man as the attached portrait but about 28 years later: a Japanese man around 70, retired, who still comes to the riverside little league field every day with a plastic megaphone. Keep the same face features so he is clearly the same person. Short white hair, deep laugh lines, sun-tanned skin, a faded baseball cap pushed back, a light windbreaker. No letters or logos.', False),
    ('寿美（今77歳。銭湯「松の湯」の女将）', [REF_TEEN], 'sumi_smile.png', 'a warm, cheerful smile', 'Character: Sumi, a 77-year-old Japanese woman who runs an old public bathhouse in a quiet regional town. Small and spry, gray hair tied in a low bun with a white hand towel (tenugui) over it, a white kappogi apron-smock over a dark kimono, bright energetic eyes.', False),
    ('写しの寿美（昭和44年、22歳。番台の娘）', [REF_TEEN, 'sumi_smile.png（上で作った絵）'], 'past_sumi_smile.png', 'a bright, lively smile', 'Character: young Sumi, the same woman as the attached portrait but 57 years earlier: a 22-year-old daughter of a public bathhouse in the winter of 1969. Keep the same face features so she is clearly the same person. Black hair tied back under a white hand towel, rosy cheeks from the cold, a simple striped kimono with a dark half-coat (hanten).', False),
    ('だいち（今37歳。けんたのバンドのドラム）', [REF_TEEN, P + 'kenta_smile.webp'], 'daichi_smile.png', 'a friendly, slightly awkward smile', 'Character: Daichi, a 37-year-old Japanese salesman, the former drummer of a high school band. Short neat black hair, a broad friendly face, a dark gray business suit with a loosened tie. Same art style and framing as the attached portrait of his old bandmate.', False),
    ('さき（今37歳。けんたのバンドのベース）', [REF_TEEN, P + 'kenta_smile.webp'], 'saki_smile.png', 'a confident, warm smile', 'Character: Saki, a 37-year-old Japanese woman, the former bassist of a high school band, now a working mother. Shoulder-length wavy dark-brown hair, sharp but kind eyes, a soft gray cardigan over a simple dark top, small earrings. Teasing and straightforward. Same art style and framing as the attached portrait of her old bandmate.', False),
]
for name, att, save, face, body, child in C:
    add(name, att, save, portrait(face, body, child))

# ---- D. 敵 ----
section('D. 敵', '毎回、ブリキノイズの絵（`public/assets/enemies/tin_noise.webp`）を絵柄の見本として添付する。白い背景のまま送ってくれればよい（抜くのは Claude が `scripts/cutout_white.py` で行う）。ぬしは、部位がはっきり見えるように頼んでいる')
SHOWA = 'sepia, faded green and orange'
HEISEI = 'bright pastel and light blue'
TAISHO = 'deep indigo night, lantern red and old gold'
D = [
    ('2-1 歯車ノイズ', SHOWA, 'a lump of gears and mainsprings grinding against each other without meshing, charging forward', False, 'gear_noise.png'),
    ('2-1 ネジノイズ', SHOWA, 'a fast swarm of screws, nuts and bolts', False, 'screw_noise.png'),
    ('2-1 真空管ノイズ', SHOWA, 'an old vacuum-tube radio collapsing into noise, glowing tubes crackling with electricity', False, 'tube_noise.png'),
    ('2-1 そろばんノイズ', SHOWA, 'a wooden abacus whose beads fly apart and float around it like a shield', False, 'abacus_noise.png'),
    ('2-1 旋盤のぬし（ボス）', SHOWA, 'a vortex of an old lathe, leather belts and metal shavings, a tool post like a blade, a small glowing brass gear at its center', True, 'lathe_boss.png'),
    ('2-2 ガラケーノイズ', HEISEI, 'a flock of old flip phones with antennas, screens flashing and ringing', False, 'flip_phone_noise.png'),
    ('2-2 写真シールノイズ', HEISEI, 'a swarm of small photo stickers peeling off and fluttering, decorated with sparkles and hearts (no faces, no letters)', False, 'sticker_noise.png'),
    ('2-2 ラジカセノイズ', HEISEI, 'a boombox with cassette tapes unspooling around it like ribbons, speakers blasting', False, 'boombox_noise.png'),
    ('2-2 メトロノームノイズ', HEISEI, 'a wooden metronome whose pendulum swings so fast it blurs', False, 'metronome_noise.png'),
    ('2-2 アンプのぬし（ボス）', HEISEI, 'a tower of guitar amplifiers and speakers wrapped in tangled cables, one broken guitar string whipping around', True, 'amp_boss.png'),
    ('2-3 ボールノイズ', HEISEI, 'a fast swarm of baseballs with red stitches', False, 'ball_noise.png'),
    ('2-3 電子ペットノイズ', HEISEI, 'a small egg-shaped handheld digital pet toy with a tiny pixel creature on its screen (no logos)', False, 'pet_noise.png'),
    ('2-3 メガホンノイズ', HEISEI, 'a cluster of plastic cheering megaphones whose cheers have turned into angry roars', False, 'megaphone_noise.png'),
    ('2-3 水筒ノイズ', HEISEI, 'a big sports water jug and ice water splashing around it', False, 'jug_noise.png'),
    ('2-3 スコアボードのぬし（ボス）', HEISEI, 'a giant made of a wooden scoreboard, a backstop net and hundreds of megaphones, its score panels spinning endlessly (blank panels, no numbers)', True, 'scoreboard_boss.png'),
    ('3-1 扇風機ノイズ', SHOWA, 'an old electric fan from the 1960s with chipped blades, spinning so fast it whips up wind', False, 'fan_noise.png'),
    ('3-1 蚊取り線香ノイズ', SHOWA, 'a large green mosquito coil smoldering in a pig-shaped ceramic holder, its smoke curling into a spiral body with glowing embers', False, 'coil_noise.png'),
    ('3-1 トランジスタラジオノイズ', SHOWA, 'a small 1960s transistor radio with a round speaker grille and a tuning dial, its telescopic antenna whipping around, crackling static spilling out', False, 'radio_noise.png'),
    ('3-1 ちゃぶ台ノイズ', SHOWA, 'a round low wooden dining table (chabudai) with one broken leg, flipped on its side, teacups and rice bowls flying around it', False, 'table_noise.png'),
    ('3-1 郵便ポストノイズ（番人）', SHOWA, 'a classic red cylindrical Japanese post box, its shape crumbling, envelopes of money sent home spilling out of its slot like a tongue (blank envelopes, no letters)', False, 'postbox_noise.png'),
    ('3-1 汽車のぬし（ボス）', SHOWA, 'a huge black steam locomotive turning into a shadow of smoke and iron wheels, blocking a country station platform. Two clearly visible parts: a tall smokestack (chimney) at the upper left billowing thick black smoke, and big red-spoked iron driving wheels at the lower right', True, 'train_boss.png'),
    ('祭りの夜 提灯ノイズ', TAISHO, 'a cluster of torn red paper lanterns, their flames flickering through the holes', False, 'lantern_noise.png'),
    ('祭りの夜 風車ノイズ', TAISHO, 'a bunch of colorful paper pinwheels on bamboo sticks, spinning endlessly into a whirlwind', False, 'pinwheel_noise.png'),
    ('祭りの夜 飴細工ノイズ', TAISHO, 'a delicate amber candy sculpture of a crane, half melted and dripping, on a wooden stick', False, 'candy_noise.png'),
    ('祭りの夜 蓄音機ノイズ', TAISHO, 'an old gramophone with a large brass horn, a record spinning and skipping, musical notes made of sand pouring out (no letters)', False, 'phonograph_noise.png'),
    ('祭りの夜 やぐらのぬし（ボス）', TAISHO, 'a giant tangle of a bon-odori festival tower (yagura), a big taiko drum and hundreds of paper lanterns, a hundred years of wear. Two clearly visible parts: a huge taiko drum at the upper center, and a thick rope strung with glowing lanterns across the lower right', True, 'yagura_boss.png'),
    ('3-2 イヤホンノイズ', HEISEI, 'a long tangle of white wired earphone cables coiling like snakes, two earbuds at the ends like heads', False, 'earphone_noise.png'),
    ('3-2 自撮り棒ノイズ', HEISEI, 'an extending selfie stick bending wildly, a smartphone with a cracked screen at its tip (blank screen, no logos)', False, 'selfie_noise.png'),
    ('3-2 タピオカノイズ', HEISEI, 'a big clear plastic cup of tapioca milk tea with a thick straw, wobbly black tapioca pearls bouncing out', False, 'tapioca_noise.png'),
    ('3-2 卒業証書の筒ノイズ', HEISEI, 'a black cylindrical diploma tube with its lid popped off, white paper sheets pouring out like a storm (blank paper, no letters)', False, 'diploma_noise.png'),
    ('3-2 寄せ書きの色紙ノイズ（番人）', HEISEI, 'dozens of square autograph boards (shikishi) swirling and overlapping, covered in colorful doodles and hearts (no readable letters)', False, 'yosegaki_noise.png'),
    ('3-2 踏切のぬし（ボス）', HEISEI, 'a giant made of railroad crossing signals, dozens of flashing red warning lights stacked on top of each other, and many black-and-yellow crossing gate arms stretching out and never rising. Two clearly visible parts: the cluster of warning lights with a crossing bell at the upper center, and the long crossing gate arms reaching out to the lower left', True, 'crossing_boss.png'),
]
for name, era, body, boss, save in D:
    add(name, ['public/assets/enemies/tin_noise.webp'], save, enemy(era, body, boss))

# ---- E. 部屋の地図 ----
section('E. 部屋の地図', '毎回、その部屋の配置の下絵（`docs/sketches/room_layouts/room_<部屋>.png`）と、絵柄の見本の地図を添付する。下絵の明るい所が歩ける所。1-1 は縁日の地図、1-2 は商店街の地図、2-2 以降は、その区画で最初にできた部屋の絵を見本にする（なければ縁日の地図）')
M = 'public/assets/maps/'
L = 'docs/sketches/room_layouts/'
FEST = 'at summer dusk in the late Heisei era, warm lantern light'
E = [
    ('1-1 参道の入口', 'fest_gate', M + 'festival.webp', f'Scene: the entrance approach of a small Japanese shrine festival {FEST}, a red torii gate at the bottom, festival stalls with striped awnings and paper lanterns along both sides of the stone-paved approach.', ['top', 'left'], False),
    ('1-1 屋台の裏', 'fest_backyard', M + 'festival.webp', f'Scene: the backyard behind festival stalls {FEST}: stacked lantern boxes, a small generator, cables on the ground, plastic crates and a water tank, a narrow dead end at the top left.', ['right'], False),
    ('1-1 屋台の裏通り', 'fest_west', M + 'festival.webp', f'Scene: narrow back alleys winding between the rear sides of festival stalls {FEST}, tarps, folding tables, coolers and stacked paper lanterns.', ['right'], False),
    ('1-1 射的と金魚すくいの通り', 'fest_east', M + 'festival.webp', f'Scene: a side street of a shrine festival {FEST}: a shooting gallery stall at the top, a long winding path, and a goldfish-scooping stall with a wide blue water tank at the bottom right dead end.', ['left'], False),
    ('1-1 社の裏の林', 'fest_woods', M + 'festival.webp', 'Scene: a small grove behind a Japanese shrine on a summer night, a narrow dirt path winding between tall cedar trees, stone lanterns and moss, festival lights glowing faintly through the trees.', ['bottom'], False),
    ('1-2 左の路地裏', 'showa_alley', M + 'showa_street.webp', 'Scene: narrow back alleys behind the shops of a small Japanese shopping street at summer dusk in 1988, warm sepia-tinted retro colors: wooden fences, stacked beer crates and empty ramune bottles, old bicycles, laundry poles, a stray cat on a wall.', ['right'], False),
    ('1-2 右の電器屋の裏通り', 'showa_lane', M + 'showa_street.webp', 'Scene: a winding back lane behind an old electronics shop at summer dusk in 1988, warm sepia-tinted retro colors: discarded CRT televisions and radios stacked by the back door, tangled antenna cables, a small storage shed, potted plants, and a dead end with a little vacant lot at the bottom right.', ['left'], False),
    ('1-2 坂の上の先', 'showa_hill', M + 'showa_street.webp', 'Scene: the top of a gentle slope above a small Japanese town at summer sunset in 1988, warm sepia-tinted retro colors: a narrow paved road winding between old houses with tiled roofs and stone walls, utility poles with wires, a small bus stop bench and a vending machine, the evening sun glowing over the rooftops.', ['bottom'], False),
]
SCHOOL = 'a Japanese high school during its school festival on a bright autumn afternoon in 2006, bright pastel and light blue colors'
E += [
    ('2-2 校門の前庭', 'school_gate', M + 'festival.webp', f'Scene: the front yard just inside the gate of {SCHOOL}.\nBottom center: the school gate with a hand-made decorated festival arch of paper flowers and balloons (blank, no letters), the path entering from the bottom edge. A wide paved front yard with flower beds at the upper corners and two small flower beds in the middle, bicycles and a few festival guide boards (blank). A path leaves the yard straight up through the top edge toward the courtyard.', ['top'], False),
    ('2-2 模擬店の中庭', 'school_courtyard', 'map_school_gate.png（上で作った絵）', f'Scene: the school courtyard of {SCHOOL}.\nRows of student food stalls with colorful tents and folding tables along both sides (four small tent blocks as in the sketch), paper lanterns and garlands strung overhead. In the middle, a big tree with a round bench around it, and a wooden bench just below-left of the tree. Paths lead out through the bottom edge (to the gate), the top edge (to the school building) and the left edge (to the bicycle parking).', ['bottom', 'top', 'left'], True),
    ('2-2 駐輪場', 'school_bikes', 'map_school_gate.png', 'Scene: the bicycle parking area behind a Japanese high school building on a bright autumn afternoon in 2006, bright pastel and light blue colors.\nFour long rows of student bicycles in metal racks under a thin roof, with small gaps between them so you can weave through, as in the sketch. A wide path comes in from the right edge through the middle. Fallen ginkgo leaves, a vending machine against the wall, a dead-end corner at the top left.', ['right'], False),
    ('2-2 渡り廊下と音楽室の前', 'school_corridor', 'map_school_gate.png', f'Scene: an open-air roofed walkway between school buildings of {SCHOOL}.\nA wide walkway crosses the lower half from the bottom edge and turns right toward the right edge. On the upper left, a corridor runs in front of the music room with its windows and sliding door (a few music stands and instrument cases by the door). A straight path leads up through the top edge to the gymnasium. Posters on the walls are blank.', ['bottom', 'top', 'right'], False),
    ('2-2 お化け屋敷の教室', 'school_classroom', 'map_school_gate.png', 'Scene: a classroom turned into a haunted house attraction for a Japanese high school festival in 2006, seen from above with the ceiling removed, dim purple and light blue lighting with pastel accents.\nDesks stacked and covered with black curtains form a winding maze (three long curtain walls as in the sketch), with paper ghosts, fake spider webs and a few glowing paper lanterns. The entrance comes in from the left edge. A dead-end corner at the top right.', ['left'], False),
    ('2-2 体育館', 'school_gym', 'map_school_gate.png', 'Scene: the inside of a Japanese high school gymnasium during its school festival in 2006, seen from above with the roof removed, bright pastel and light blue colors with warm stage lights.\nAt the top, a raised wooden stage with curtains pulled aside, a drum set, guitar amplifiers and speakers on it, cables on the floor. Below, a wide polished wooden floor with court lines and rows of folding chairs pushed to the sides, as in the sketch. The entrance comes in from the bottom edge.', ['bottom'], False),
]
RIVER = 'a little league baseball field in a Japanese town on a bright summer afternoon in 1998, bright summer colors'
E += [
    ('2-3 土手の道', 'riverside_levee', M + 'festival.webp', f'Scene: the bottom of a grassy river embankment next to {RIVER}.\nA wide dirt path runs along the foot of the embankment from the lower left to the right, then a gentle slope path climbs up along the right side and turns left to leave through the top edge. Tall summer grass and a few parked bicycles on the embankment, a small grassy hollow on the left with a wooden bench.', ['top'], False),
    ('2-3 ベンチの裏の木陰', 'riverside_bench', 'map_riverside_levee.png（上で作った絵）', f'Scene: the area behind the team bench of a riverside {RIVER}.\nIn the lower part, a long wooden team bench with a small roof (as in the sketch). In the middle, a big shady tree with dappled shadows and a cooler box under it. Paths lead out through the bottom edge (to the embankment), the top edge (to the concession tent) and the right edge (to the riverbank). Cicada-filled summer mood.', ['bottom', 'top', 'right'], True),
    ('2-3 川べり', 'riverside_bank', 'map_riverside_levee.png', f'Scene: a quiet riverbank next to {RIVER}.\nThe river runs along the whole right side (not walkable, sparkling water). A sandy and grassy bank with three clumps of tall reeds and summer grass (as in the sketch), a few stray baseballs in the grass, an old bucket. The entrance comes in from the left edge.', ['left'], False),
    ('2-3 売店のテント', 'riverside_stand', 'map_riverside_levee.png', f'Scene: a small white concession tent beside {RIVER}.\nThe tent with folding tables, a tub of ice water with floating ramune bottles (blank labels), shade umbrellas. An open dirt area in front of the tent. Paths lead out through the bottom edge, the top edge (toward the diamond) and the left edge (toward the equipment shed).', ['bottom', 'top', 'left'], False),
    ('2-3 用具小屋の裏', 'riverside_shed', 'map_riverside_levee.png', f'Scene: the back of a small wooden equipment shed beside {RIVER}.\nNarrow passages divided by a long practice net and stacks of bat boxes and base bags (two long dividers as in the sketch), a roller for the field, buckets of balls. The entrance comes in from the right edge. A dead-end corner at the top left.', ['right'], False),
    ('2-3 ダイヤモンド', 'riverside_diamond', 'map_riverside_levee.png', f'Scene: the infield of {RIVER}, seen from above.\nAt the top, home plate in front of a tall backstop net, with the ends of the net at the upper corners (as in the sketch). Below, the dirt infield with bases and white chalk lines, the pitcher\'s mound. A wooden scoreboard (blank panels, no numbers) is visible beyond the backstop. The entrance comes in from the bottom edge.', ['bottom'], False),
]
ARCH = 'a vast archive of the Time Archive Bureau, an office of the far future: endless tall shelves of flawless glass hourglasses with neat labels (blank, no letters), cold blue-white light, polished pale stone floors, beautiful and silent'
E += [
    ('2-3 4晩目 書庫の通用口の廊下', 'archive_corridor', M + 'festival.webp', f'Scene: a long service corridor entering {ARCH}. Rows of shelves form narrow aisles, a small checkpoint desk with a glowing lamp.', ['top'], False, 'walls of tall archive shelves'),
    ('2-3 4晩目 閲覧室', 'archive_reading', 'map_archive_corridor.png（上で作った絵）', f'Scene: a reading room in {ARCH}. Long reading tables with hourglasses left on them as if someone just stood up, open ledgers (blank pages), shelves along the walls.', ['bottom', 'top', 'right'], True, 'walls of tall archive shelves'),
    ('2-3 4晩目 奥の部屋（黒い扉）', 'archive_vault', 'map_archive_corridor.png', f'Scene: a quiet back room of {ARCH}. At the upper right, a heavy black door engraved with the emblem of several black hourglasses hanging from a bar (no letters). Dim light, dust in the air.', ['left'], False, 'walls of tall archive shelves'),
    ('2-3 4晩目 奥の書庫', 'archive_stacks', 'map_archive_corridor.png', f'Scene: the deepest stacks of {ARCH}. Very tall shelves in long rows, and at the top center one shelf where a single cracked hourglass glows warmly among the flawless ones.', ['bottom'], True, 'walls of tall archive shelves'),
]
VILLAGE = 'a mountain farming village in Japan during the Obon holidays in the summer of 1966, warm sepia-tinted retro colors with green rice fields'
E += [
    ('3-1 村の駅前', 'village_station', M + 'factory_alley.webp', f'Scene: the small square in front of a tiny wooden country train station in {VILLAGE}. A dirt road, a bus stop sign (blank), a bench, a red post box, summer cicada trees.', ['top'], False),
    ('3-1 田んぼ道', 'village_paddy', 'map_village_station.png（上で作った絵）', f'Scene: a narrow dirt path running between green rice paddies in {VILLAGE}. Irrigation channels, a small stone Jizo statue, utility poles, mountains in the distance. A side path to the right leads to stone steps of a village shrine forest.', ['bottom', 'top', 'right'], True),
    ('3-1 鎮守の森の石段', 'village_shrine', 'map_village_station.png', f'Scene: mossy stone steps and a small wooden village shrine under tall cedar trees in {VILLAGE}, dappled sunlight, stone lanterns.', ['left'], False),
    ('3-1 実家の庭', 'village_house', 'map_village_station.png', f'Scene: the front yard of an old thatched-roof farmhouse in {VILLAGE}: a wide wooden veranda (engawa), a vegetable garden, a well, laundry drying on a pole, a bicycle. A side path to the right leads down to the river.', ['bottom', 'top', 'right'], False),
    ('3-1 川べり', 'village_river', 'map_village_station.png', f'Scene: a clear shallow mountain river beside {VILLAGE}, smooth river stones, a small wooden footbridge, reeds, dragonflies, evening light starting.', ['left'], False),
    ('3-1 夕暮れの駅のホーム', 'village_platform', 'map_village_station.png', 'Scene: the single platform of a tiny wooden country train station at summer dusk in 1966, warm orange sunset light with sepia tones: a wooden waiting bench, a hanging station clock (no numbers needed), a long platform edge with railway tracks along the top, mountains glowing in the sunset.', ['bottom'], False),
]
GRAD = 'a quiet Japanese town on a mild afternoon in March 2019, the day of a middle school graduation ceremony, soft spring colors with early cherry blossoms'
E += [
    ('3-2 校門の坂', 'grad_slope', M + 'festival.webp', f'Scene: a gentle slope road leading down from the gate of a middle school in {GRAD}. A school gate with a blank graduation sign board at the bottom, cherry trees just starting to bloom along the road, guardrails. A side path to the right goes behind the gymnasium.', ['top', 'right'], True),
    ('3-2 体育館の裏', 'grad_gym_back', 'map_grad_slope.png（上で作った絵）', f'Scene: the quiet space behind a middle school gymnasium in {GRAD}: a concrete walkway, stacked folding chairs from the ceremony, a storage shed, a single cherry tree.', ['left'], False),
    ('3-2 商店街', 'grad_street', 'map_grad_slope.png', f'Scene: a small local shopping street in {GRAD}: a bakery, a musical instrument shop with a guitar in the window, a convenience store, banners and signs (all blank). A side path to the right leads to the river embankment.', ['bottom', 'top', 'right'], True),
    ('3-2 川の土手', 'grad_levee', 'map_grad_slope.png', f'Scene: a grassy river embankment in {GRAD}, a paved path along the top, the wide river below, dandelions and early spring grass.', ['left'], False),
    ('3-2 夕暮れの踏切', 'grad_crossing', 'map_grad_slope.png', 'Scene: a railroad crossing at the edge of a quiet Japanese town at dusk in March 2019, orange sunset light: railway tracks running across the top of the image, crossing signals with lights and gate arms (raised), a narrow road leading up to the crossing, small houses and utility poles.', ['bottom'], False),
]
MATSURI = 'a Japanese shrine summer festival on a night in 1921 (Taisho era), deep indigo night sky, warm red paper lanterns, old-fashioned wooden stalls'
E += [
    ('祭りの夜 鳥居と参道', 'matsuri_torii', M + 'festival.webp', f'Scene: a stone-paved shrine approach through a large red torii gate in {MATSURI}. Stone lanterns, rows of hanging lanterns leading up.', ['top'], False),
    ('祭りの夜 屋台の通り', 'matsuri_stalls', 'map_matsuri_torii.png（上で作った絵）', f'Scene: a street of old festival stalls in {MATSURI}: a goldfish seller with wooden tubs, a candy craftsman, a lottery stall, pinwheels, strings of lanterns overhead.', ['bottom', 'top'], False),
    ('祭りの夜 やぐらの広場', 'matsuri_yagura', 'map_matsuri_torii.png', f'Scene: an open square in front of the shrine with a tall wooden bon-odori dance tower (yagura) in {MATSURI}, a big taiko drum on the tower, ropes of lanterns stretching out from it in all directions.', ['bottom', 'top'], False),
    ('祭りの夜 夜の端', 'matsuri_edge', 'map_matsuri_torii.png', 'Scene: the far edge of a 1921 Japanese summer festival night, where the night has been cut off: the lantern-lit ground breaks off into a dark void, and the edge crumbles into falling grains of glowing sand and black-and-white TV static. A few broken lanterns and an old wooden bench near the edge. Eerie, sad and beautiful.', ['bottom'], False),
]
for row in E:
    name, rid, ref, scene, exits, tall = row[:6]
    closed = row[6] if len(row) > 6 else 'walls, buildings, fences or trees'
    add(name, [L + f'room_{rid}.png', ref], f'map_{rid}.png', room(scene, exits, tall, closed))

# ---- F. 背景 ----
section('F. 会話の背景', '見本は要らない（描きにくければ、施設の台所の背景 `public/assets/backgrounds/` のどれかを絵柄の見本に付ける）')
F = [
    ('施設の居間（夜、テレビの光だけ）', 'home_tv_dark', 'Scene: the shared living room of a small children\'s home at night in present-day Japan, lights off, lit only by the cold blue glow of an old television, low tables, cushions, children\'s drawings on the wall (blank), quiet and a little lonely.'),
    ('平成の高校の文化祭（秋の昼）', 'school_festival', 'Scene: a Japanese high school building decorated for its school festival on a bright autumn afternoon in 2006, paper flower arches, banners (blank), balloons, colorful student-made signs (blank), blue sky.'),
    ('昭和41年の夏、山あいの村（昼）', 'village_1966', 'Scene: a mountain farming village in Japan in the summer of 1966, green rice fields, thatched-roof farmhouses, a dirt road, utility poles, mountains and big summer clouds, warm sepia-tinted retro colors.'),
    ('昭和41年の夏、村の駅（夕暮れ）', 'village_dusk', 'Scene: the platform of a tiny wooden country train station at summer dusk in 1966, a long orange sunset, a wooden bench, a station clock, railway tracks leading into the mountains, warm sepia-tinted retro colors.'),
    ('ひだまり荘の部屋（窓辺）', 'care_home', 'Scene: a bright, cozy private room in a small Japanese care home, a bed with a quilt, a wheelchair by the window, a small table with a teacup and an old photo frame (no faces visible), lace curtains and soft afternoon sunlight.'),
    ('ひだまり荘の部屋（窓辺・雨）', 'care_home_rain', 'Scene: the same cozy private room in a small Japanese care home on a rainy afternoon, raindrops on the window, gray soft light, a wheelchair by the window, a small table with a teacup.'),
    ('町の駅のホーム（夕方の前）', 'station_now', 'Scene: the platform of a small local train station in a quiet present-day Japanese town in the late afternoon, a simple shelter, benches, a vending machine, rails stretching into the distance, warm light just before sunset.'),
    ('文化祭の学校の中庭（今）', 'school_fair', 'Scene: the courtyard of a present-day Japanese high school during its school festival, student food stalls with tents, decorated with paper flowers and garlands, a big tree in the center, bright autumn afternoon.'),
    ('大正十年の夏祭り（夜）', 'taisho_festival', 'Scene: a Japanese shrine summer festival on a night in 1921 (Taisho era), rows of old wooden stalls with red paper lanterns, a goldfish seller with wooden tubs, a bon-odori tower in the distance, deep indigo night sky, warm nostalgic lantern glow.'),
    ('祭りの夜の端（砂の落ちる縁）', 'taisho_edge', 'Scene: the far edge of a 1921 Japanese summer festival night, where the lantern-lit ground breaks off into a dark void and crumbles into falling grains of glowing sand and black-and-white static, a few broken lanterns at the edge, eerie, sad and beautiful.'),
    ('町の神社（今の昼）', 'shrine_now', 'Scene: a small shrine in a quiet present-day Japanese town on a calm afternoon, a red torii gate, stone lanterns, an old wooden shrine building, ema votive tablets hanging (blank), tall trees.'),
    ('平成31年3月、卒業式の帰り道（昼）', 'grad_2019', 'Scene: a residential road in a quiet Japanese town in March 2019, the afternoon after a middle school graduation ceremony, early cherry blossoms, a gentle slope, utility poles, soft spring light.'),
    ('平成31年3月、夕暮れの踏切', 'grad_dusk', 'Scene: a railroad crossing at the edge of a quiet Japanese town at dusk in March 2019, the crossing gate arms lowered and red warning lights glowing, a long orange sunset sky, power lines silhouetted.'),
    ('駅の近くの踏切（今の夕方の前）', 'crossing_now', 'Scene: a railroad crossing near a small station in a quiet present-day Japanese town in the late afternoon, gates raised, warm light just before sunset, a few houses and a bicycle leaning on a fence.'),
]
for name, bid, scene in F:
    add(name, [], f'bg_{bid}.png', background(scene))

# ---- G. 1枚絵 ----
section('G. 1枚絵')
add('代打の一打（2-3）', ['past_koji_normal.png（C で作った絵）', 'past_masaru_smile.png（C で作った絵）'], 'cg_pinch_hit.png', f'''{STYLE}

A single key visual (event CG). Vertical 9:16 image.
A riverside little league baseball field on a bright summer afternoon in 1998, bright pastel summer colors. The last inning, two outs. A 12-year-old pinch hitter in a slightly oversized white uniform swings the bat with all his strength, his arms trembling, his eyes shut tight, the ball just leaving the bat. Behind the backstop, his father in a polo shirt with a towel around his neck jumps up from the bench, shouting with joy (keep their designs as in the attached portraits). Teammates leaning out of the dugout, cumulonimbus clouds, sparkling light. No letters or numbers on uniforms or the scoreboard.
Keep the lower quarter of the image simple, because a text box may cover it. Absolutely no letters or text anywhere.''')

# ---- H. スナップ ----
section('H. スナップの写真', '`docs/ART.md` の 5-7 の表の本文を、下の頭と締めの間に入れて作る。人が写る物は、ハルト（`hero_smile.webp`）とあかり（`akari_smile.webp`）など、写る人の立ち絵を添付する')
SNAPS = [
    ('ソード', 'sword', 'Late 1990s Japan, a riverside embankment at sunset. A high school boy playfully holds up a long tree branch like a sword, striking a heroic pose; a high school girl beside him laughs. Silver-grey and gold light on the branch.'),
    ('ヘビーブロウ', 'heavyBlow', 'A high school classroom after school, preparing for the culture festival. The boy swings a big wooden mallet to nail a large plywood sign together while the girl steadies the board, wood shavings flying. Heavy grey tools in the foreground.'),
    ('ファイアボール', 'fireChip', 'A summer festival night in late 1990s Japan. The boy and the girl in yukata, seen from behind, look up at a huge red and orange firework blooming in the dark sky.'),
    ('アイスニードル', 'iceChip', 'A cold winter morning. The girl, seen from the side, draws a small picture with her fingertip on a frosted window; icicles hang outside, pale blue light everywhere.'),
    ('サンダーボルト', 'thunderChip', 'A sudden summer evening shower. The boy and the girl take shelter under the eaves of an old candy shop, seen from behind; a bright yellow lightning bolt lights up the dark sky in the distance.'),
    ('ワイドショット', 'wideShot', 'A shooting gallery stall at a summer festival. The girl aims a cork gun at a row of prizes while the boy watches beside her, seen from behind; warm lantern light.'),
    ('リカバー', 'recover', 'A quiet summer afternoon on a wooden veranda of an old Japanese house. The girl offers the boy a slice of watermelon; soft green garden light and wind chimes.'),
    ('クイックステップ', 'quickStep', 'A school sports day relay race. The moment the boy passes the baton to the girl, both mid-stride, seen from the side, motion lines and dust; violet-tinted late afternoon sky.'),
    ('サーチ', 'search', 'A quiet school library. The boy and the girl lean over one old book together, the girl holding a magnifying glass over a page; dust motes glowing in violet evening light.'),
    ('ブレイクアーム', 'breakArm', 'A narrow alley at dusk. The boy and the girl crouch beside an old bicycle and fix its broken chain together, a small grey toolbox open beside them.'),
    ('ドロー', 'draw', 'An empty classroom after school. Playing cards are spread out across two pushed-together desks; the boy and the girl\'s hands reach for the cards, faces out of frame. Violet evening light.'),
    ('ジョーカー', 'joker', 'A small 10-year-old girl with a confident grin, seen from the side, shows off a card trick, fanning playing cards and holding up the joker card toward the viewer; the card\'s face shows only a simple jester pattern. Soft golden light.'),
    ('アンコール', 'encore', 'A high school culture festival stage in the gym. A boy keeps singing into the microphone even though a guitar string has snapped, a girl playing beside him, seen from the side; a single spotlight and a few cheering hands in the foreground.'),
    ('ピンチヒッター', 'pinchHitter', 'A late 1990s riverside little league baseball field. A boy in a baseball uniform steps into the batter\'s box as a pinch hitter, seen from behind; in the stands, his father cups his hands and shouts. Bright summer afternoon.'),
]
SNAP_ATTACH = {'ジョーカー': [P + 'mio_smile.webp'], 'アンコール': [P + 'past_kenta_smile.webp'], 'ピンチヒッター': ['past_koji_normal.png（C で作った絵）', 'past_masaru_smile.png（C で作った絵）'], 'アイスニードル': [P + 'akari_smile.webp']}
for name, sid, scene in SNAPS:
    att = SNAP_ATTACH.get(name, [P + 'hero_smile.webp', P + 'akari_smile.webp'])
    add(f'スナップ：{name}', att, f'snap_{sid}.png', f'''{STYLE}

A candid snapshot, like a slightly faded instant photo of a precious everyday moment. Square 1:1 image. The main subject is in the center of the image; the outer edges are simple, because the image will be cropped tightly. Do not draw a photo border or frame. People are shown from behind, from the side, or small in the scene; no large close-up faces.
{scene}
Keep their designs exactly as in the attached reference portraits. Absolutely no letters or text anywhere.''')


# ---- I〜K. 表情違いと 4-1 の人（2026-10-30。感情移入を優先して、台本で多く使う表情から） ----


def expression(face, keep, child=False):
    ref = 'the attached portrait, with the same childlike proportions' if child else 'the attached portrait'
    return f'''{STYLE}

Chest-up character portrait for visual-novel style dialogue scenes. Vertical 2:3 image. Front view, facing the viewer, {face}.
This is exactly the same character as {ref}: {keep}
Change only the facial expression (a small natural tilt of the head or shoulders is fine). Keep exactly the same character design, hairstyle, outfit, colors, art style, framing, size and camera distance as the attached portrait.
Pose: both arms relaxed down at the sides, hands outside the frame. No props.
Background: plain pure white, no shadow, no gradient.'''


MIO = 'Mio, a petite, energetic 10-year-old girl with bright light-brown messy short hair, one tiny side tuft tied with a small orange hair tie, big warm brown eyes, a plain yellow T-shirt.'
SAYOKO = 'Sayoko, a graceful 16-year-old girl of the Taisho era with long straight black hair half-up with a small silver crescent moon hairpin, blunt bangs, large dark eyes with a soft reddish-brown tint, a deep indigo yukata with white bellflowers and a crimson obi.'
section('I. みお・小夜子の表情', '今の立ち絵は、みおは笑顔、小夜子は微笑みの1枚だけで、どの場面もその顔で話している。台本で多く使う順に並べた（回数は 1〜4章の台本の数）。毎回、基本の1枚を添付する。気に入らない時は「表情だけもっと強く」などと足して作り直してよい')
MIO_FACES = [
    ('真剣（93回）', 'a serious, determined look, eyebrows drawn together, mouth set firmly', 'mio_serious.png'),
    ('驚き（90回）', 'a surprised look, eyes wide open, mouth open in a small "oh"', 'mio_surprised.png'),
    ('考える（44回）', 'a thinking look, eyes glancing up to the side, lips slightly pursed', 'mio_thinking.png'),
    ('心配（28回）', 'a worried look, eyebrows raised in the middle, looking up anxiously', 'mio_worried.png'),
    ('大笑い（25回）', 'laughing out loud with her eyes squeezed shut and mouth wide open, showing her small snaggletooth', 'mio_laugh.png'),
    ('むっ（22回）', 'a pouting, sulky look, cheeks puffed out, lips pushed forward', 'mio_pout.png'),
    ('悔しい（18回）', 'a frustrated look, biting her lower lip, eyes watery but holding back tears, fists clenched below the frame', 'mio_frustrated.png'),
    ('困り笑い（10回）', 'an awkward, embarrassed smile, eyebrows lowered, as if apologizing', 'mio_wry.png'),
    ('照れ（8回）', 'a shy, blushing look, cheeks red, eyes looking away, a small bashful smile', 'mio_shy.png'),
    ('泣き笑い（3回）', 'smiling through tears, tears running down her cheeks but a brave grin', 'mio_teary.png'),
]
for label, face, save in MIO_FACES:
    add(f'みお：{label}', [P + 'mio_smile.webp'], save, expression(face, MIO, child=True))
SAYOKO_FACES = [
    ('考える（41回）', 'a thoughtful look, eyes lowered slightly to the side, one corner of her lips pressed in', 'sayoko_thinking.png'),
    ('驚き（22回）', 'a surprised look, eyes wide open, lips parted, a hint of curious delight', 'sayoko_surprised.png'),
    ('笑顔（21回）', 'a bright, open, happy smile, eyes curved into crescents', 'sayoko_laugh.png'),
    ('真剣（20回）', 'a serious, resolute look, calm but firm eyes, mouth closed', 'sayoko_serious.png'),
    ('通常（8回）', 'a calm, neutral expression with a composed, polite face, mouth closed', 'sayoko_normal.png'),
    ('照れ（7回）', 'a shy, blushing look, cheeks pink, eyes cast down, a small embarrassed smile', 'sayoko_shy.png'),
    ('さみしげ（5回）', 'a quiet, lonely smile, eyes a little sad and distant', 'sayoko_lonely.png'),
    ('泣き笑い（2回）', 'smiling through tears, tears on her cheeks, a gentle accepting smile', 'sayoko_teary.png'),
]
for label, face, save in SAYOKO_FACES:
    add(f'小夜子：{label}', [P + 'sayoko_smile.webp'], save, expression(face, SAYOKO))

section('J. 4-1「シロのいた夏」の人', '今は色の札で出している3人（`docs/script/4-1.md` の 2.）。まず基本の1枚（通常）を作り、できた絵を添付して表情違いを作る。写しの2人はゲームの中でセピアに色を付けるので、ふつうの色で作る')
TAICHI = 'Taichi, a 16-year-old Japanese boy, a first-year student at the same high school as the boy in the attached portrait, who quit the track team this summer. Slim, athletic build, short black hair a little grown out, sharp but tired eyes, a blunt, guarded face. The same school uniform as the attached portrait of the boy (white collared shirt and a mustard-yellow tie), but instead of his hoodie, a plain navy track jacket left open, a leftover from the track team. No letters or logos.'
add('たいち（今16歳。高校1年）：通常', [REF_TEEN, P + 'hero_normal.webp'], 'taichi_normal.png',
    portrait('a guarded, blunt neutral look, mouth closed', 'Character: ' + TAICHI), '一番先に作る。下の表情違いは、この絵を添付する')
TAICHI_KEEP = 'Taichi, a 16-year-old boy with short black hair a little grown out, sharp but tired eyes, a white collared shirt with a mustard-yellow tie and an open plain navy track jacket.'
for label, face, save in [
    ('不機嫌', 'a sullen, annoyed look, eyebrows drawn down, looking slightly away', 'taichi_sullen.png'),
    ('泣きそう', 'on the verge of tears, eyes glistening, lips pressed together, trying hard not to cry', 'taichi_tearful.png'),
    ('考える', 'a thinking look, eyes lowered, as if trying to remember something', 'taichi_thinking.png'),
    ('驚き', 'a surprised look, eyes wide open', 'taichi_surprised.png'),
    ('笑顔', 'a small, awkward but genuine smile, the first in a long time', 'taichi_smile.png'),
]:
    add(f'たいち：{label}', ['taichi_normal.png（上で作った絵）'], save, expression(face, TAICHI_KEEP))
PAST_TAICHI = 'Young Taichi, the same boy as the attached portrait of the teenager but six years earlier: a 10-year-old Japanese boy spending the summer of 2018 at his grandfather\'s house in the countryside. Keep the same face features so he is clearly the same person. Sun-tanned skin, short black hair, a big straw hat, a plain white T-shirt, a cheap child\'s digital wristwatch hanging from his neck on a cord.'
add('写しのたいち（平成30年の夏、10歳）：通常', [REF_CHILD, 'taichi_normal.png（上で作った絵）'], 'past_taichi_normal.png',
    portrait('a plain, quiet look, mouth closed', 'Character: ' + PAST_TAICHI, child=True), '下の表情違いは、この絵を添付する')
PAST_TAICHI_KEEP = 'young Taichi, a sun-tanned 10-year-old boy with short black hair, a big straw hat, a plain white T-shirt and a child\'s digital wristwatch hanging from his neck on a cord.'
for label, face, save in [
    ('笑顔', 'a big, happy, sunny grin', 'past_taichi_smile.png'),
    ('泣きそう', 'on the verge of tears, eyes glistening, lips trembling', 'past_taichi_tearful.png'),
    ('真剣', 'a serious, determined look, jaw set, eyes fixed forward', 'past_taichi_serious.png'),
    ('怒り', 'shouting in anger, eyebrows sharply drawn, mouth open, red-faced', 'past_taichi_angry.png'),
    ('驚き', 'a surprised look, eyes wide open, mouth open', 'past_taichi_surprised.png'),
    ('不機嫌', 'a sulky, stubborn look, lower lip pushed out', 'past_taichi_sullen.png'),
]:
    add(f'写しのたいち：{label}', ['past_taichi_normal.png（上で作った絵）'], save, expression(face, PAST_TAICHI_KEEP, child=True))
GRANDPA = 'Taichi\'s grandfather, a Japanese farmer around 72 in the summer of 2018, living alone in a countryside house. Sun-tanned, deeply wrinkled face, short white hair, thick eyebrows, a few words and gruff manners but kind eyes. A faded straw hat, a white towel around his neck, a light gray work shirt with rolled sleeves.'
add('写しのおじいちゃん（平成30年の夏）：通常', [REF_TEEN], 'past_grandpa_normal.png',
    portrait('a gruff, quiet look, mouth firmly closed', 'Character: ' + GRANDPA), '下の「怒り」は、この絵を添付する')
add('写しのおじいちゃん：怒り', ['past_grandpa_normal.png（上で作った絵）'], 'past_grandpa_angry.png',
    expression('shouting in anger and worry, eyebrows drawn together, mouth open', 'a sun-tanned Japanese farmer around 72 with short white hair, a faded straw hat, a white towel around his neck and a light gray work shirt.'))

section('K. ハルト・あかりの足りない表情', '4-1 の脚本で指定した表情。今はハルトの「困り」、あかりの「悲しい」で代わりにしている。届いたら脚本どおりに戻す')
add('ハルト：考える', [P + 'hero_normal.webp'], 'hero_thinking.png',
    expression('a thinking look, eyes lowered to the side, brow slightly furrowed, mouth closed', 'Haruto, the boy in the attached portrait, in his school uniform.'))
add('あかり：泣きそう', [P + 'akari_smile.webp'], 'akari_tearful.png',
    expression('on the verge of tears, eyes glistening with tears not yet falling, lips pressed together', 'Akari, the girl in the cardigan in the attached portrait.'))



# ---- L. 拠点のタイル（段階142。2026-10-30） ----


def tile(scene):
    return f'''{STYLE}

A menu tile illustration for the hub screen of a mobile RPG, shown like a framed painting in a dark memory gallery. Horizontal 3:2 image (1536×1024).
The main subject sits in the center of the image; the edges are simple, because the image will be cropped to a wide strip or to a square. Keep the bottom quarter darker and simple, because a white label will be placed over it.
Rich, glowing light against deep shadows, so the tile stands out on a near-black screen.
{scene}
Absolutely no letters, numbers or text anywhere.'''


LIB = 'public/assets/backgrounds/library.webp'
section('L. 拠点のタイル（思い出のギャラリー）', '段階142。拠点（レストピア）のメニューを、1枚絵のタイルにするための絵（`docs/ART.md` の 5-9）。開発者が「タイルの絵は新調したい」と言った（2026-10-30）。横 3:2 で作り、ゲームの中で横長や正方形に切り抜く。真ん中に大事な物を置き、下の4分の1は名前の文字が乗るので暗くすっきりさせる。蔵書の棚の背景を絵柄の見本に付ける。届くまでは、今までの1枚絵と背景で代わりに出す')
add('タイル：記憶をたどる', [LIB, P + 'hero_smile.webp', P + 'akari_smile.webp'], 'tile_hunt.png', tile(
    'Restopia, a vast library of memories where stolen happy hours are kept as glowing hourglasses on endless shelves. Seen from behind, a high school boy and a girl in a cardigan (keep their designs as in the attached portraits) walk toward a tall archway of swirling golden sand; through the archway, a faint, dreamlike summer festival night with lanterns and fireworks is visible, as if they are stepping back into a memory.'))
add('タイル：星図', [LIB], 'tile_growth.png', tile(
    'A deep indigo night sky full of stars above the library of memories. Several stars are linked by thin glowing golden lines into a constellation, and in the center stands a large antique hourglass whose falling sand glitters like stardust, slowly spilling up into the sky to become new stars.'))
add('タイル：武器', [LIB], 'tile_weapon.png', tile(
    'A single slender sword rests on dark crimson velvet in the library of memories, its blade faintly glowing with a crimson light, as if remembering the boy who wields it. Behind it, faint silver octagonal emblems linked by thin crimson lines float in the dark like a family tree. Floating grains of golden sand.'))
add('タイル：ムーブメント', [LIB], 'tile_navi.png', tile(
    'A close-up of the open back of an antique pocket watch: the beautiful clockwork movement with interlocking gears made of four metals (copper, blued steel, green bronze and yellow brass), tiny red ruby jewels, blued screws, and a golden balance wheel in motion. Warm light catching the metal edges, dark velvet around the watch.'))
add('タイル：アルバム', [LIB], 'tile_album.png', tile(
    'An open old photo album on a dark wooden desk, lit by a warm desk lamp. Several slightly faded instant photos are taped onto cream-colored pages; the photos show only soft blurry colors of everyday moments (a festival night, a riverside sunset, a classroom), with no clear faces. A few loose photos and a roll of masking tape beside the album.'))
add('タイル：並び', [LIB], 'tile_party.png', tile(
    'A close-up of many old-fashioned thick cardboard train tickets on a dark wooden desk, spread out in a loose fan and overlapping so much that it is impossible to count them. A few of the tickets glow with a soft warm golden light, as if they have just been chosen; the others are faded and dim. Drifting grains of golden sand in the lamplight. No people, no hands.').replace('Absolutely no letters, numbers or text anywhere.', 'Absolutely no letters, numbers or text anywhere: the tickets are blank, with only simple border patterns.'),
    'ネタバレを避けるため、人・手・服を描かない（2026-10-31 開発者の指摘：手の数や服装で仲間の人数や顔ぶれが分かる。いくつかの案から、開発者が「重なった古い切符」を選んだ）')
add('タイル：交換所', [LIB, P + 'petra_normal.webp'], 'tile_exchange.png', tile(
    'A neat exchange counter tucked between the bookshelves of the library of memories: a brass balance scale, glass jars of glowing sand and small crystal memory fragments, a thick ledger and a rubber stamp, arranged in perfect order. Behind the counter, the clerk in the attached portrait is seen small and from the side, adjusting her glasses while checking the ledger.'))
add('タイル：落とし物の棚', [LIB], 'tile_lost.png', tile(
    'A small wooden shelf of lost things in a quiet corner of the library of memories, each item with a little paper tag tied by string (the tags are blank): a child\'s straw hat, a red umbrella, a wind-up tin toy, a music box, a single glove, an old cassette tape. A soft golden glow on each item, as if waiting for its owner.'))
add('タイル：町の小話', [], 'tile_talks.png', tile(
    'A small Japanese shopping street at dusk seen from a little distance: paper lanterns and shop lights coming on, a few townspeople chatting in front of a bakery and a candy shop, a cat on a bench, warm windows. A peaceful, everyday evening; people are small and seen from the side or behind.'))



# ---- M. みおの目を閉じた絵（2026-10-31） ----
def close_eyes(face):
    return f'''Edit the attached image. Keep everything exactly the same: the same character, the same {face} expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only her eyes: gently close both eyes, as in the middle of a natural blink (soft curved eyelid lines with eyelashes, the same eyebrows as now). Do not move or resize the face, do not change the mouth.'''


section('M. みおの目を閉じた絵（まばたき用）', 'みおの表情は1枚ずつ別に作ったので、顔の傾きや大きさが表情ごとに違う。別の表情の閉じた目を重ねると顔がゆがんだ（2026-10-31 開発者の指摘）。そこで、表情の絵をそのまま直して目だけ閉じた絵を作る。毎回その表情の絵を添付する（ChatGPT でも Gemini でもよい。構図が少しでも動いたら作り直す）。台本で多く使う順')
for label, face, src in [('笑顔', 'wide confident grin', 'smile'), ('真剣', 'serious, determined', 'serious'), ('驚き', 'surprised, mouth open', 'surprised'), ('考える', 'thinking', 'thinking'), ('心配', 'worried', 'worried'), ('むっ', 'pouting, cheeks puffed', 'pout'), ('悔しい', 'frustrated, biting her lip', 'frustrated'), ('困り笑い', 'awkward smile', 'wry'), ('照れ', 'shy, blushing', 'shy'), ('泣き笑い', 'smiling through tears', 'teary')]:
    add(f'みお：{label}（目を閉じた絵）', [P + f'mio_{src}.webp'], f'mio_blink_src_{src}.png', close_eyes(face))



# ---- N〜P. 4章（2026-11-04）：早瀬、4-1・4-2 の敵、4-1・4-2 の部屋の地図 ----
section('N. 早瀬（仲間）', '4-2 で仲間に加わる時計屋の店長（`docs/script/4-2.md` の 2.：無口で皮肉屋、ルーペ、作業着）。見た目はたたき台。2026-11-04 開発者の指摘「おじいさん過ぎる。50代のダンディな感じ」で、今58歳にし（段階149）、白髪まじりのダンディに直した。設定画を見て決めてから、胸から上の1枚と表情違いを作る。絵柄と構図の見本はハルトの立ち絵（お年寄りの絵を見本にすると、老けて出たため）')
HAYASE = ('Character: Jin Hayase, the owner of a small old watch and clock repair shop in a Japanese shopping street. A man of few words, gruff and sarcastic, but quietly kind. '
          'A dandy, handsome man in his late fifties: tall, lean and fit, straight confident posture, broad shoulders, the calm sharp presence of a veteran craftsman who can still move fast in a fight. '
          'Dark hair with streaks of grey at the temples, swept back with a few loose strands, a neatly trimmed short salt-and-pepper beard, sharp narrow eyes with a hint of a smirk, a few handsome lines around his eyes. '
          'A watchmaker\'s loupe pushed up on his forehead. A dark navy work jacket worn open over a black henley shirt, sleeves rolled up to show strong forearms, a leather tool roll of tiny screwdrivers on his belt.')
add('早瀬の設定画', [P + 'hero_normal.webp'], 'hayase_sheet.png', f'''{STYLE}

Character design sheet of an original anime-style dandy man in his late fifties for a mobile turn-based JRPG, full body front view, standing in a confident pose, plain off-white background, clean lineart with soft cel shading. Same art style as the attached reference portrait.
{HAYASE}''', 'たたき台。気に入らない所（髪・服・小物）は「ここを直して」と足して作り直してよい')
add('早瀬の設定画（1枚目を直す）', ['hayase_sheet_draft.png（1枚目にできた設定画）'], 'hayase_sheet.png', '''Edit the attached character design sheet. Keep the same character, the same age (late fifties), the same tall, lean and fit build, the same clothes and colors (the open navy work jacket with rolled-up sleeves, the dark henley shirt, the brown leather belt and tool roll of tiny screwdrivers, the pocket watch chain, the brown boots), the same art style and the same plain background. Change only the following:
1. Expression: a gruff, closed-mouth, slightly grumpy neutral face. A man of few words who does not smile at strangers. At most, one corner of his mouth is raised a little in a dry, sarcastic way. Eyes calm and sharp, not narrowed in a smile.
2. Pose: a natural, unposed stance with his weight on both feet. One hand holds a small precision screwdriver loosely at his side, the other hand hangs relaxed. No hands in pockets, no model-like pose.
3. Hair and beard: a little more rumpled and lived-in, as if he hasn't looked in a mirror today. Rough salt-and-pepper stubble instead of a neatly groomed beard. He is a widower who has run his shop alone for years, so he looks a little tired and lonely, but still handsome.
4. Loupe: remove the strap around his head. Instead, a small cylindrical watchmaker's eye loupe (a single short tube lens) is pushed up and resting on his forehead, held by nothing.''', '開発者の指摘（2026-11-04）：1枚目は愛想がよすぎた（脚本の早瀬は無口で皮肉屋、妻を亡くして一人で店を続けてきた人）。服・体つき・年齢は1枚目のまま、表情・立ち方・髪とひげ・ルーペだけ直す。1枚目は hayase_sheet_draft.png として保存して添付')
add('早瀬の胸から上の基本の1枚（通常）', ['docs/sketches/characters/hayase_sheet.webp（決まった設定画。2026-11-04）', P + 'hero_normal.webp'], 'hayase_normal.png',
    portrait('a gruff, calm, cool look, mouth closed', HAYASE.replace('Character: Jin Hayase', 'Character: Hayase') + ' Keep his design exactly as in the attached character sheet.').replace('the girl in the cardigan', 'the boy in the hoodie'),
    '台本で72回（いちばん多い）')
for label, face, save in [
    ('考える（8回）', 'a thinking look, eyes narrowed and lowered, as if examining a tiny watch part', 'hayase_thinking.png'),
    ('苦笑い（5回）', 'a wry, crooked half smile, one corner of his mouth up, eyebrows a little raised', 'hayase_wry.png'),
    ('驚き（2回）', 'a surprised look, eyes opened wide under the thick eyebrows, mouth slightly open', 'hayase_surprised.png'),
    ('怒り（2回）', 'an angry, stern scowl, eyebrows drawn together, mouth pressed in a hard line', 'hayase_angry.png'),
    ('泣き笑い（1回）', 'smiling through tears, eyes wet and crinkled, a gentle trembling smile', 'hayase_teary.png'),
]:
    add(f'早瀬：{label}', ['hayase_normal.png（上で作った絵）'], save, expression(face, 'Hayase, the dandy watchmaker in the attached portrait.'))

section('O. 4章の敵', 'D と同じ形。毎回、ブリキノイズの絵（`public/assets/enemies/tin_noise.webp`）を絵柄の見本として添付する。白い背景のまま送ってくれればよい')
SUMMER = 'bright summer greens, sky blue and sunflower yellow'
OPENING = 'bright late-1990s colors, light blue and orange'
for name, era, body, boss, save in [
    ('4-1 虫かごノイズ', SUMMER, 'a plastic insect cage with a green lid, the buzzing of insects inside shaking it, the lid snapping like a mouth', False, 'bugcage_noise.png'),
    ('4-1 すいかノイズ', SUMMER, 'half of a big watermelon, spitting black seeds like bullets, rolling heavily', False, 'watermelon_noise.png'),
    ('4-1 花火の燃えかすノイズ', SUMMER, 'burnt-out handheld fireworks stuck in a small metal bucket of water, sparks and smoke still drifting from the tips', False, 'firework_noise.png'),
    ('4-1 水鉄砲ノイズ', SUMMER, 'a big pump-action toy water gun, shooting jets of water, quick and light', False, 'watergun_noise.png'),
    ('4-1 お地蔵さまの前の砂嵐（番人）', SUMMER, 'the offerings in front of a small roadside stone Jizo statue: many spinning paper pinwheels and a red bib, swirling into a guardian blocking the path (the stone statue itself stays calm and small at the center, not monstrous)', False, 'jizo_noise.png'),
    ('4-1 川のぬし（ボス）', SUMMER, 'a giant straw hat riding on a rushing river current, water churning beneath it. Two clearly visible parts: the wide brim of the straw hat at the top, and the swirling river current with stones at the bottom', True, 'river_boss.png'),
    ('4-2 ハイパーヨーヨーノイズ', OPENING, 'a glowing toy yo-yo from 1997, spinning endlessly at the end of its stretched string, swinging around in loops and tricks (no logos)', False, 'yoyo_noise.png'),
    ('4-2 ポケベルノイズ', OPENING, 'a cluster of 1990s pagers (pocket bells) beeping nonstop, their tiny screens flashing, glowing beeps flying out like bullets (no letters or numbers on the screens)', False, 'pager_noise.png'),
    ('4-2 紙風船ノイズ', OPENING, 'a cluster of colorful paper balloons given out on a shop opening day, bouncing and drifting lightly', False, 'paperballoon_noise.png'),
    ('4-2 鳩時計ノイズ', OPENING, 'a wooden cuckoo clock whose little bird is stuck outside and keeps calling, its pendulum swinging wildly', False, 'cuckoo_noise.png'),
    ('4-2 開店祝いの花輪ノイズ（番人）', OPENING, 'tall congratulatory flower wreath stands for a shop opening, overlapping again and again into a wall of flowers, petals scattering like a storm (ribbons are blank, no letters)', False, 'wreath_noise.png'),
    ('4-2 シャッターのぬし（ボス）', OPENING, 'dozens of rolling metal shop shutters stacked and overlapping, rattling down again and again. Two clearly visible parts: the stack of metal shutter slats in front, and the winding drum with a big gear at the top', True, 'shutter_boss.png'),
]:
    add(name, ['public/assets/enemies/tin_noise.webp'], save, enemy(era, body, boss))

section('P. 4章の部屋の地図', 'E と同じ形。毎回、その部屋の配置の下絵（`docs/sketches/room_layouts/room_<部屋>.png`）と、絵柄の見本の地図を添付する。4-1 は最初の部屋（庭）の絵ができたら、それを残りの見本にする。4-2 の店内（平成9年の春）は、1-2 の商店街の地図を見本にする')
SUMMER_ROOM = 'in the summer of 2018 (late Heisei era) in the Japanese countryside, bright summer greens, sky blue and sunflower yellow, cicada-filled afternoon'
for name, rid, ref, scene, exits, tall, *closed in [
    ('4-1 おじいちゃんの家の庭', 'summer_garden', M + 'village_paddy.webp', f'Scene: the garden of an old wooden country house {SUMMER_ROOM}. A small vegetable patch and a dog house (two small blocks as in the sketch), a watering can and a hose, morning glories on a bamboo fence, a wooden veranda on the right side. A path leaves through the top edge toward the rice fields, and another through the left edge toward the storage shed.', ['top', 'left'], False),
    ('4-1 物置', 'summer_shed', 'map_summer_garden.png（上で作った絵）', f'Scene: the inside of an old wooden storage shed beside a country house {SUMMER_ROOM}, seen from above with the roof removed. Shelves of old tools, a straw broom, a wooden cart for carrying a dog, boxes of fireworks and bug cages (four small blocks as in the sketch). Dust in the light. The entrance comes in from the right edge.', ['right'], False),
    ('4-1 田んぼのあぜ道', 'summer_ridge', 'map_summer_garden.png', f'Scene: narrow raised paths between green rice paddies {SUMMER_ROOM}. Bright green rice fields fill the dark areas of the sketch; the light areas are the earthen ridge paths winding between them. A small roadside stone Jizo statue with pinwheels near the top. Paths lead out through the bottom edge (to the house), the top edge (to the river) and the left edge (to the irrigation canal).', ['bottom', 'top', 'left'], True, 'rice paddies, trees and hedges'),
    ('4-1 用水路', 'summer_canal', 'map_summer_garden.png', f'Scene: a concrete irrigation canal beside rice fields {SUMMER_ROOM}. A narrow strip of clear running water (the dark vertical strip in the sketch, crossed by two small gaps you can step over) divides two grassy banks. Dragonflies, water plants, a small sluice gate. The entrance comes in from the right edge.', ['right'], False, 'rice paddies, trees and hedges'),
    ('4-1 川の浅瀬', 'summer_shallows', 'map_summer_garden.png', f'Scene: a shallow, sparkling river bank {SUMMER_ROOM}. A wide pebbly shallow where you can wade, with a few large river rocks (the small dark blocks in the sketch), deep water and trees beyond the edges. The path comes in from the bottom edge.', ['bottom'], False, 'deep river water, rocks and trees'),
    ('4-2 開店の日の店内', 'opening_shop', M + 'showa_street.webp', 'Scene: the inside of a small Japanese watch and clock shop on its reopening day in the spring of 1997, seen from above with the ceiling removed, bright late-1990s colors with fresh wood and new glass. A long glass display counter with wristwatches and two small glass cases (the dark blocks in the sketch), wall clocks and a tall antique pendulum clock against the top wall, a workbench with a desk lamp and tiny tools, congratulatory flowers by the door. The entrance (a rolling shutter, raised) comes in from the bottom edge.', ['bottom'], False, 'shop walls'),
]:
    add(name, [L + f'room_{rid}.png', ref], f'map_{rid}.png', room(scene, exits, tall, *closed))



# ---- Q〜S. テストプレイのメモ 2（2026-11-04） ----
section('Q. だいち・さきの描き直し（けんたと見分けやすく）', 'テストプレイのメモ 2 の 1：15日目のけんた・だいち・さきの顔が似すぎている（3人とも同じ輪郭・目・笑い方だった）。絵柄と構図はそのままで、顔のつくり・髪型・体つきを、けんたとはっきり変える。けんたの絵は「この人と似せない」ために添付する。できた絵は、今の daichi_smile・saki_smile と差し替える')
add('だいち（描き直し）', [REF_TEEN, P + 'kenta_smile.webp'], 'daichi_smile_v2.png', portrait('a friendly, slightly awkward smile with his eyes narrowed into thin happy arcs',
    'Character: Daichi, a 37-year-old Japanese salesman, the former drummer of a high school band. He must look clearly different from the man in the second attached portrait: '
    'a stocky, broad-shouldered build, a round full face with a wide jaw and slightly chubby cheeks, thick straight eyebrows, small narrow eyes, '
    'very short cropped black hair (a neat crew cut, forehead fully visible), clean-shaven, black rectangular-framed glasses. '
    'A dark navy business suit with a white shirt and a loosened plain dark red tie. Same art style as the first attached portrait.'))
add('さき（描き直し）', [REF_TEEN, P + 'kenta_smile.webp'], 'saki_smile_v2.png', portrait('a confident, teasing smile with one corner of her mouth raised',
    'Character: Saki, a 37-year-old Japanese woman, the former bassist of a high school band, now a working mother. She must look clearly different from the man in the second attached portrait: '
    'a slim oval face with a sharp chin, upturned almond-shaped cat-like eyes with long lashes, a small beauty mark under her left eye, '
    'glossy jet-black hair in a short chin-length bob with blunt side-swept bangs, small silver hoop earrings. '
    'A mustard-yellow knit sweater over a white collared shirt. Straightforward and a little mischievous. Same art style as the first attached portrait.'))

SAYOKO_WEST = 'Sayoko, the girl in the attached portrait, the same face, long straight black hair and silver crescent moon hairpin, but now wearing modern clothes for the first time: a plain white blouse with a soft round collar and a navy knee-length skirt (the skirt may be outside the frame). Keep the crescent moon hairpin.'
section('R. 洋服の小夜子（試着室）', 'テストプレイのメモ 2 の 25：29日目の絆の出来事「試着室」（`bond_sayoko2`）で、カーテンが開いた後に出す洋服の小夜子。今の小夜子の「微笑み」の絵を添付する。台本で使う表情（照れ・驚き）と、あとで使えるように微笑み')
add('洋服の小夜子：照れ（基本の1枚）', [P + 'sayoko_smile.webp'], 'sayoko_western_shy.png', expression('a shy, blushing look, cheeks pink, eyes cast down a little, a small embarrassed smile', SAYOKO_WEST).replace('Change only the facial expression', 'Change the outfit to the modern clothes described above and the facial expression').replace('Keep exactly the same character design, hairstyle, outfit, colors, art style', 'Keep exactly the same face, hairstyle, hairpin, art style'), '一番先に作る。下の2枚は、この絵を添付する')
for label, face, save in [('驚き', 'a surprised look, eyes wide open, lips parted, then frozen as if she cannot answer', 'sayoko_western_surprised.png'), ('微笑み', 'a gentle, happy smile', 'sayoko_western_smile.png')]:
    add(f'洋服の小夜子：{label}', ['sayoko_western_shy.png（上で作った絵）'], save, expression(face, SAYOKO_WEST))


def open_mouth(face):
    return f'''Edit the attached image. Keep everything exactly the same: the same character, the same {face} expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: open it slightly, as in the middle of speaking a word (a small natural opening, teeth barely visible). Do not move or resize the face, do not change the eyes.'''


section('S. とうや・しおりのまばたき・口パク用', 'テストプレイのメモ 2 の 27：とうやとしおりは、まばたき・口パクがない。表情が笑顔の1枚だけなので、その絵をそのまま直して、目だけ閉じた絵と、口だけ開けた絵を作る（けんたと同じ作り方。scripts/portrait_parts.py）。毎回その人の絵を添付する。構図が少しでも動いたら作り直す')
for who, name in [('toya', 'とうや'), ('shiori', 'しおり')]:
    add(f'{name}：目を閉じた絵', [P + f'{who}_smile.webp'], f'{who}_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
    add(f'{name}：口を開けた絵', [P + f'{who}_smile.webp'], f'{who}_talk_src.png', open_mouth('smiling'))

section('T. 砂の底を掘る、二頭身のハルト', '砂の底（段階210。`docs/milestones/M3_sand_bottom.md` の S2）で、地面を横から見て掘り進む二頭身のハルト。今はコードで描いた仮の絵（`src/scenes/digArt.ts`）。届いたら白い背景を抜き、`public/assets/sprites/dig_hero.webp` にして台帳に id `sprite.dig_hero` で足し、砂の底に入る前に読む（マス目どおり4行×3列に切るのはゲームがする）。うまくそろわなければ、行ごとに1枚ずつ作る')
add('掘る二頭身のハルト（4行×3列）', [P + 'hero_smile.webp'], 'dig_hero.png', f'''{STYLE}

A chibi sprite sheet for a side-view 2D digging game on mobile, the same boy as in the attached reference portrait (Haruto: messy short black hair with ONE single sand-gold strand in the front bangs, warm amber eyes, white school dress shirt with a loose sand-gold necktie, open dark navy zip hoodie with dusk-orange lining, dark school trousers, white sneakers). Super-deformed proportions, about two heads tall, big head, small body, cute but not babyish. He always holds a small wooden-handled steel shovel.
Side view, ALWAYS FACING RIGHT in every cell (the game flips it for the left).
Layout: a grid of 4 rows by 3 columns on a plain pure white background, every cell exactly the same size (square), the character at exactly the same scale in each cell, his feet on the same baseline about three quarters down the cell, leaving empty space around him so the shovel never touches the cell edges.
- Row 1: walking to the right with the shovel resting on his shoulder (left foot forward, standing, right foot forward).
- Row 2: digging sideways to the right (shovel swung back, swinging forward, shovel thrust horizontally forward hitting the ground in front).
- Row 3: digging straight down (shovel raised in front of him, swinging down, shovel blade stabbing into the ground at his feet).
- Row 4: climbing up while digging upward (crouching with the shovel pointed up, jumping up with the shovel thrust overhead, landing).
Soft cel shading, clear dark outline so it reads at a very small size. No ground, no dirt effects, no shadow, no text, no grid lines.''', '1枚で12コマがそろわない時は、行ごとに「1 row of 3 cells」で4枚に分けて作る')


section('U. 砂の底を掘る、二頭身の仲間（あかり・みお・小夜子・早瀬）', '砂の底で掘る人を選べる（段階211。`docs/milestones/M3_sand_bottom.md` の S3）。ハルトの掘る絵（`public/assets/sprites/dig_hero.webp`）と同じ形・同じ絵柄・同じ大きさで作る。毎回、ハルトの掘る絵と、その人の立ち絵を添付する。今はコードで描いた色違いの仮の絵。届いたら `scripts/dig_sprite.py` で背景を抜いてコマの位置をそろえ、台帳に id `sprite.dig_<人>` で足す')


def dig_buddy(name, look, extra=''):
    return f'''{STYLE}

A chibi sprite sheet for a side-view 2D digging game on mobile. Match the attached chibi sprite sheet of the boy EXACTLY: the same layout, the same art style, the same two-heads-tall proportions, the same size and baseline in each cell, the same small wooden-handled steel shovel, the same 12 poses in the same order. Only the character is different: {name}, the same person as in the attached portrait ({look}). {extra}
Side view, ALWAYS FACING RIGHT in every cell (the game flips it for the left).
Layout: a grid of 4 rows by 3 columns on a plain pure white background, every cell exactly the same size (square), the character at exactly the same scale in each cell, feet on the same baseline about three quarters down the cell, leaving empty space around so the shovel never touches the cell edges.
- Row 1: walking to the right with the shovel resting on the shoulder (standing, left foot forward, right foot forward).
- Row 2: digging sideways to the right (shovel swung back, swinging forward, shovel thrust horizontally forward hitting the ground in front).
- Row 3: digging straight down (shovel raised in front, swinging down, shovel blade stabbing into the ground at the feet).
- Row 4: climbing up while digging upward (crouching with the shovel pointed up, jumping up with the shovel thrust overhead, landing).
Soft cel shading, clear dark outline so it reads at a very small size. No ground, no dirt effects, no shadow, no text, no grid lines.'''


DIG_REF = 'public/assets/sprites/dig_hero.webp'
add('掘る二頭身のあかり', [DIG_REF, P + 'akari_smile.webp'], 'dig_akari.png', dig_buddy('Akari, a cheerful 17-year-old girl', 'shoulder-length soft chestnut-brown hair with light inward curls, side-swept bangs, a thin red ribbon at the back, a small red goldfish hair clip on the left, warm brown eyes, white dress shirt with a dusk-red neck ribbon, a cream knit cardigan with slightly long sleeves, a navy pleated skirt, navy knee socks, brown loafers', 'She digs with cheerful energy, a little clumsy but determined.'))
add('掘る二頭身のみお', [DIG_REF, P + 'mio_smile.webp'], 'dig_mio.png', dig_buddy('Mio, a lively 10-year-old girl', 'bright light-brown short hair with one tiny side tuft tied by a small orange hair tie, big lively brown eyes, round cheeks, a slightly sunburnt nose, a plain sunny-yellow T-shirt with no logo, shorts, sneakers', 'She is smaller than the boy (a child), and digs fast and eagerly, full of energy.'))
add('掘る二頭身の小夜子', [DIG_REF, P + 'sayoko_smile.webp'], 'dig_sayoko.png', dig_buddy('Sayoko, a graceful 16-year-old girl of the Taisho era', 'long straight black hair half-up with a small silver crescent moon hairpin, blunt bangs, large dark eyes with a soft reddish-brown tint, a deep indigo yukata with white bellflowers and a crimson obi, the yukata sleeves tied back with a cord for work, wooden geta sandals with red straps', 'Graceful but surprisingly strong: her shovel strikes are sharp and powerful, as if she could split rock.'))
add('掘る二頭身の早瀬', [DIG_REF, P + 'hayase_normal.webp'], 'dig_hayase.png', dig_buddy('Hayase, a dandy watchmaker in his late fifties', 'dark hair with grey at the temples swept back, a neatly trimmed short salt-and-pepper beard, sharp narrow eyes, a watchmaker\'s loupe pushed up on his forehead, a dark navy work jacket open over a black henley shirt, sleeves rolled up, a leather tool roll on his belt, brown boots', 'He is a little taller than the boy, and digs calmly and efficiently with economical, precise movements.'))


section('W. 探索を一緒に歩く二頭身（段階267）', '探索の地図で、編成の仲間が一緒に歩く2頭身の絵（`docs/milestones/M3_explore_feel.md` の 6.）。届くまでは、砂の底の掘る二頭身の歩く行を仮に使っている。絵柄と大きさは、砂の底の掘る二頭身（`public/assets/sprites/dig_*.webp`）にそろえる。届いたら背景を抜いて `public/assets/sprites/walk_<人>.webp` にし、台帳に `sprite.walk_<人>` で足す（Claude がする）')


def walk_sheet(name, look, extra=''):
    return f'''{STYLE}

A chibi sprite sheet for a top-down 2D RPG on mobile. Match the attached chibi digging sprite sheet EXACTLY in art style, two-heads-tall proportions, outline thickness and the size of the character in each cell, but this sheet has NO shovel and NO tools: the character simply walks. The character is {name}, the same person as in the attached portrait ({look}). {extra}
Layout: a grid of 4 rows by 3 columns on a plain pure white background, every cell exactly the same size (square), the character at exactly the same scale in each cell, feet on the same baseline about three quarters down the cell.
- Row 1: walking toward the viewer (front view).
- Row 2: walking to the left (side view).
- Row 3: walking to the right (side view).
- Row 4: walking away from the viewer (back view).
- Columns: standing, left foot forward, right foot forward.
Soft cel shading, clear dark outline so it reads at a very small size. No ground, no shadow, no text, no grid lines.'''


WALK_REF = 'public/assets/sprites/dig_hero.webp'
add('歩く二頭身のハルト', [WALK_REF, P + 'hero_normal.webp'], 'walk_hero.png', walk_sheet('Haruto, a 17-year-old boy', 'messy short black hair with ONE single sand-gold strand in the front bangs, warm amber eyes, white school dress shirt with a loose sand-gold necktie, open dark navy zip hoodie with dusk-orange lining, dark school trousers, sneakers', 'He walks with an easy, slightly lazy stride.'), 'まず1枚で試す。うまくいけば下の4人も同じ形で')
add('歩く二頭身のあかり', [WALK_REF, P + 'akari_smile.webp'], 'walk_akari.png', walk_sheet('Akari, a cheerful 17-year-old girl', 'shoulder-length soft chestnut-brown hair with light inward curls, side-swept bangs, a thin red ribbon at the back, a small red goldfish hair clip on the left, warm brown eyes, white dress shirt with a dusk-red neck ribbon, a cream knit cardigan with slightly long sleeves, a navy pleated skirt, navy knee socks, brown loafers', 'She walks with a light, bouncy step.'))
add('歩く二頭身のみお', [WALK_REF, P + 'mio_smile.webp'], 'walk_mio.png', walk_sheet('Mio, a lively 10-year-old girl', 'bright light-brown short hair with one tiny side tuft tied by a small orange hair tie, big lively brown eyes, round cheeks, a slightly sunburnt nose, a plain sunny-yellow T-shirt with no logo, shorts, sneakers', 'She is smaller than the boy (a child) and walks briskly, full of energy.'))
add('歩く二頭身の小夜子', [WALK_REF, P + 'sayoko_smile.webp'], 'walk_sayoko.png', walk_sheet('Sayoko, a graceful 16-year-old girl of the Taisho era', 'long straight black hair half-up with a small silver crescent moon hairpin, blunt bangs, large dark eyes with a soft reddish-brown tint, a deep indigo yukata with white bellflowers and a crimson obi, wooden geta sandals with red straps', 'She walks gracefully with small steps.'))
add('歩く二頭身の早瀬', [WALK_REF, P + 'hayase_normal.webp'], 'walk_hayase.png', walk_sheet('Hayase, a dandy watchmaker in his late fifties', "dark hair with grey at the temples swept back, a neatly trimmed short salt-and-pepper beard, sharp narrow eyes, a watchmaker's loupe pushed up on his forehead, a dark navy work jacket over a black henley shirt, sleeves rolled up, a leather tool roll on his belt, brown boots", 'He is a little taller than the boy and walks calmly with his hands in his pockets.'))


section('V. 砂の底のレアスナップ（段階219）', '砂の底の珍品で手に入る、新しい戦闘の札の写真（`src/data/chainDig.ts`）。今は近い雰囲気の今ある絵を仮に使っている。毎回、絵柄の見本として今あるスナップの写真を添付する。届いたら 768×768 の WebP にして、台帳に足し、`DIG_CARD_ART` をつなぎ替える')


def dig_snap(scene):
    return f'''{STYLE}

A candid snapshot, like a slightly faded instant photo of a precious everyday moment. Square 1:1 image. The main subject is in the center of the image; the outer edges are simple, because the image will be cropped tightly. Do not draw a photo border or frame. People are shown from behind, from the side, or small in the scene; no large close-up faces. Match the art style of the attached snapshot.
{scene}
Absolutely no letters or text anywhere.'''


SNAP_REF = 'public/assets/snaps/encore.webp'
add('スナップ「残像」（感覚記憶の層）', [SNAP_REF], 'snap_digZanzo.png', dig_snap('A child running through a summer festival at dusk between paper lanterns, caught with soft motion blur, so a faint transparent afterimage of the child trails a step behind. The feeling of a moment that stays in the eyes for just a second.'))
add('スナップ「うたかた」（短期記憶の層）', [SNAP_REF], 'snap_digUtakata.png', dig_snap('Soap bubbles drifting over an old shopping street at dusk, catching the orange light; one bubble is just about to pop. A small child\'s hand with a bubble wand at the edge of the frame. Fleeting and gentle.'))
add('スナップ「回想」（エピソード記憶の層）', [SNAP_REF], 'snap_digKaiso.png', dig_snap('An old photo album lying open on a wooden table in warm evening light, a few faded photographs of festivals and school days slightly out of focus, a cup of tea beside it. The quiet feeling of remembering many days at once.'))



# ---- Y〜AC. まだ絵のない物の総まとめ（2026-11-17。開発者の頼み：表情違い・まばたき・口パクも含めて全部） ----
FACE_EN = {"笑顔": ["smile", "a warm, happy smile"], "考える": ["thinking", "a thoughtful look, eyes glancing slightly aside, mouth closed"], "さみしげ": ["lonely", "a lonely, wistful look with a faint, sad smile"], "驚き": ["surprised", "a surprised look, eyes wide open, lips slightly parted"], "泣き笑い": ["teary", "smiling through tears, eyes wet with tears"], "真剣": ["serious", "a serious, earnest look, mouth firmly closed"], "困り": ["troubled", "a troubled, worried look, eyebrows drawn together"], "困り笑い": ["awkward", "an awkward, troubled little smile"], "苦笑い": ["wry", "a wry, rueful smile"], "通常": ["normal", "a calm, natural expression"], "微笑み": ["gentle", "a gentle, soft smile"], "大笑い": ["laugh", "laughing heartily, eyes squeezed shut, mouth wide open"], "あせり": ["flustered", "a flustered, panicked look with a drop of sweat"], "照れ": ["shy", "a shy, embarrassed look, cheeks blushing"], "見下す": ["scornful", "a cold, condescending look, chin slightly raised, looking down at the viewer"], "むっ": ["pout", "a sulky, pouting look"], "泣き": ["crying", "crying, tears running down the cheeks"], "悲しい": ["sad", "a sad look, eyes cast down"]}


def expr_of(who, base, jp, child=False, keep='the same face, hairstyle and outfit.', attach=None):
    en, desc = FACE_EN[jp]
    return (attach or [P + f'{who}_{base}.webp']), f'{who}_{en}.png', expression(desc, keep, child)

section('Y. 寄り道の町の人の表情違い（五郎・善次・初江）', '笑顔の絵が届いた3人の、台本で使う表情（`src/data/scriptSide.ts`）。毎回その人の笑顔の絵を添付する。届いたら `CAST` の表情に足す（今は笑顔で代わりに出している）')
att, save, pr = expr_of('goro', 'smile', '困り')
add('五郎：困り', att, save, pr)
att, save, pr = expr_of('goro', 'smile', '驚き')
add('五郎：驚き', att, save, pr)
att, save, pr = expr_of('goro', 'smile', '照れ')
add('五郎：照れ', att, save, pr)
att, save, pr = expr_of('goro', 'smile', '泣き笑い')
add('五郎：泣き笑い', att, save, pr)
att, save, pr = expr_of('zenji', 'smile', '微笑み')
add('善次：微笑み', att, save, pr)
att, save, pr = expr_of('zenji', 'smile', '照れ')
add('善次：照れ', att, save, pr)
att, save, pr = expr_of('zenji', 'smile', '驚き')
add('善次：驚き', att, save, pr)
att, save, pr = expr_of('tome', 'smile', '微笑み')
add('初江：微笑み', att, save, pr)
att, save, pr = expr_of('tome', 'smile', '困り')
add('初江：困り', att, save, pr)
att, save, pr = expr_of('tome', 'smile', '驚き')
add('初江：驚き', att, save, pr)
section('Z. 立ち絵のない3人（写しの仁・写しの静江・写しの敏夫）', '台本で話すのに、まだ色の札で出している3人。写しの人なので、ゲームの側でセピアに染める。まず基本の1枚を作り、表情違いは、その絵を添付して作る')
add('写しの仁（平成9年の春、29歳。早瀬の若いころ）：通常', [P + 'hayase_normal.webp'], 'past_jin_normal.png', portrait('a calm, quiet expression, a little stiff and nervous', "Character: young Jin Hayase, the same man as the attached portrait but 29 years earlier: a 29-year-old Japanese watchmaker in the spring of 1997, on the opening day of his own small watch and clock shop. Keep the same face features so he is clearly the same person, but young, with smooth skin and no beard. Short dark hair neatly combed, a watchmaker's loupe pushed up on his forehead, a clean white shirt with the sleeves rolled up and a plain dark apron. Even quieter than he is now.").replace('the attached reference portrait of the girl in the cardigan', 'the attached portrait'), '見本は今の早瀬（同じ人の若いころ）')
add('写しの静江（平成9年の春、27歳。早瀬の妻）：笑顔', [REF_TEEN, P + 'hayase_normal.webp'], 'past_shizue_smile.png', portrait('a bright, cheerful open smile', 'Character: Shizue, a 27-year-old Japanese woman in the spring of 1997, the wife of the young watchmaker (the man in the second attached portrait, 29 years younger), on the opening day of their small shop. Bright, talkative and always laughing. Shoulder-length dark brown hair loosely tied back with a pale yellow scarf, a few loose strands, a soft cream cardigan over a simple blouse and a plain shop apron, a tiny smudge of ink on one finger from writing the opening-day sign with a brush.'), '構図と大きさの見本は、カーディガンの女の子（1枚目）。2枚目は夫の見た目の参考')
add('写しの敏夫（昭和44年の冬、30代。工場の先輩の職人）：通常', [REF_TEEN, P + 'past_isamu_serious.webp'], 'past_toshio_normal.png', portrait('a stern, quiet look, but warm eyes', 'Character: Toshio, a Japanese lathe craftsman in his late thirties in the winter of 1969, the senior craftsman of a small town factory and the mentor of the young man in the second attached portrait. A strong, lean build, short cropped black hair under a faded work cap, a gray work uniform with a towel around the neck, a small pencil behind one ear, a faint smudge of machine oil on one cheek. Few words, strict at work, quietly kind.'), '構図の見本はカーディガンの女の子（1枚目）。2枚目は同じ工場の後輩（写しの勇夫）の見た目の参考')
att, save, pr = expr_of('past_jin', 'normal', '驚き', attach=['past_jin_normal.png（上で作った絵）'])
add('写しの仁：驚き', att, save, pr)
att, save, pr = expr_of('past_jin', 'normal', '真剣', attach=['past_jin_normal.png（上で作った絵）'])
add('写しの仁：真剣', att, save, pr)
att, save, pr = expr_of('past_jin', 'normal', '困り', attach=['past_jin_normal.png（上で作った絵）'])
add('写しの仁：困り', att, save, pr)
att, save, pr = expr_of('past_shizue', 'smile', '驚き', attach=['past_shizue_smile.png（上で作った絵）'])
add('写しの静江：驚き', att, save, pr)
att, save, pr = expr_of('past_shizue', 'smile', '大笑い', attach=['past_shizue_smile.png（上で作った絵）'])
add('写しの静江：大笑い', att, save, pr)
att, save, pr = expr_of('past_shizue', 'smile', '考える', attach=['past_shizue_smile.png（上で作った絵）'])
add('写しの静江：考える', att, save, pr)
att, save, pr = expr_of('past_shizue', 'smile', '微笑み', attach=['past_shizue_smile.png（上で作った絵）'])
add('写しの静江：微笑み', att, save, pr)
att, save, pr = expr_of('past_shizue', 'smile', '泣き笑い', attach=['past_shizue_smile.png（上で作った絵）'])
add('写しの静江：泣き笑い', att, save, pr)
att, save, pr = expr_of('past_shizue', 'smile', '照れ', attach=['past_shizue_smile.png（上で作った絵）'])
add('写しの静江：照れ', att, save, pr)
att, save, pr = expr_of('past_shizue', 'smile', '困り笑い', attach=['past_shizue_smile.png（上で作った絵）'])
add('写しの静江：困り笑い', att, save, pr)
section('AA. 早瀬（仲間）のまばたき・口パク', '5人目の仲間で台本の台詞が多い（122行）のに、まばたき・口パクがない。表情ごとに別に作った絵なので、みおと同じく、表情の絵をそのまま直して目だけ閉じた絵を作る（`scripts/portrait_parts.py`）。口パクは、口を閉じている表情だけ。毎回その表情の絵を添付する。構図が少しでも動いたら作り直す')
add('早瀬：通常（目を閉じた絵）', [P + 'hayase_normal.webp'], 'hayase_blink_src_normal.png', close_eyes('calm').replace('her eyes', 'his eyes'))
add('早瀬：考える（目を閉じた絵）', [P + 'hayase_thinking.webp'], 'hayase_blink_src_thinking.png', close_eyes('thinking').replace('her eyes', 'his eyes'))
add('早瀬：苦笑い（目を閉じた絵）', [P + 'hayase_wry.webp'], 'hayase_blink_src_wry.png', close_eyes('wry smiling').replace('her eyes', 'his eyes'))
add('早瀬：驚き（目を閉じた絵）', [P + 'hayase_surprised.webp'], 'hayase_blink_src_surprised.png', close_eyes('surprised').replace('her eyes', 'his eyes'))
add('早瀬：怒り（目を閉じた絵）', [P + 'hayase_angry.webp'], 'hayase_blink_src_angry.png', close_eyes('angry').replace('her eyes', 'his eyes'))
add('早瀬：泣き笑い（目を閉じた絵）', [P + 'hayase_teary.webp'], 'hayase_blink_src_teary.png', close_eyes('smiling-through-tears').replace('her eyes', 'his eyes'))
add('早瀬：通常（口を開けた絵）', [P + 'hayase_normal.webp'], 'hayase_talk_src_normal.png', open_mouth('calm'))
add('早瀬：考える（口を開けた絵）', [P + 'hayase_thinking.webp'], 'hayase_talk_src_thinking.png', open_mouth('thinking'))
add('早瀬：苦笑い（口を開けた絵）', [P + 'hayase_wry.webp'], 'hayase_talk_src_wry.png', open_mouth('wry smiling'))
section('AB. 脇役の表情違い（台本で使う表情だけ）', '基本の1枚しかない人の、台本で使う表情。台詞の多い人から順に、1人の中は使う回数の多い表情から。今はどれも基本の1枚で代わりに出している。毎回その人の基本の1枚を添付する。届いたら `CAST` の表情に足す')
att, save, pr = expr_of('isamu', 'normal', '笑顔', child=False)
add('勇夫：笑顔（台本で12回）', att, save, pr)
att, save, pr = expr_of('isamu', 'normal', 'さみしげ', child=False)
add('勇夫：さみしげ（台本で12回）', att, save, pr)
att, save, pr = expr_of('isamu', 'normal', '考える', child=False)
add('勇夫：考える（台本で11回）', att, save, pr)
att, save, pr = expr_of('isamu', 'normal', '驚き', child=False)
add('勇夫：驚き（台本で3回）', att, save, pr)
att, save, pr = expr_of('isamu', 'normal', '泣き笑い', child=False)
add('勇夫：泣き笑い（台本で3回）', att, save, pr)
att, save, pr = expr_of('petra', 'normal', '真剣', child=False)
add('ペトラ：真剣（台本で13回）', att, save, pr)
att, save, pr = expr_of('petra', 'normal', '困り', child=False)
add('ペトラ：困り（台本で10回）', att, save, pr)
att, save, pr = expr_of('petra', 'normal', '驚き', child=False)
add('ペトラ：驚き（台本で7回）', att, save, pr)
att, save, pr = expr_of('petra', 'normal', '笑顔', child=False)
add('ペトラ：笑顔（台本で5回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', '通常', child=False)
add('しおり：通常（台本で14回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', '困り笑い', child=False)
add('しおり：困り笑い（台本で12回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', '驚き', child=False)
add('しおり：驚き（台本で9回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', '考える', child=False)
add('しおり：考える（台本で8回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', '苦笑い', child=False)
add('しおり：苦笑い（台本で7回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', '微笑み', child=False)
add('しおり：微笑み（台本で4回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', 'さみしげ', child=False)
add('しおり：さみしげ（台本で3回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', '大笑い', child=False)
add('しおり：大笑い（台本で3回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', '困り', child=False)
add('しおり：困り（台本で1回）', att, save, pr)
att, save, pr = expr_of('shiori', 'smile', 'あせり', child=False)
add('しおり：あせり（台本で1回）', att, save, pr)
att, save, pr = expr_of('koji', 'smile', '苦笑い', child=False)
add('浩二：苦笑い（台本で15回）', att, save, pr)
att, save, pr = expr_of('koji', 'smile', '考える', child=False)
add('浩二：考える（台本で12回）', att, save, pr)
att, save, pr = expr_of('koji', 'smile', 'さみしげ', child=False)
add('浩二：さみしげ（台本で11回）', att, save, pr)
att, save, pr = expr_of('koji', 'smile', '通常', child=False)
add('浩二：通常（台本で9回）', att, save, pr)
att, save, pr = expr_of('koji', 'smile', '驚き', child=False)
add('浩二：驚き（台本で5回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', '微笑み', child=False)
add('千代：微笑み（台本で15回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', '通常', child=False)
add('千代：通常（台本で12回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', 'さみしげ', child=False)
add('千代：さみしげ（台本で9回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', '考える', child=False)
add('千代：考える（台本で8回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', '驚き', child=False)
add('千代：驚き（台本で7回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', '苦笑い', child=False)
add('千代：苦笑い（台本で2回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', '悲しい', child=False)
add('千代：悲しい（台本で2回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', '泣き笑い', child=False)
add('千代：泣き笑い（台本で2回）', att, save, pr)
att, save, pr = expr_of('chiyo', 'smile', '真剣', child=False)
add('千代：真剣（台本で1回）', att, save, pr)
att, save, pr = expr_of('kenta', 'smile', '苦笑い', child=False)
add('けんた：苦笑い（台本で14回）', att, save, pr)
att, save, pr = expr_of('kenta', 'smile', 'さみしげ', child=False)
add('けんた：さみしげ（台本で8回）', att, save, pr)
att, save, pr = expr_of('kenta', 'smile', '考える', child=False)
add('けんた：考える（台本で7回）', att, save, pr)
att, save, pr = expr_of('kenta', 'smile', '照れ', child=False)
add('けんた：照れ（台本で6回）', att, save, pr)
att, save, pr = expr_of('kenta', 'smile', '驚き', child=False)
add('けんた：驚き（台本で4回）', att, save, pr)
att, save, pr = expr_of('kenta', 'smile', '泣き笑い', child=False)
add('けんた：泣き笑い（台本で2回）', att, save, pr)
att, save, pr = expr_of('kenta', 'smile', '大笑い', child=False)
add('けんた：大笑い（台本で1回）', att, save, pr)
att, save, pr = expr_of('kai', 'smug', '通常', child=False)
add('カイ：通常（台本で20回）', att, save, pr)
att, save, pr = expr_of('kai', 'smug', '見下す', child=False)
add('カイ：見下す（台本で11回）', att, save, pr)
att, save, pr = expr_of('past_toya', 'smile', '通常', child=False)
add('写しのとうや：通常（台本で12回）', att, save, pr)
att, save, pr = expr_of('past_chiyo', 'smile', '通常', child=False)
add('写しの千代：通常（台本で11回）', att, save, pr)
att, save, pr = expr_of('past_chiyo', 'smile', '泣き', child=False)
add('写しの千代：泣き（台本で6回）', att, save, pr)
att, save, pr = expr_of('past_chiyo', 'smile', 'むっ', child=False)
add('写しの千代：むっ（台本で4回）', att, save, pr)
att, save, pr = expr_of('past_chiyo', 'smile', '真剣', child=False)
add('写しの千代：真剣（台本で2回）', att, save, pr)
att, save, pr = expr_of('past_chiyo', 'smile', '驚き', child=False)
add('写しの千代：驚き（台本で1回）', att, save, pr)
att, save, pr = expr_of('past_kiku', 'normal', '泣き笑い', child=False)
add('写しの菊：泣き笑い（台本で1回）', att, save, pr)
att, save, pr = expr_of('past_shiori', 'smile', '通常', child=False)
add('写しのしおり：通常（台本で14回）', att, save, pr)
att, save, pr = expr_of('past_shiori', 'smile', 'むっ', child=False)
add('写しのしおり：むっ（台本で9回）', att, save, pr)
att, save, pr = expr_of('past_shiori', 'smile', '真剣', child=False)
add('写しのしおり：真剣（台本で3回）', att, save, pr)
att, save, pr = expr_of('past_kenta', 'smile', '泣き笑い', child=False)
add('写しのけんた：泣き笑い（台本で1回）', att, save, pr)
att, save, pr = expr_of('masaru', 'smile', '通常', child=False)
add('正雄：通常（台本で6回）', att, save, pr)
att, save, pr = expr_of('masaru', 'smile', '苦笑い', child=False)
add('正雄：苦笑い（台本で5回）', att, save, pr)
att, save, pr = expr_of('masaru', 'smile', '驚き', child=False)
add('正雄：驚き（台本で2回）', att, save, pr)
att, save, pr = expr_of('masaru', 'smile', 'さみしげ', child=False)
add('正雄：さみしげ（台本で2回）', att, save, pr)
att, save, pr = expr_of('noboru', 'smile', '通常', child=False)
add('昇平：通常（台本で4回）', att, save, pr)
att, save, pr = expr_of('noboru', 'smile', '考える', child=False)
add('昇平：考える（台本で4回）', att, save, pr)
att, save, pr = expr_of('noboru', 'smile', 'さみしげ', child=False)
add('昇平：さみしげ（台本で4回）', att, save, pr)
att, save, pr = expr_of('noboru', 'smile', '困り笑い', child=False)
add('昇平：困り笑い（台本で3回）', att, save, pr)
att, save, pr = expr_of('noboru', 'smile', '苦笑い', child=False)
add('昇平：苦笑い（台本で2回）', att, save, pr)
att, save, pr = expr_of('noboru', 'smile', '照れ', child=False)
add('昇平：照れ（台本で1回）', att, save, pr)
att, save, pr = expr_of('noboru', 'smile', '驚き', child=False)
add('昇平：驚き（台本で1回）', att, save, pr)
att, save, pr = expr_of('toya', 'smile', '通常', child=False)
add('とうや：通常（台本で7回）', att, save, pr)
att, save, pr = expr_of('toya', 'smile', '驚き', child=False)
add('とうや：驚き（台本で4回）', att, save, pr)
att, save, pr = expr_of('toya', 'smile', '困り笑い', child=False)
add('とうや：困り笑い（台本で3回）', att, save, pr)
att, save, pr = expr_of('toya', 'smile', '考える', child=False)
add('とうや：考える（台本で2回）', att, save, pr)
att, save, pr = expr_of('toya', 'smile', '苦笑い', child=False)
add('とうや：苦笑い（台本で2回）', att, save, pr)
att, save, pr = expr_of('toya', 'smile', '微笑み', child=False)
add('とうや：微笑み（台本で1回）', att, save, pr)
att, save, pr = expr_of('toya', 'smile', '真剣', child=False)
add('とうや：真剣（台本で1回）', att, save, pr)
att, save, pr = expr_of('toya', 'smile', '大笑い', child=False)
add('とうや：大笑い（台本で1回）', att, save, pr)
att, save, pr = expr_of('past_koji', 'normal', '驚き', child=True)
add('写しの浩二：驚き（台本で3回）', att, save, pr)
att, save, pr = expr_of('past_koji', 'normal', '泣き笑い', child=True)
add('写しの浩二：泣き笑い（台本で1回）', att, save, pr)
att, save, pr = expr_of('hinano', 'normal', 'さみしげ', child=False)
add('ひなの：さみしげ（台本で5回）', att, save, pr)
att, save, pr = expr_of('hinano', 'normal', '驚き', child=False)
add('ひなの：驚き（台本で3回）', att, save, pr)
att, save, pr = expr_of('hinano', 'normal', 'むっ', child=False)
add('ひなの：むっ（台本で3回）', att, save, pr)
att, save, pr = expr_of('hinano', 'normal', '困り', child=False)
add('ひなの：困り（台本で2回）', att, save, pr)
att, save, pr = expr_of('hinano', 'normal', '微笑み', child=False)
add('ひなの：微笑み（台本で1回）', att, save, pr)
att, save, pr = expr_of('sumi', 'smile', 'さみしげ', child=False)
add('寿美：さみしげ（台本で7回）', att, save, pr)
att, save, pr = expr_of('sumi', 'smile', '考える', child=False)
add('寿美：考える（台本で3回）', att, save, pr)
att, save, pr = expr_of('sumi', 'smile', '驚き', child=False)
add('寿美：驚き（台本で2回）', att, save, pr)
att, save, pr = expr_of('sumi', 'smile', '通常', child=False)
add('寿美：通常（台本で1回）', att, save, pr)
att, save, pr = expr_of('shigeru', 'smile', '通常', child=False)
add('茂雄：通常（台本で3回）', att, save, pr)
att, save, pr = expr_of('shigeru', 'smile', 'さみしげ', child=False)
add('茂雄：さみしげ（台本で3回）', att, save, pr)
att, save, pr = expr_of('shigeru', 'smile', '驚き', child=False)
add('茂雄：驚き（台本で2回）', att, save, pr)
att, save, pr = expr_of('shigeru', 'smile', '苦笑い', child=False)
add('茂雄：苦笑い（台本で2回）', att, save, pr)
att, save, pr = expr_of('shigeru', 'smile', '考える', child=False)
add('茂雄：考える（台本で2回）', att, save, pr)
att, save, pr = expr_of('saki', 'smile', '驚き', child=False)
add('さき：驚き（台本で3回）', att, save, pr)
att, save, pr = expr_of('saki', 'smile', '考える', child=False)
add('さき：考える（台本で3回）', att, save, pr)
att, save, pr = expr_of('saki', 'smile', 'さみしげ', child=False)
add('さき：さみしげ（台本で3回）', att, save, pr)
att, save, pr = expr_of('saki', 'smile', '苦笑い', child=False)
add('さき：苦笑い（台本で1回）', att, save, pr)
att, save, pr = expr_of('saki', 'smile', '微笑み', child=False)
add('さき：微笑み（台本で1回）', att, save, pr)
att, save, pr = expr_of('past_isamu', 'serious', '泣き笑い', child=False)
add('写しの勇夫：泣き笑い（台本で1回）', att, save, pr)
section('AC. 脇役のまばたき・口パク（基本の1枚）', '基本の1枚の絵をそのまま直して、目だけ閉じた絵と、口だけ開けた絵を作る（けんたと同じ作り方。`scripts/portrait_parts.py`）。台詞の多い人から順。目を閉じて笑っている絵（五郎・初江）は、まばたきが要らない。口を開けて笑っている絵は、口パクが要らない。表情違いが届いたら、その表情の分は後で足す。毎回その人の基本の1枚を添付する。構図が少しでも動いたら作り直す')
add('勇夫：目を閉じた絵', [P + 'isamu_normal.webp'], 'isamu_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('勇夫：口を開けた絵', [P + 'isamu_normal.webp'], 'isamu_talk_src.png', open_mouth('calm'))
add('ペトラ：目を閉じた絵', [P + 'petra_normal.webp'], 'petra_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('ペトラ：口を開けた絵', [P + 'petra_normal.webp'], 'petra_talk_src.png', open_mouth('calm'))
add('浩二：目を閉じた絵', [P + 'koji_smile.webp'], 'koji_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('浩二：口を開けた絵', [P + 'koji_smile.webp'], 'koji_talk_src.png', open_mouth('smiling'))
add('千代：目を閉じた絵', [P + 'chiyo_smile.webp'], 'chiyo_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('千代：口を開けた絵', [P + 'chiyo_smile.webp'], 'chiyo_talk_src.png', open_mouth('smiling'))
add('カイ：口を開けた絵', [P + 'kai_smug.webp'], 'kai_talk_src.png', open_mouth('smug'))
add('たいち：目を閉じた絵', [P + 'taichi_normal.webp'], 'taichi_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('たいち：口を開けた絵', [P + 'taichi_normal.webp'], 'taichi_talk_src.png', open_mouth('calm'))
add('写しのとうや：目を閉じた絵', [P + 'past_toya_smile.webp'], 'past_toya_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('写しのとうや：口を開けた絵', [P + 'past_toya_smile.webp'], 'past_toya_talk_src.png', open_mouth('smiling'))
add('写しの千代：目を閉じた絵', [P + 'past_chiyo_smile.webp'], 'past_chiyo_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('写しの千代：口を開けた絵', [P + 'past_chiyo_smile.webp'], 'past_chiyo_talk_src.png', open_mouth('smiling'))
add('写しの菊：目を閉じた絵', [P + 'past_kiku_normal.webp'], 'past_kiku_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('写しの菊：口を開けた絵', [P + 'past_kiku_normal.webp'], 'past_kiku_talk_src.png', open_mouth('calm'))
add('写しのしおり：目を閉じた絵', [P + 'past_shiori_smile.webp'], 'past_shiori_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('写しのしおり：口を開けた絵（作り直し）', [P + 'past_shiori_normal.webp'], 'past_shiori_talk_src.png', open_mouth('calm, gently smiling'), '1回目は顔の向きと髪が元の絵からずれて使えなかった。「通常」の絵を添付して、顔と髪を動かさずに口だけ開けてもらう')
add('写しのけんた：目を閉じた絵', [P + 'past_kenta_smile.webp'], 'past_kenta_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('写しのけんた：口を開けた絵', [P + 'past_kenta_smile.webp'], 'past_kenta_talk_src.png', open_mouth('smiling'))
add('正雄：目を閉じた絵', [P + 'masaru_smile.webp'], 'masaru_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('正雄：口を開けた絵', [P + 'masaru_smile.webp'], 'masaru_talk_src.png', open_mouth('smiling'))
add('昇平：目を閉じた絵', [P + 'noboru_smile.webp'], 'noboru_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('昇平：口を開けた絵', [P + 'noboru_smile.webp'], 'noboru_talk_src.png', open_mouth('smiling'))
add('写しのたいち：目を閉じた絵', [P + 'past_taichi_normal.webp'], 'past_taichi_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('写しのたいち：口を開けた絵', [P + 'past_taichi_normal.webp'], 'past_taichi_talk_src.png', open_mouth('calm'))
add('写しの正雄：目を閉じた絵', [P + 'past_masaru_smile.webp'], 'past_masaru_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('写しの浩二：目を閉じた絵', [P + 'past_koji_normal.webp'], 'past_koji_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('写しの浩二：口を開けた絵', [P + 'past_koji_normal.webp'], 'past_koji_talk_src.png', open_mouth('calm'))
add('ひなの：目を閉じた絵', [P + 'hinano_normal.webp'], 'hinano_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('ひなの：口を開けた絵', [P + 'hinano_normal.webp'], 'hinano_talk_src.png', open_mouth('calm'))
add('ノア：目を閉じた絵', [P + 'noa_normal.webp'], 'noa_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('ノア：口を開けた絵', [P + 'noa_normal.webp'], 'noa_talk_src.png', open_mouth('calm'))
add('寿美：目を閉じた絵', [P + 'sumi_smile.webp'], 'sumi_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('寿美：口を開けた絵', [P + 'sumi_smile.webp'], 'sumi_talk_src.png', open_mouth('smiling'))
add('茂雄：目を閉じた絵', [P + 'shigeru_smile.webp'], 'shigeru_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('茂雄：口を開けた絵', [P + 'shigeru_smile.webp'], 'shigeru_talk_src.png', open_mouth('smiling'))
add('写しの源三：目を閉じた絵', [P + 'past_genzo_normal.webp'], 'past_genzo_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('写しの源三：口を開けた絵', [P + 'past_genzo_normal.webp'], 'past_genzo_talk_src.png', open_mouth('calm'))
add('さき：目を閉じた絵', [P + 'saki_smile.webp'], 'saki_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('さき：口を開けた絵', [P + 'saki_smile.webp'], 'saki_talk_src.png', open_mouth('smiling'))
add('写しの勇夫：目を閉じた絵', [P + 'past_isamu_serious.webp'], 'past_isamu_blink_src.png', close_eyes('serious').replace('her eyes', 'the eyes'))
add('写しの勇夫：口を開けた絵', [P + 'past_isamu_serious.webp'], 'past_isamu_talk_src.png', open_mouth('serious'))
add('写しの昇平：目を閉じた絵', [P + 'past_noboru_smile.webp'], 'past_noboru_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('写しの昇平：口を開けた絵', [P + 'past_noboru_smile.webp'], 'past_noboru_talk_src.png', open_mouth('smiling'))
add('善次：目を閉じた絵', [P + 'zenji_smile.webp'], 'zenji_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('善次：口を開けた絵', [P + 'zenji_smile.webp'], 'zenji_talk_src.png', open_mouth('smiling'))
add('写しの寿美：目を閉じた絵', [P + 'past_sumi_smile.webp'], 'past_sumi_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('写しの寿美：口を開けた絵', [P + 'past_sumi_smile.webp'], 'past_sumi_talk_src.png', open_mouth('smiling'))
add('写しのおじいちゃん：目を閉じた絵', [P + 'past_grandpa_normal.webp'], 'past_grandpa_blink_src.png', close_eyes('calm').replace('her eyes', 'the eyes'))
add('写しのおじいちゃん：口を開けた絵', [P + 'past_grandpa_normal.webp'], 'past_grandpa_talk_src.png', open_mouth('calm'))
add('だいち：目を閉じた絵', [P + 'daichi_smile.webp'], 'daichi_blink_src.png', close_eyes('smiling').replace('her eyes', 'the eyes'))
add('だいち：口を開けた絵', [P + 'daichi_smile.webp'], 'daichi_talk_src.png', open_mouth('smiling'))



# ---- AD. 口を開けた顔の、口を閉じた絵（段階249。2026-11-17 開発者と決めた） ----
def close_mouth(face):
    return f'''Edit the attached image. Keep everything exactly the same: the same character, the same {face} expression, the same pose, framing, size, camera distance, hair, clothes, colors, line art and plain white background.
Change only the mouth: close it gently into a soft closed-lip smile that keeps the same mood. Do not move or resize the face, do not change the eyes.'''


section('AD. 口を開けた顔の、口を閉じた絵（口パク用）', '元の絵が口を開けている表情は、話していても口が止まって見える（開発者と決めた：口を閉じた絵を足す）。ゲームは、話していない時にこの絵を重ね、話す間は重ねたり外したりして開け閉めする。台詞の多い順。大笑い・泣き顔のように、開いているのが自然な顔は頼まない。毎回その表情の絵を添付する。構図が少しでも動いたら作り直す')
add('みお：smileの口を閉じた絵（台本で204行）', [P + 'mio_smile.webp'], 'mio_smile_closed_src.png', close_mouth('smiling'))
add('あかり：smileの口を閉じた絵（台本で85行）', [P + 'akari_smile.webp'], 'akari_smile_closed_src.png', close_mouth('laughing with eyes closed'))
add('富美：smileの口を閉じた絵（台本で35行）', [P + 'fumi_smile.webp'], 'fumi_smile_closed_src.png', close_mouth('smiling'))
add('ゆうま：smileの口を閉じた絵（台本で32行）', [P + 'yuma_smile.webp'], 'yuma_smile_closed_src.png', close_mouth('smiling'))
add('写しの正雄：smileの口を閉じた絵（台本で26行）', [P + 'past_masaru_smile.webp'], 'past_masaru_smile_closed_src.png', close_mouth('big proud smiling'))
add('写しのゆうま：smileの口を閉じた絵（台本で18行）', [P + 'past_yuma_smile.webp'], 'past_yuma_smile_closed_src.png', close_mouth('smiling'))
add('写しの静江：smileの口を閉じた絵（台本で18行）', [P + 'past_shizue_smile.webp'], 'past_shizue_smile_closed_src.png', close_mouth('bright smiling'))
add('子りく：proudの口を閉じた絵（台本で16行）', [P + 'young_riku_proud.webp'], 'young_riku_proud_closed_src.png', close_mouth('proud grinning'))
add('写しのひなの：smileの口を閉じた絵（台本で16行）', [P + 'past_hinano_smile.webp'], 'past_hinano_smile_closed_src.png', close_mouth('smiling'))
add('正雄：smileの口を閉じた絵（台本で15行）', [P + 'masaru_smile.webp'], 'masaru_smile_closed_src.png', close_mouth('smiling'))
add('子あかり：smileの口を閉じた絵（台本で14行）', [P + 'young_akari_smile.webp'], 'young_akari_smile_closed_src.png', close_mouth('smiling'))
add('写しの富美：smileの口を閉じた絵（台本で14行）', [P + 'past_fumi_smile.webp'], 'past_fumi_smile_closed_src.png', close_mouth('smiling'))
add('勇夫：smileの口を閉じた絵（台本で12行）', [P + 'isamu_smile.webp'], 'isamu_smile_closed_src.png', close_mouth('smiling'))
add('昇平：smileの口を閉じた絵（台本で11行）', [P + 'noboru_smile.webp'], 'noboru_smile_closed_src.png', close_mouth('smiling'))
add('さき：smileの口を閉じた絵（台本で9行）', [P + 'saki_smile.webp'], 'saki_smile_closed_src.png', close_mouth('smiling'))
add('しおり：smileの口を閉じた絵（台本で9行）', [P + 'shiori_smile.webp'], 'shiori_smile_closed_src.png', close_mouth('smiling'))
add('茂雄：smileの口を閉じた絵（台本で8行）', [P + 'shigeru_smile.webp'], 'shigeru_smile_closed_src.png', close_mouth('smiling'))
add('写しの千代：smileの口を閉じた絵（台本で8行）', [P + 'past_chiyo_smile.webp'], 'past_chiyo_smile_closed_src.png', close_mouth('smiling'))
add('写しの昇平：smileの口を閉じた絵（台本で8行）', [P + 'past_noboru_smile.webp'], 'past_noboru_smile_closed_src.png', close_mouth('grinning'))
add('写しのたいち：smileの口を閉じた絵（台本で8行）', [P + 'past_taichi_smile.webp'], 'past_taichi_smile_closed_src.png', close_mouth('grinning'))
add('ペトラ：smileの口を閉じた絵（台本で5行）', [P + 'petra_smile.webp'], 'petra_smile_closed_src.png', close_mouth('smiling'))
add('写しのしおり：smileの口を閉じた絵（台本で5行）', [P + 'past_shiori_smile.webp'], 'past_shiori_smile_closed_src.png', close_mouth('teasing smiling'))

# ---- AE. 新しい1-1 の絵（段階270） ----
section('AE. 新しい1-1 の仕掛け・宝箱の小物と部屋の絵（段階270）', '新しい1-1（デバッグメニューの「試しの切り替え」の「新しい1-1」）は、部屋の絵がなく、仕掛けと宝箱も仮の印（ひし形・四角）で、良さが伝わりにくかった（2026-11-23 開発者）。`docs/milestones/M3_explore_feel.md` の 7.。**先に小物の3枚**（届けばマス目の部屋のままでも絵に替わる）、**次に部屋の6枚**。小物は白い背景のまま送ってくれればよい（Claude が1つずつ切り出す）。部屋の絵は、毎回その部屋の下絵（`docs/sketches/a11_art/room_<部屋>.png`）と、絵柄の見本の今の入口の地図（`public/assets/maps/fest_gate.webp`）を添付する')
AE_MAP = 'public/assets/maps/fest_gate.webp'
AE_SK = 'docs/sketches/a11_art/'


def prop_sheet(cols, rows, cells, extra=''):
    lines = '\n'.join(f'- Row {i // cols + 1}, column {i % cols + 1}: {c}' for i, c in enumerate(cells))
    return f"""{STYLE}

A sheet of small map objects (props) for a top-down 2D RPG exploration map on mobile, seen from the same nearly overhead view with a slight tilt as the attached map illustration, and matching its art style, colors and lighting exactly (a Japanese summer shrine festival at dusk in the late Heisei era, warm lantern light).
Layout: a grid of {rows} rows by {cols} columns on a plain pure white background, every cell exactly the same size (square), one object centered in each cell, with clear white space around each object so they can be cut out one by one. Objects must not touch each other or the cell edges.
{lines}
Each object must read clearly as a small icon on a phone screen (about one or two fingertips wide): bold simple shapes, a clear dark outline, strong color differences between similar objects. A small soft shadow directly under each object is fine. No ground, no grid lines, no people unless stated, no letters or numbers anywhere.{extra}"""


add('小物1：宝箱と屋台の裏の物', [AE_MAP], 'a11_props1.png', prop_sheet(4, 3, [
    'a festival treasure box, CLOSED: a small sturdy wooden chest with a dark lacquered red lid, gold metal corners and a gold clasp, tied with a thick red-and-white festival cord. It must look precious and inviting.',
    'the SAME treasure box, OPENED and empty: the lid tilted back, a soft warm golden glow fading inside.',
    'a wooden fruit crate with a BLUE cloth thrown over half of it.',
    'the same kind of wooden crate with a bright RED cloth thrown over half of it.',
    'the same kind of wooden crate with a bright YELLOW cloth thrown over half of it.',
    'a small portable gasoline generator, STOPPED: dull grey-green metal, a black cable coiled beside it, one knob clearly missing (an empty socket), no light.',
    'the SAME generator, RUNNING: a small warm lamp on top glowing, faint exhaust puffs, the cable lit with tiny warm bulbs.',
    'a small two-wheeled wooden hand cart loaded with a few sake barrels and rope, seen from above.',
    'a short wall of old wooden boards nailed together, standing upright, wide and low (as wide as about three of the other objects together, so let it fill the cell width).',
    'the SAME board wall, smashed open in the middle, broken planks and splinters scattered.',
    'a single white fox festival mask (kitsune mask) with red markings, lying flat, seen from the front.',
    'an old faded photograph lying on the ground, softly glowing with a sepia light and a few floating sparkles, the picture on it too blurry to see.',
]), '1枚目。うまくいけば、同じ形で2枚目・3枚目')
add('小物2：提灯とお面屋', [AE_MAP, 'a11_props1.png（上で作った絵）'], 'a11_props2.png', prop_sheet(4, 3, [
    'a round RED paper festival lantern on a short wooden post, UNLIT: dull dark red paper, no glow.',
    'the SAME red lantern, LIT: glowing bright warm red with a soft halo of light around it.',
    'a round WHITE paper festival lantern on a short wooden post, UNLIT: dull grey-white paper, no glow.',
    'the SAME white lantern, LIT: glowing bright warm white with a soft halo.',
    'a round BLUE paper festival lantern on a short wooden post, UNLIT: dull dark blue paper, no glow.',
    'the SAME blue lantern, LIT: glowing bright cool blue with a soft halo.',
    'the front counter of a small festival mask stall with a display board of WHITE fox masks (one empty hook in the middle where a mask is missing), a small white awning.',
    'the same kind of mask stall counter with a display board of BLACK fox masks, a black awning.',
    'the same kind of mask stall counter with a display board of shiny GOLD fox masks, a gold-yellow awning.',
    'an old drink vending machine, switched OFF: dark screen, dark buttons, slightly rusty, blank front panel with only simple color stripes (no letters, no logos).',
    'a small old wooden garden gate door, broken: one hinge off, hanging crooked.',
    'a dense thicket of green bamboo stalks blocking a path, a few stalks leaning.',
], ' Match the attached prop sheet exactly in size, view and style.'))
add('小物3：人混み', [AE_MAP, 'a11_props1.png（上で作った絵）'], 'a11_props3.png', prop_sheet(2, 2, [
    'a tight cluster of three festival-goers seen from above at a slight tilt, standing shoulder to shoulder with their backs to the viewer, in yukata and summer clothes, drawn as soft semi-transparent sepia figures like faded memories (faces not visible).',
    'another tight cluster of three different festival-goers, the same style, one holding a cotton candy, one a paper fan.',
    'another tight cluster of two festival-goers and a child, the same style.',
    'another tight cluster of three festival-goers, the same style, one wearing a fox mask pushed up on the head.',
], ' The four clusters will be placed side by side to form one crowd blocking a path, so keep them the same size and density.'))
add('小物4：鳥居（下をくぐる物）', [AE_MAP, 'map_fest2_gate.png（下の部屋1の絵。先に作っていればでよい）'], 'a11_torii.png', f"""{STYLE}

A single map object for a top-down 2D RPG exploration map on mobile: a big red Japanese torii gate, seen from the same nearly overhead view with a slight tilt as the attached map illustration, matching its art style, colors and lighting exactly (a summer shrine festival at dusk, warm lantern light from below).
The torii stands upright facing the viewer: two round vermilion pillars with black bases, a black curved top beam (kasagi) and a red tie beam (nuki), a thick straw shimenawa rope with white paper zigzags hanging between the pillars. The whole torii fills about 80% of the image width.
Square 1:1 image, plain pure white background, nothing else: no ground, no paving, no shadow on the ground, no lions, no lanterns, no people, no letters anywhere.""", '下をくぐる物は、部屋の絵に描きこまず別の絵にする（ゲームが仲間の上に重ねる）。白い背景のまま送ってくれればよい')

AE_TAIL = """Follow the attached layout sketch exactly (a 24 by 24 grid, one square = one step): light sand areas are walkable ground, dark brown areas are buildings, stalls, trees and other things you cannot walk through, blue marks the openings at the edges (the blue is only a guide: do not paint blue squares, just let the path continue out through the edge there). Sand areas with diagonal hatching are walkable ground lying in the deep shadow cast by the stalls or trees right beside it (only a shadow on the ground, nothing overhead; a place where you could hide). Walkable areas must be clearly distinguishable from non-walkable objects at a glance: keep walkable ground open and plain (stone paving, packed earth, gravel), and give every non-walkable object a solid, readable shape. Do not draw the hatching or grid lines themselves.
Nothing may hang over the walkable ground: no awnings, roofs, tree branches, cables or lantern strings above the light areas. Tall things stay entirely inside the dark areas, so characters walking on the light areas are never hidden by anything.
Do NOT draw any of these, because the game places them as separate small pictures: treasure boxes, crates, lanterns on posts, a generator, a hand cart, masks or mask display boards, a vending machine, a bamboo thicket, a broken wooden gate, wooden board walls across the paths, people or crowds.
Absolutely no letters or text anywhere: signs, banners and posters are blank or have simple patterns only."""


def a11_room(scene):
    return f"""{STYLE}

Top-down map illustration for a mobile RPG exploration scene. Square 1:1 image (1024×1024). A nearly overhead view with only a slight tilt, flat projection without strong perspective, so a square grid can be laid over it. No people and no characters. Match the art style, colors and lighting of the attached map illustration (a Japanese summer shrine festival at dusk in the late Heisei era, warm lantern light).
{scene}
{AE_TAIL}"""


AE_ROOMS = [
    ('部屋1：縁日の入口', 'fest2_gate', 'Scene: the entrance of a shrine festival. At the bottom, a wide stone-paved forecourt where you arrive (closed at the bottom by a low stone wall and shrubs). A straight stone-paved approach runs up the middle to the opening at the top edge. Do NOT draw a torii gate: the game places the torii as a separate picture over the approach just above the forecourt, so keep that part of the approach plain stone paving (a pair of stone komainu guardian lions may sit on the dark squares on both sides). Festival stalls with striped awnings line both sides of the approach; the hatched strips are the deep shadow beside them. A side path branches off to the left edge, toward the back of the stalls. At the upper right, a small dead-end nook behind the stalls.'),
    ('部屋6：社の森', 'fest2_woods', 'Scene: the quiet woods behind a small Japanese shrine on a summer night. At the very top edge, the front of a small wooden shrine building (partly cut off by the top edge) with a little offering box and a rope, in front of it a small open yard of gravel. In the center, a cross-shaped pond (the light-blue squares in the sketch) with STEPPING STONES running through it in a cross shape, surrounded by moss and stone. A gravel path loops around the pond between tall cedar trees and stone lanterns. Small side nooks at the left edge and the right edge (keep them open ground). The hatched strip at the left is in the deep shadow of the trees beside it. The festival lights glow faintly through the trees from the bottom, where the path leads down to the plaza.'),
]
for name, rid, scene in AE_ROOMS:
    add(name + '（届いた。このまま使う）', [AE_SK + f'room_{rid}.png', AE_MAP], f'map_{rid}.png', a11_room(scene))

# 2026-11-23：届いた屋台の裏・裏通り・広場・東の屋台は、マス目の下絵に合わせようとして、道を四角い生け垣で囲んだ迷路のような絵になり、
# しかも下絵からずれた（屋台が歩ける所に乗った）。「絵が先、マス目は後」に変えた：下絵を付けず、自然な風景として頼み、
# 届いた絵に Claude がマス目を合わせ、仕掛け・宝箱・敵を置き直す（docs/milestones/M3_explore_feel.md の 7.）
AE_REF = 'map_fest2_gate.png（届いた縁日の入口の絵）'
AE_FREE_TAIL = """Compose it as a believable, lived-in real place first, like a carefully hand-crafted map of a classic console JRPG, painted in this anime style. The walkable ground is simply the open ground between things: its edges are irregular and its width changes naturally (wider in front of stalls, narrow between crates or trees). Paths are shaped by stalls, tents, trees, fences, buildings, slopes and low stone retaining walls, NOT by neat hedges or curbs. Do not outline the paths with trimmed hedge walls, stone curbs or straight borders, and avoid a symmetrical, grid-like or maze-like layout. Add a little height variety (a few stone steps, a slope, a low wall) and small natural details on the non-walkable parts (grass tufts, roots, stones, cables, buckets, cardboard boxes).
Still keep it readable as a game map: walkable ground must be clearly distinguishable from non-walkable things at a glance, and every non-walkable thing has a solid, readable shape.
Nothing may hang over the walkable ground: no awnings, roofs, tree branches, cables or lantern strings above it, so characters walking there are never hidden.
Do NOT draw any of these, because the game places them as separate small pictures: treasure boxes, wooden crates with cloths, lanterns on posts, a generator, a hand cart, fox masks or mask display boards, a vending machine, a bamboo thicket, a broken wooden gate, wooden board walls across the paths, people or crowds. Leave plain open ground where the text says one of them will stand.
Absolutely no letters or text anywhere: signs, banners and posters are blank or have simple patterns only."""


def a11_room_free(scene, exits):
    return f"""{STYLE}

Top-down map illustration for a mobile RPG exploration scene. Square 1:1 image (1024×1024). No people and no characters. Match the art style, colors and lighting of the attached map illustration exactly (a Japanese summer shrine festival at dusk in the late Heisei era, warm lantern light).
Camera: ONE consistent three-quarter top-down view for everything in the image, like a classic console JRPG map: the camera looks down at about 50 degrees from the bottom of the image, so every object shows its top and its front side (the side facing the bottom of the image). Every tent, building, wall, stair, fence and crate is drawn from exactly this same angle and direction; nothing is seen from the side, from a different angle or in a different perspective. Vertical edges stay vertical, no wide-angle distortion.
Scale: a square grid of 24 by 24 steps will be laid over the image later. One step is about one person's shoulder width, about the size of one beer crate; a stall tent is about 3 steps wide, a door about 1 step wide. Keep every object at this one consistent scale.
Density: a real place is cramped and cluttered. Open ground is mostly 2 to 4 steps wide, with at most one small open space; things stand along the paths and in clusters, not only pushed against the edges of the image, and no large empty areas. Every thing has a reason to be where it is (stacked where the stall keepers would put it, cables running from a stall to where power is needed).
{scene}
Exits: {exits} Every other edge of the image is closed (trees, fences, stalls or buildings), with no other way out.
{AE_FREE_TAIL}"""


AE_FREE = [
    ('部屋2：屋台の裏（作り直し）', 'fest2_backyard',
     'Scene: the cramped, messy backyard behind the festival stalls, where the stall keepers store their things. Packed earth, puddles, cables on the ground, piles of folding tables, beer crates and tarps.\n'
     'Upper left: a small storage corner with the backs of three small tents in a row against the trees: a BLUE tent, a RED tent and a YELLOW tent (left to right). In front of each tent, leave a small patch of open ground (the game puts a wooden crate beside each tent).\n'
     'Center: an open clearing where the stall keepers work, with open ground in its middle (the game puts a small generator there). Thick power cables run from the clearing down toward the bottom part.\n'
     'Bottom: a dark, quiet side area beyond the clearing, a path that loops around a big pile of stall equipment under tarps (the festival lights do not reach here). At the far left end of this loop, a short dead end against an old wooden fence (the game puts a broken garden gate there).\n'
     'Left side: a strip in the deep shadow of a hanging tarp wall, where you could hide.',
     'one opening at the middle of the right edge (back to the festival entrance) and one opening at the top edge a little right of the center (to the back alley).'),
    ('部屋3：屋台の裏通り（作り直し）', 'fest2_lane',
     'Scene: narrow, winding back alleys behind the festival stalls, between the rear walls of stalls, stacked paper lantern boxes, coolers, folding chairs and tarps, with trees in the gaps.\n'
     'The alleys form ONE big loop around a block of stalls in the middle, so you can walk around it either way.\n'
     'Left side of the loop: a long, gentle downhill slope paved with old stones, going down from the top left toward the bottom (show the slope with a ramp and a few low steps). The top of the slope is a small flat spot (the game puts a hand cart there). At the foot of the slope, the alley is closed by a wall of old boards (the game draws it), so at first you must walk around the long way.\n'
     'Upper right: a short dead-end alley, ending in a quiet corner (the game puts a fox mask on the ground there).\n'
     'Middle: a small shadowy rest corner tucked into the block of stalls, open to the left part of the loop, with a few folding chairs.',
     'one opening at the bottom edge a little left of the center (down to the backyard) and one opening at the right edge a little below the center (to the festival plaza). No opening at the top edge.'),
    ('部屋4：縁日の広場（作り直し）', 'fest2_plaza',
     'Scene: the lively central plaza of the shrine festival, the most festive place in the area. A wide, roughly round open plaza of old stone paving and packed earth, its edges shaped by festival stalls, trees and a low stone wall, not by straight borders.\n'
     'Lower center: a tall wooden yagura (festival drum tower) wrapped in red-and-white cloth, with a big drum and paper lanterns hanging on the tower itself. Leave open ground on its left, on its right and just below it (the game puts three lanterns on posts there).\n'
     'Top center: old stone steps climbing up through the trees toward the shrine woods, with a small open space at their foot (a resting spot).\n'
     'Lower right: a narrow side passage between a stall and the trees, leading to a small hidden nook behind the yagura (the game blocks the passage with a crowd of people at first).\n'
     'Upper left: a quiet corner in the deep shadow of a stall, where you could hide. Stalls stand around the edge of the plaza, never in the middle of the open ground.',
     'one opening at the bottom edge in the center (to the entrance), the stone steps at the top edge in the center (to the woods), one opening at the left edge a little below the middle (to the back alley) and one opening at the right edge a little below the middle (to the east stalls).'),
    ('部屋5：東の屋台（作り直し）', 'fest2_east',
     'Scene: a busy, crooked side street of the shrine festival, lined with stalls, with trees and the backs of old houses behind them.\n'
     'Top: a row of four small stalls along the top, facing down onto the street (draw only their roofs and back walls; the game puts their front counters at the street side). In front of them, the street is wide open ground.\n'
     'Center: a shooting gallery stall with targets, and below it a goldfish-scooping stall with a wide blue water tank. Between and behind these two stalls, a small hidden backyard of packed earth, reached only through a narrow gap from the left (the game closes the gap with boards at first).\n'
     'The street loops all the way around the two middle stalls. At the bottom right, the street ends in a quiet dead end with a little open space (a strong guardian waits there).\n'
     'A strip in the deep shadow of a stall on the left of the street and another on the right, where you could hide.',
     'only one opening, at the left edge a little below the middle (back to the plaza). No opening at the top, the right or the bottom edge.'),
]
for name, rid, scene, exits in AE_FREE:
    add(name, [AE_REF], f'map_{rid}.png', a11_room_free(scene, exits), '下絵は付けない。添付は、届いた縁日の入口の絵（絵柄をそろえるため）')


# ---- AF. 地面の絵と部品（段階273 の試し） ----
section('AF. 地面の絵と部品で組む部屋（段階273 の試し：屋台の裏）', '1枚絵に歩ける所を後から合わせると、細かい所で物の上を歩けてしまった（2026-11-23 開発者）。部屋を「物のない地面の絵」と「1つずつの部品（白い背景）」に分け、Claude が組み立てる。通れない所は部品の足もとから決まり、奥・手前の重なりも正しくなる。まず屋台の裏の1部屋で試す（`docs/milestones/M3_explore_feel.md` の 8.）。添付は、届いた屋台の裏の絵（`map_fest2_backyard.png`。絵柄と色をそろえるため）')
AF_REF = 'map_fest2_backyard.png（届いた屋台の裏の絵）'
AF_CAM = """Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration's art style, colors and dusk lighting exactly (warm lantern light, soft shadows falling toward the bottom right)."""


def af_parts(rows, cols, cells, extra=''):
    lines = '\n'.join(f'- Row {i // cols + 1}, column {i % cols + 1}: {c}' for i, c in enumerate(cells))
    return f"""{STYLE}

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
{AF_CAM}
Layout: a grid of {rows} rows by {cols} columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
{lines}{extra}"""


add('地面の絵：屋台の裏（物を置かない地面だけ）', [AF_REF], 'ground_fest2_backyard.png', f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place all the objects (tents, crates, sheds, piles, barrels) on top of it later as separate pictures.
{AF_CAM}
Scene: the ground of a cramped backyard behind the festival stalls of a Japanese summer shrine festival at dusk. Packed earth with small gravel, a few shallow puddles reflecting the dusk sky, tufts of grass along the edges, two thick black power cables lying on the ground and curving from the upper middle down to the lower part.
Across the lower third of the image, a low old stone retaining wall (about knee high) runs from the left edge to the right edge, with a short flight of stone steps in it a little right of the center, so the bottom part of the ground is one step lower and darker.
Edges: the image is framed by dense trees and bushes along the top, the left and the bottom edges, and an old wooden fence along the right edge, EXCEPT two openings: a narrow dirt path leaving through the top edge a little right of the center, and a dirt path leaving through the right edge just above the middle.
Keep everything inside the frame open, flat ground: absolutely NO tents, stalls, crates, boxes, tables, chairs, sheds, buildings, barrels, coolers, tarps, fences inside the area, people or lanterns. Absolutely no letters or text anywhere.""", '試しの1枚目。地面と、縁の木・塀だけ')
add('部品1：屋台の裏の大きな物', [AF_REF], 'parts_backyard1.png', af_parts(3, 3, [
    'the back of a small BLUE festival tent (a pop-up canopy tent with blue sheet walls, seen from behind), about 3 steps wide.',
    'the same kind of tent in RED, the same size.',
    'the same kind of tent in YELLOW, the same size.',
    'a big pile of stall equipment covered with a blue tarp tied with rope, with folding tables, a barrel and a cooler at its sides, about 7 steps wide and 3 steps deep (let it fill the cell width).',
    'a small old wooden storage shed with a grey tiled roof and a closed wooden door, about 3 steps wide.',
    'a corner of an old Japanese wooden house with a tiled roof and one warmly lit window, about 4 steps wide.',
    'a stack of folding tables and folded metal chairs leaning together, about 2 steps wide.',
    'a stack of cardboard boxes and wooden crates, about 2 steps wide.',
    'a blue tarp thrown over a small table, about 2 steps wide.',
]), '地面の絵がうまくいったら')
add('部品2：屋台の裏の小さな物', [AF_REF, 'parts_backyard1.png（上で作った絵）'], 'parts_backyard2.png', af_parts(3, 4, [
    'a stack of red plastic beer crates (two high).',
    'a stack of yellow plastic beer crates (two high).',
    'two metal beer kegs side by side.',
    'a blue-and-white picnic cooler box.',
    'a metal drum barrel.',
    'two metal buckets.',
    'a coil of rope.',
    'a few bamboo poles and long wooden boards leaning against nothing, standing upright in a small bundle.',
    'a short section of old wooden fence, horizontal, about 3 steps wide.',
    'a short section of old wooden fence seen from the side (running from top to bottom of the cell), about 3 steps long.',
    'a small low bush with a few yellow-green leaves.',
    'a moss-covered rock.',
], ' Match the attached parts sheet exactly in scale, view and style.'))

# ---- AG. 残りの5部屋の地面の絵と部品（段階274） ----
section('AG. 残りの5部屋の地面の絵と部品（段階274）', '屋台の裏の試し（段階273）が「とてもいい感じ」だった（2026-11-23 開発者）ので、残りの5部屋も地面の絵と部品で組む。添付は、どれも届いた屋台の裏の地面の絵（`ground_fest2_backyard.png`）と部品の絵（`parts_backyard1.png`）。絵柄・角度・大きさをそろえるため。部品は白い背景のまま送ってくれればよい。屋台の裏の部品（テント・箱・樽など）は使い回すので、ここには新しい物だけ')
AG_REF = ['ground_fest2_backyard.png（届いた屋台の裏の地面の絵）', 'parts_backyard1.png（届いた屋台の裏の部品の絵）']


def ag_ground(scene):
    return f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place all the objects (stalls, tents, trees, lanterns, people) on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale, colors and dusk lighting.
{AF_CAM}
{scene}
Keep everything inside the frame open ground: absolutely NO stalls, tents, crates, boxes, tables, benches, lanterns on posts, stone lanterns, guardian statues, free-standing trees inside the area, buildings inside the area, people or text. Absolutely no letters or text anywhere."""


add('地面の絵：縁日の入口', AG_REF, 'ground_fest2_gate.png', ag_ground(
    'Scene: the entrance of a summer shrine festival at dusk. A straight stone-paved approach (about 6 steps wide) runs from a wide stone-paved forecourt at the bottom up through the middle to the top edge, where it leaves the image. About 9 steps from the bottom, a side path of packed earth branches off to the LEFT and leaves through the left edge. Along both sides of the approach, strips of packed earth (about 3 steps wide) where the stalls will stand. A small dead-end nook of packed earth at the upper right. The forecourt at the bottom is closed by a low stone wall with shrubs along the bottom edge. The rest of the edges are dense trees and bushes.'))
add('地面の絵：屋台の裏通り', AG_REF, 'ground_fest2_lane.png', ag_ground(
    'Scene: narrow winding back alleys of packed earth behind the festival stalls at dusk. The alleys make ONE big loop around a large empty block of packed earth in the middle (where the stalls will stand). The left side of the loop is a long gentle downhill slope paved with old stones with a few low steps, running from the top left down to the bottom left, between a low mossy stone wall on its left and a strip of packed earth on its right. Exits: a path leaves through the bottom edge a little left of the center, and another through the right edge a little below the middle. The top edge, the left edge and the rest of the edges are dense trees and old wooden fences. A short dead-end alley at the upper right.'))
add('地面の絵：縁日の広場', AG_REF, 'ground_fest2_plaza.png', ag_ground(
    'Scene: the central plaza of a summer shrine festival at dusk: a wide, roughly round open plaza of old stone paving and packed earth, its edge irregular. At the top center, old stone steps (about 4 steps wide) climb up and leave through the top edge toward the shrine woods. Paths leave through the bottom edge in the center, the left edge a little below the middle and the right edge a little below the middle. Around the plaza, strips of packed earth where the stalls will stand. The corners and the rest of the edges are dense trees and bushes.'))
add('地面の絵：東の屋台', AG_REF, 'ground_fest2_east.png', ag_ground(
    'Scene: a crooked side street of packed earth at a summer shrine festival at dusk. The street makes ONE loop around a large empty block of packed earth in the middle (where two big stalls will stand), with a wide part along the top. At the bottom right, the street ends in a small quiet open dead end. Only one exit: a path leaves through the left edge a little below the middle. Along the top edge, a strip of packed earth where a row of stalls will stand, and behind it, the dark tiled roofs of old houses along the very top edge. The bottom edge is the tiled roofs of old houses and bushes; the right edge is trees and an old wooden fence.'))
add('地面の絵：社の森', AG_REF, 'ground_fest2_woods.png', ag_ground(
    'Scene: the quiet grove behind a small Japanese shrine on a summer night, the ground of gravel and moss. At the very top center, the front of a small wooden shrine building with an offering box and a straw rope, partly cut off by the top edge (this building IS part of the ground picture). In front of it, a gravel yard. In the center, a cross-shaped pond with STEPPING STONES running through it in a cross (part of the ground picture), with mossy stones along its banks. A gravel path loops around the pond. A small side nook at the left edge and one at the right edge, both open gravel. The path leaves through the bottom edge in the center, down toward the festival. The rest of the edges are the dark trunks and roots of tall cedar trees and bushes (but no free-standing trees inside the area).'))
add('部品3：屋台と石の物', AG_REF, 'parts_fest_a.png', af_parts(3, 3, [
    'a festival food stall seen from the FRONT (its counter facing the viewer), with a RED-and-white striped awning, a wooden counter, a few blank paper lanterns hanging from the awning (no letters), about 3 steps wide.',
    'the same kind of stall with a BLUE-and-white striped awning, the same size.',
    'the same kind of stall with a GREEN-and-white striped awning, the same size.',
    'the BACK of a festival stall (seen from behind): a plain tarp back wall, wooden frame, a few boxes stacked against it, about 3 steps wide.',
    'a stone komainu guardian lion on a stone pedestal, facing RIGHT, about 1 step wide.',
    'the same stone komainu guardian lion facing LEFT (mirror pose, mouth closed).',
    'a traditional stone lantern (ishidoro) with a warm light glowing inside, about 1 step wide and 2 steps tall.',
    'a tall cedar tree with a thick trunk and dark green layered foliage, about 3 steps wide (let it fill the cell height).',
    'a round leafy deciduous tree with yellow-green leaves lit by dusk light, about 3 steps wide (let it fill the cell height).',
]), '地面の絵がそろってからでよい')
add('部品4：大きな屋台とやぐら', AG_REF, 'parts_fest_b.png', af_parts(2, 2, [
    'a tall wooden yagura festival drum tower wrapped in red-and-white cloth, with a big taiko drum on its upper stage and paper lanterns hanging on the tower itself, about 4 steps wide (let it fill the cell height).',
    'a shooting gallery stall (shateki) seen from the front: a red-and-white striped awning, a shelf of small prizes and targets at the back, a counter with toy cork guns, about 5 steps wide (let it fill the cell width).',
    'a goldfish-scooping stall (kingyo-sukui) seen from the front: a blue awning and a wide shallow blue water tank with small red goldfish, about 5 steps wide (let it fill the cell width).',
    'a row of two old Japanese wooden houses with dark tiled roofs and warmly lit windows, seen from the front, about 6 steps wide (let it fill the cell width).',
], ' Match the attached parts sheet exactly in scale, view and style.'))
add('部品5：小さな物と草木', AG_REF, 'parts_fest_c.png', af_parts(3, 4, [
    'a stack of wooden boxes for paper lanterns, with a few folded paper lanterns on top.',
    'a simple wooden bench.',
    'a blank wooden signboard on two legs (no letters).',
    'a low bush of blue hydrangea flowers.',
    'a short section of low mossy stone wall, horizontal, about 3 steps wide.',
    'a short section of bamboo fence, horizontal, about 3 steps wide.',
    'a small wooden offering box with a straw rope above it, about 1 step wide.',
    'a tall bundle of bamboo stalks with leaves (a small bamboo thicket), about 2 steps wide.',
    'a big moss-covered rock, about 2 steps wide.',
    'a cluster of tall grass and fern.',
    'a wooden water barrel with a ladle.',
    'two folding chairs and a small folding table.',
], ' Match the attached parts sheet exactly in scale, view and style.'))

# ---- AH. 横向きの屋台と、頭の上の提灯のひも（段階275） ----
section('AH. 横向きの屋台と、頭の上の提灯のひも（段階275）', '組み立てた部屋が本物っぽくない（2026-11-23 開発者）。屋台がみんな下を向いている・物をつなぐ物がない、を直す。添付は、届いた部品の絵（`parts_fest_a.png`。正面の屋台が描いてある）と、地面の絵（`ground_fest2_gate.png`）。白い背景のまま送ってくれればよい')
AH_REF = ['parts_fest_a.png（届いた屋台の部品の絵）', 'ground_fest2_gate.png（届いた入口の地面の絵）']
add('部品6：横向き・角の屋台', AH_REF, 'parts_fest_d.png', af_parts(3, 3, [
    'the SAME kind of festival food stall as the attached sheet, with a RED-and-white striped awning, but turned to face LEFT: we see its left side with the counter and awning opening toward the left, its back wall on the right, about 2 steps wide and 3 steps deep (deeper than wide).',
    'the same stall with a BLUE-and-white striped awning, turned to face LEFT, the same size.',
    'the same stall with a GREEN-and-white striped awning, turned to face LEFT, the same size.',
    'the same stall with a RED-and-white striped awning, turned to face RIGHT (mirror of the left-facing one), the same size.',
    'the same stall with a BLUE-and-white striped awning, turned to face RIGHT, the same size.',
    'the same stall with a GREEN-and-white striped awning, turned to face RIGHT, the same size.',
    'a festival food stall at a CORNER, with an L-shaped counter open toward the front and the left, a yellow-and-white striped awning, about 3 steps wide.',
    'a tall cloth festival banner (nobori) on a pole, plain red with a white border, no letters, about 1 step wide and 3 steps tall.',
    'a small cart-style food stall with a big steaming pot (like an oden or yakisoba cart), a short red noren curtain without letters, about 2 steps wide.',
], ' Match the attached parts sheet exactly in scale, view, lighting and style: the left- and right-facing stalls must look like the same front-facing stalls of the attached sheet, only turned 90 degrees.'))
add('部品7：頭の上の提灯のひも', AH_REF, 'parts_fest_e.png', f"""{STYLE}

A sheet of overhead decorations for a top-down 2D RPG map on mobile. The game draws them ABOVE the characters, as if hanging in the air between festival stalls.
{AF_CAM}
Layout: 3 rows on a plain pure white background, one decoration per row, each one stretched across the whole width of the image, with clear white space between the rows. No ground, no shadows on the ground, no poles, no people, no letters anywhere.
- Row 1: a long string of small round red and white paper festival lanterns hanging from a single rope that sags gently in the middle, the lanterns softly glowing.
- Row 2: a long string of small triangular colorful festival pennant flags on a rope, sagging gently.
- Row 3: a long rope with paper lanterns of mixed colors (red, white, yellow), sagging a little more, the lanterns glowing warmly.
Each string must be thin and airy, so the ground under it stays clearly visible.""", '横に長い3本。ゲームが屋台から屋台へ張り渡して、仲間の上に重ねる')

# ---- AI. 案3：道も屋台も作り直す（段階276。まず入口） ----
section('AI. 案3：入口の地面の絵と、屋台の種類（段階276）', '開発者：プレイヤーが感じる質を重視して、道も屋台も作り直す（2026-11-23）。屋台は正面向きの絵だけを使い、屋台の並ぶ通りを横に走らせる。通りの上側の屋台は表（売り場）、下側の屋台は裏が見える（画面は南から見下ろすので）。まず入口の1部屋で試す（`docs/milestones/M3_explore_feel.md` の 9.）。添付は、届いた屋台の裏の地面の絵（`ground_fest2_backyard.png`）と部品の絵（`parts_fest_a.png`）。地面の絵は、作りの下書き（`docs/sketches/a11_v3/gate_plan.png`）も添付する。部品は白い背景のままでよい')
AI_REF = ['ground_fest2_backyard.png（届いた屋台の裏の地面の絵）', 'parts_fest_a.png（届いた屋台の部品の絵）']
add('地面の絵：入口（案3）', ['docs/sketches/a11_v3/gate_plan.png（作りの下書き）'] + AI_REF, 'ground3_fest2_gate.png', f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place all the stalls, trees, lanterns and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale, colors and dusk lighting.
{AF_CAM}
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Scene: the entrance of a summer shrine festival at dusk.
- Bottom: a wide stone-paved forecourt where you arrive, closed at the bottom by a low stone wall and shrubs.
- From the forecourt, a short stone-paved approach (about 4 steps wide) goes straight up to a wide festival street.
- Across the middle of the image, a wide horizontal festival street of packed earth (about 4 to 5 steps tall) runs from the LEFT edge (where it leaves the image) to the right side, where it ends at trees. This is where the stalls will line up, so keep it open and wide.
- Above the street: a long strip of packed earth (about 2 steps tall) along the street where a row of stalls will stand, and behind it small open back yards of packed earth in the upper left and upper right corners.
- In the top center, the stone approach continues from the street straight up and leaves through the top edge (about 4 steps wide).
- Below the street, on both sides of the short approach: a strip of packed earth where the backs of stalls will stand, and below it quiet garden areas with moss, gravel and low shrubs (no free-standing trees; the game places trees, lanterns and statues).
- The rest of the edges: dense trees and bushes.
Keep everything inside the frame open ground: absolutely NO stalls, tents, crates, tables, benches, lanterns, statues, free-standing trees, buildings, torii, people or text. Absolutely no letters or text anywhere.""", '下書きは「どこに何があるか」の目安。四角い形をまねしないよう頼んでいる')
add('部品8：屋台の種類（正面）', AI_REF, 'parts_stalls_front.png', af_parts(3, 3, [
    'a takoyaki stall seen from the front: a red-and-white striped awning, a round iron takoyaki griddle with steam rising, about 3 steps wide.',
    'a cotton candy (wataame) stall: a pink-and-white awning, colorful cotton candy bags hanging along the front (plain bags, no characters, no letters), about 2 steps wide.',
    'a candy apple (ringo-ame) stall: a red awning, rows of shiny red candy apples on sticks standing in a stand, about 2 steps wide.',
    'a water yo-yo fishing stall (yoyo-tsuri): a light-blue awning, a long shallow blue pool with floating colorful water balloons, about 4 steps wide.',
    'a ring toss stall (wanage): a green awning, rows of small prizes on stepped shelves inside, a few rings on the counter, about 3 steps wide.',
    'a shaved ice (kakigori) stall: a white-and-blue awning with a wave pattern (no letters), an ice shaving machine and colorful syrup bottles on the counter, about 2 steps wide.',
    'a yakisoba stall: an orange awning, a big iron griddle with noodles and steam rising, about 3 steps wide.',
    'a chocolate banana stall: a yellow awning, rows of chocolate-covered bananas with sprinkles standing on the counter, about 2 steps wide.',
    'a festival toy stall: a purple awning, small toys, pinwheels and balloons hanging (no characters, no letters), about 3 steps wide.',
], ' Match the attached parts sheet exactly in scale, view, lighting and style. All stalls face the viewer (front view, counters toward the bottom of the image). Vary the roof shapes a little (flat awning, pitched tent roof, scalloped edge) so the row does not look copy-pasted.'))
add('部品9：屋台の裏（いろいろ）', AI_REF + ['parts_stalls_front.png（上で作った絵）'], 'parts_stalls_back.png', af_parts(2, 3, [
    'the BACK of a small festival stall seen from behind: a plain light tarp back wall with a red awning edge visible on top, a cooler and a stack of red crates leaning against it, about 2 steps wide.',
    'the BACK of a medium festival stall: a blue tarp back wall, a propane gas cylinder and a folded chair beside it, about 3 steps wide.',
    'the BACK of a wide festival stall: a striped tarp back wall, cardboard boxes, a water tank and cables on the ground, about 4 steps wide.',
    'the BACK of a stall with a pitched tent roof: a beige tent back wall, a bucket and a broom leaning against it, about 3 steps wide.',
    'the BACK of a stall: a wooden back wall with an exhaust pipe and a little steam, a small generator beside it with a cable running away, about 3 steps wide.',
    'the BACK of a small stall: a green tarp back wall with rope ties, a trash bag and a stack of empty plastic trays, about 2 steps wide.',
], ' Match the attached parts sheets exactly in scale, view, lighting and style. These are the same kind of stalls seen from behind, as they would look from the street behind them.'))
add('部品10：通りの暮らしの物', AI_REF, 'parts_street.png', af_parts(3, 4, [
    'a festival trash station: two plastic bins with bags, a small blank sign on a pole (no letters).',
    'two bicycles parked side by side, one with a basket.',
    'a metal tub full of ice water with glass ramune bottles.',
    'a small portable generator with a thick cable coiled beside it.',
    'a stack of empty beer crates and a folded tarp.',
    'a wooden low bench with a paper fan left on it.',
    'a short red carpet-covered resting bench (like at a tea house) with a red parasol, about 2 steps wide.',
    'a cluster of three paper lanterns on a short bamboo stand.',
    'a small round stone water basin (tsukubai) with a bamboo ladle.',
    'a low pile of firewood and a straw broom.',
    'a wooden sake barrel display: three barrels stacked in a pyramid.',
    'a big potted plant (a pine bonsai in a ceramic pot).',
], ' Match the attached parts sheet exactly in scale, view, lighting and style.'))

# ---- AJ. 横向きの屋台（作り直し。段階277） ----
section('AJ. 横向きの屋台（作り直し。段階277）', '段階275 の横向きの屋台は、角から見た細長い箱のようで不自然だった。L字の角の屋台も不自然なので使わない（2026-11-24 開発者）。見え方を細かく決めて頼み直す。添付は、届いた正面の屋台の絵（`parts_stalls_front.png`）と入口の地面の絵（`ground3_fest2_gate.png`）。白い背景のままでよい。右向きがそろわない時は、左向きを Claude が左右反転して使う')
add('部品11：横向きの屋台', ['parts_stalls_front.png（届いた正面の屋台の絵）', 'ground3_fest2_gate.png（届いた入口の地面の絵）'], 'parts_stalls_side.png', af_parts(2, 3, [
    'the takoyaki stall of the attached sheet (red-and-white striped awning), turned 90 degrees so its counter faces LEFT.',
    'the candy apple stall of the attached sheet (red awning), turned 90 degrees so its counter faces LEFT.',
    'the yakisoba stall of the attached sheet (orange awning), turned 90 degrees so its counter faces LEFT.',
    'the same takoyaki stall turned 90 degrees so its counter faces RIGHT (an exact mirror image of the first one).',
    'the same candy apple stall facing RIGHT (an exact mirror image of the second one).',
    'the same yakisoba stall facing RIGHT (an exact mirror image of the third one).',
], """
How a side-facing stall must look in this camera view (very important): the camera looks down from the bottom of the image at about 50 degrees, exactly like the attached front-facing stalls, and the stall is simply rotated in place. So we see:
1. The ROOF mostly from above: a long rectangle that runs from top to bottom of the cell (taller than wide on the screen, about 2 steps wide and 3 steps tall), with the striped awning edge hanging down along its long side on the counter side.
2. At the bottom of the object, the SHORT END of the stall facing the viewer: one narrow side panel or curtain about 2 steps wide, with the counter's end visible.
3. Along the counter side, under the awning, the counter and the goods seen from above at a steep angle (griddles, apples, noodles). The other long side is a plain tarp back wall, seen only as a thin strip.
It is NOT a box seen from a corner, NOT a two-point perspective view, and NOT a front view squeezed narrow. Vertical poles stay perfectly vertical. Same scale, colors, lighting and line style as the attached front-facing stalls."""), '見え方を細かく指示した。うまくいかない時は「屋根は上から見て縦に長い四角。角から見た箱にしない」と一言足す')

# ---- AK. 案3：東の屋台（段階279） ----
section('AK. 案3：東の屋台の地面の絵（段階279）', '入口と同じ作り方（屋台の通りを横に、上は表・下は裏）。上の屋台の列の裏に、隠し通路（誘導なし）。添付は、作りの下書き（`docs/sketches/a11_v3/east_plan.png`）と、届いた入口の地面の絵（`ground3_fest2_gate.png`。絵柄をそろえるため）。屋台・植え込み・自販機などはゲームが置く')
add('地面の絵：東の屋台（案3）', ['docs/sketches/a11_v3/east_plan.png（作りの下書き）', 'ground3_fest2_gate.png（届いた入口の地面の絵）'], 'ground3_fest2_east.png', f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place all the stalls, shrubs, vending machine and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale, colors and dusk lighting.
{AF_CAM}
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Scene: a busy side street of a summer shrine festival at dusk, between old Japanese houses.
- Top edge (about 3 steps tall): the dark tiled roofs and back walls of old wooden houses.
- Right below the houses: a very narrow strip of packed earth (about 1 step) running along the house walls from left to right, ending in a tiny open nook at the upper right. (Stalls will stand in front of it and hide it.)
- Below that: a long strip of packed earth (about 2 steps tall) where a row of stalls will stand, with a narrow 1-step gap at its far left next to the house wall.
- Across the middle: a wide main street of packed earth (about 4 to 5 steps tall) that leaves the image through the LEFT edge (a little above the middle) and ends at the right side against a wooden fence.
- Below the main street: a strip of packed earth for the backs of stalls, and in its center a small enclosed backyard of packed earth (about 4 by 3 steps), surrounded on its sides and bottom by low plank walls.
- Lower part: a second street of packed earth (about 3 steps tall) running left to right, connected to the main street by narrow side lanes along the left and right edges, so the streets make a loop.
- At the bottom, a little right of the center, a small quiet dead-end nook of packed earth.
- The rest of the edges: house roofs, wooden fences and dense bushes.
Keep everything inside the frame open ground: absolutely NO stalls, tents, crates, tables, benches, lanterns, vending machines, shrubs inside the area, people or text. Absolutely no letters or text anywhere.""", '入口の地面の絵と同じく、下書きは位置の目安')

# ---- AL. 探索の地図に立つ写しの人（二頭身。段階280） ----
section('AL. 探索の地図に立つ写しの人（二頭身。段階280）', '話しかけられる写しの人が、灰色の丸で目立たず分かりにくい（2026-11-24 開発者）。歩く二頭身（`public/assets/sprites/walk_akari.webp`）と同じ絵柄・大きさの、立っている二頭身を頼む。ゲームの側で少しセピアに染めて「写し」に見せるので、ふつうの色で作る。白い背景のままでよい')
add('写しの人の二頭身（6人）', ['public/assets/sprites/walk_akari.webp（歩く二頭身のあかり。絵柄と大きさの見本）'], 'talkers_chibi.png', f"""{STYLE}

A sheet of chibi characters for a top-down 2D RPG on mobile. Match the attached chibi sprite sheet EXACTLY in art style, two-heads-tall proportions, outline thickness and the size of the character in each cell.
Layout: a grid of 2 rows by 3 columns on a plain pure white background, every cell exactly the same size (square), one character standing in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. Each character stands facing the viewer (front view), relaxed, with a small friendly gesture. No ground, no shadow, no text, no grid lines.
These are townspeople at a Japanese summer shrine festival in the late Heisei era (around 2005), seen in the dusk light.
- Row 1, column 1: a young woman in her twenties in a navy yukata with a white morning-glory pattern and a yellow obi, hair tied up with a small hair ornament, holding a round paper fan.
- Row 1, column 2: a cheerful cotton candy vendor in his forties: a white twisted headband (hachimaki), a white apron over a dark T-shirt, holding a stick of pink cotton candy.
- Row 1, column 3: a kind goldfish-scooping stall keeper in his sixties: short gray hair, a navy happi coat, rolled-up sleeves, holding a small paper scoop (poi).
- Row 2, column 1: a small boy of about 7 in a jinbei (summer festival wear), holding a balloon on a string.
- Row 2, column 2: a gentle old woman in a plain gray kimono with a small purse, hands folded.
- Row 2, column 3: a high school boy in a plain T-shirt and shorts with a towel around his neck, holding a bottle of ramune.
Soft cel shading, clear dark outline so each character reads at a very small size.""", '上の段の3人が、新しい1-1 で話しかけられる人（浴衣の女の人・わたあめ屋・金魚すくいのおじさん）。下の段は、ほかの区画や人混みに使う')

# ---- AM. 案3：縁日の広場（段階282） ----
section('AM. 案3：縁日の広場の地面の絵（段階282）', '入口・東の屋台と同じ作り方。真ん中にやぐら、屋台は広場のふちに広場を向いて並べる（上は表、左右は横向き、下は裏）。添付は、作りの下書き（`docs/sketches/a11_v3/plaza_plan.png`）と、届いた入口の地面の絵（`ground3_fest2_gate.png`）')
add('地面の絵：縁日の広場（案3）', ['docs/sketches/a11_v3/plaza_plan.png（作りの下書き）', 'ground3_fest2_gate.png（届いた入口の地面の絵）'], 'ground3_fest2_plaza.png', f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place the yagura tower, the stalls, benches and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale, colors and dusk lighting.
{AF_CAM}
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Scene: the central plaza of a summer shrine festival at dusk, the liveliest place of the festival.
- A wide, roughly square open plaza of packed earth, with a large area of old stone paving in the center (where the yagura drum tower will stand) and stone-paved paths leading from it to the four exits.
- Top center: old stone steps (about 4 steps wide) climb up between trees and leave through the top edge toward the shrine woods.
- Exits: the stone steps at the top, a stone path through the bottom edge in the center, and dirt paths through the left edge and the right edge in the middle (each about 4 steps wide).
- Around the edge of the plaza, strips of packed earth where stalls will stand: along the top on both sides of the steps, along the left and right sides, and along the bottom on both sides of the bottom path.
- The corners and the rest of the edges: dense trees, bushes and a low old stone wall.
Keep everything inside the frame open ground: absolutely NO yagura, stalls, tents, crates, benches, lanterns, people or text. Absolutely no letters or text anywhere.""", '下書きは位置の目安')

# ---- AN. 祭りのにぎわい（段階283） ----
section('AN. 祭りのにぎわい：通行人と盆踊り（段階283）', '屋台がそろっても「本物の祭りっぽくない」（2026-11-24 開発者）。いちばんの理由は人がいないこと。写しの人の二頭身（`talkers_chibi.png`）と同じ絵柄で、通行人と盆踊りの踊り手を頼む。ゲームの側で少しセピア色にして透かし（写し）、通り抜けられる飾りとして置く。白い背景のままでよい')
add('通行人の二頭身（12人）', ['talkers_chibi.png（届いた写しの人の二頭身。絵柄と大きさの見本）'], 'crowd_chibi.png', f"""{STYLE}

A sheet of chibi townspeople for a top-down 2D RPG on mobile. Match the attached chibi sheet EXACTLY in art style, two-heads-tall proportions, outline thickness and the size of the character in each cell.
Layout: a grid of 3 rows by 4 columns on a plain pure white background, every cell exactly the same size (square), one character in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. No ground, no shadow, no text, no grid lines.
Festival-goers at a Japanese summer shrine festival in the late Heisei era (around 2005). Mix of front views, side views and back views, as if seen walking around the festival:
- Row 1: two teenage girls in bright yukata walking side by side chatting (one character pair in one cell); a father carrying a small child on his shoulders; a young couple in yukata holding hands (back view); an old man in a jinbei fanning himself with a paper fan.
- Row 2: a girl in a red yukata holding a goldfish bag (side view, walking left); a boy with a fox mask pushed up on his head eating a candy apple; a mother in summer clothes holding a toddler's hand (side view, walking right); two middle school boys in T-shirts laughing, one holding a water yo-yo balloon.
- Row 3: a woman in a purple yukata eating shaved ice (front view); a small girl in a jinbei holding a pinwheel (back view); a man in a happi coat carrying a stack of boxes (side view, walking left); an elderly couple in plain summer kimono walking slowly (side view, walking right).
Soft cel shading, clear dark outline so each character reads at a very small size.""", '通り抜けられる飾りとして、屋台の前・道ばたに置く')
add('盆踊りの踊り手（二頭身・8人）', ['talkers_chibi.png（届いた写しの人の二頭身）'], 'bon_dancers.png', f"""{STYLE}

A sheet of chibi bon-odori dancers for a top-down 2D RPG on mobile. Match the attached chibi sheet EXACTLY in art style, two-heads-tall proportions, outline thickness and size.
Layout: a grid of 2 rows by 4 columns on a plain pure white background, every cell exactly the same size (square), one dancer in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. No ground, no shadow, no text, no grid lines.
Bon-odori dancers circling a festival drum tower, all dancing the same simple bon dance in matching summer yukata of different colors (indigo, white, pink, light blue), some with a towel tied on the head, some with a paper fan. Each cell is the same dance pose sequence so they can be animated in a circle:
- Row 1: dancers seen from the side walking to the LEFT: pose A (both hands raised to the upper right, clapping), pose B (hands pushed forward and down), pose C (one foot stepping forward, hands to the left), pose D (turning, hands at the chest).
- Row 2: the same four poses seen from the side walking to the RIGHT (mirror images of row 1).
Soft cel shading, clear dark outline so each dancer reads at a very small size.""", '左向き・右向きの踊りを4コマずつ。やぐらのまわりを輪になって回らせる')

# 一覧に手で書いて頼んだ絵（指示文は台帳 src/data/assets.ts と、git の履歴の docs/ART_QUEUE.md に残っている）
# ---- AO. 案3：屋台の裏通り（段階288） ----
section('AO. 案3：屋台の裏通りの地面の絵（段階288）', '部屋の作り方の型（`docs/design/explore.md` の 2-7）で作る最初の部屋。地面の絵だけを頼み、屋台・木箱・発電機などは、今ある祭りの部品の絵を使い回す。添付は、作りの下書き（`docs/sketches/a11_v3/lane_plan.png`）と、届いた入口の地面の絵（`ground3_fest2_gate.png`）')
add('地面の絵：屋台の裏通り（案3）', ['docs/sketches/a11_v3/lane_plan.png（作りの下書き）', 'ground3_fest2_gate.png（届いた入口の地面の絵）'], 'ground3_fest2_lane.png', f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place the stalls, crates, carts and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale, colors and dusk lighting.
{AF_CAM}
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Scene: a quiet back street behind a summer shrine festival at dusk, in an old residential neighborhood. Quieter and a little darker than the festival streets, lit by a few warm lights from the houses.
- Top edge (about 3 steps tall): the dark tiled roofs and back walls of old wooden houses, with small back doors and a laundry pole.
- Right below the houses: a narrow back alley of packed earth (about 2 steps tall) running along the house walls from left to right.
- Below that: two strips of packed earth where small stalls will stand (one long on the left, one shorter on the right), with narrow gaps between them and at both ends that connect the back alley to the street below.
- Across the middle: a wide back street of packed earth (about 6 to 7 steps tall), with an old concrete gutter along one side. It leaves the image through the RIGHT edge a little below the middle (about 4 steps wide).
- Lower left: an open loading yard of packed earth and worn gravel where the stall keepers park and unload (about 8 by 5 steps). From its bottom, a path (about 4 steps wide) leaves through the BOTTOM edge, a little left of the center.
- Lower right, below the street: a strip of packed earth for the backs of stalls, and behind it, a small hidden corner of packed earth with weeds (about 7 by 2 steps), reached only through a narrow 1-step gap at its right end.
- The rest of the edges: house roofs, old wooden fences, a concrete block wall and dense bushes.
Keep everything inside the frame open ground: absolutely NO stalls, tents, crates, carts, trucks, tables, benches, lanterns, people or text. Absolutely no letters or text anywhere.""", '下書きは位置の目安')

# ---- AP. 地面も部品で組む試し（段階291） ----
section('AP. 地面も部品で組む試し：裏通りの部品の箱（段階291）', '地面の一枚絵を使わず、部品だけで裏通りを組む試し。今ある縁の部品（家・家の角・石垣・柵・茂み・木）に足りない物を3枚で頼む。添付は、届いた裏通りの地面の絵（`ground3_fest2_lane.png`。絵柄と光をそろえる見本）と、前の部品の絵（`parts_backyard1.png`。大きさの見本）。白い背景のままでよい')
AP_REF = ['ground3_fest2_lane.png（届いた裏通りの地面の絵）', 'parts_backyard1.png（届いた部品の絵。大きさの見本）']
add('部品の箱1：地面の下敷き（つなぎ目の出ない模様）', AP_REF, 'kit_lane_ground.png', f"""{STYLE}

A sheet of seamless tileable ground textures for a 2D RPG map on mobile. Match the ground of the attached map illustration exactly in painting style, colors and texture detail.
Layout: a grid of 2 rows by 2 columns, four square tiles of exactly the same size, separated by thin white gaps. Each tile is a flat ground surface seen from above, filling its whole square edge to edge, and must tile seamlessly: its left edge continues into its right edge and its top edge into its bottom edge, with no visible seam when repeated.
Lighting: soft, even dusk light with NO light spots, NO shadows of objects, NO vignette and NO gradient from one side to the other, so the tile can be repeated many times without showing a pattern. Small details (pebbles, cracks) are spread evenly; nothing large or eye-catching that would repeat noticeably.
- Row 1, column 1: packed dry earth of a back street, warm brown, with a few small pebbles.
- Row 1, column 2: coarse grey-brown gravel mixed with earth, as in a loading yard.
- Row 2, column 1: old worn stone paving of small irregular stones, with thin lines of moss between them.
- Row 2, column 2: dark damp earth with patches of moss and tiny weeds, as in a shady corner.
No objects, no people, no letters anywhere.""", '1マスより大きな四角を敷き詰めて使う')
# 2026-11-28 開発者と決めた：商店街は横に走る通りにする（下から斜めに見るカメラでは、縦の通りの店先は描けない）
AR_H_HEAD = f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the shop buildings, lamps, banners and people on top of it later as separate pictures. Match the attached map illustration exactly in art style, camera angle, scale and sunset lighting.
{AF_CAM}
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the street, the alley and the exits; do not copy its blocks, grid or colors.
"""
add('地面の絵：商店街の入口（横の通り）', ['docs/sketches/a12_v1/gate_plan.png（作りの下書き。横の通り）', 'ground3_fest2_gate.png（1-1 の入口の地面の絵。絵柄・角度・光の見本）'], 'ground_a12h_gate.png', AR_H_HEAD + """Scene: the ground of a narrow shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset.
- A narrow pedestrian street of colorful interlocking tiles (about 6 steps tall) runs HORIZONTALLY across the middle of the image, from the LEFT edge to the RIGHT edge.
- Above the street (about 6 steps tall, from near the top): a plain strip of old concrete and pavement where a row of shops will stand, their fronts facing down toward the street. Behind it, only dark rooftops along the very top edge.
- Below the street (about 3 steps tall): a strip of old concrete where the backs of shops will stand. In it, a little left of the center, a narrow back alley (about 2 steps wide) goes straight down and leaves through the BOTTOM edge.
- The rest of the bottom part: dark rooftops of houses seen from above, a few trees.
- Keep everything flat and open: NO buildings, walls, awnings, lamps, poles, wires, vending machines, bicycles, people or text.
Absolutely no letters anywhere.""", '店は正面を向いた部品（parts_a12_shops_front.png の8軒）を通りの上側に並べる')
add('地面の絵：商店街の中ほど（横の通り）', ['docs/sketches/a12_v1/middle_plan.png（作りの下書き。横の通り）', 'ground_a12h_gate.png（上で作った入口の地面。そろえる見本）'], 'ground_a12h_middle.png', AR_H_HEAD + """Scene: the ground of the same shopping street, further along. Match the attached entrance ground exactly; the street continues from it.
- The same narrow tiled street (about 6 steps tall) runs HORIZONTALLY across the middle, from the LEFT edge to the RIGHT edge.
- Above the street: the same plain strip for a row of shops, with ONE gap in the center (about 4 steps wide) where old stone steps climb straight up between trees and leave through the TOP edge toward a hill.
- Below the street: the strip for the backs of shops, with a narrow back alley (about 2 steps wide) a little left of the center going straight down through the BOTTOM edge.
- The rest of the edges: dark rooftops and a few trees.
- Keep everything flat and open: NO buildings, walls, awnings, lamps, poles, wires, people or text.
Absolutely no letters anywhere.""", '入口の地面を見本に')
# 2026-11-28 開発者：商店街の絵は、もっと上からの視点で作り直す（左右の路地が見えるように）
AR_TOP_HEAD = f"""{STYLE}

Map illustration for a top-down 2D RPG on mobile. Square 1:1 image (1024×1024). Match the attached picture exactly in art style, colors, shop design and sunset lighting, but use a HIGHER camera.
Camera: a steep top-down view, looking down at about 70 degrees (much higher than the attached picture). We see the roofs mostly from above, and the shop fronts facing the street only as narrow strips along the street. Vertical edges stay vertical, no wide-angle distortion, no perspective toward a vanishing point: the street keeps the same width from bottom to top.
The attached colored plan is a guide for WHERE the areas are (a 24 by 24 grid). Follow it closely for the street, the alleys and the exits; paint a natural, believable place, do not copy its blocks, grid or colors.
"""
add('地面の絵：商店街の入口（上からの視点で作り直し）', ['docs/sketches/a12_v1/gate_plan.png（作りの下書き）', 'ground_a12_gate_clean.png（届いた入口の絵。絵柄と店の見本。角度はまねない）'], 'ground_a12_gate_top.png', AR_TOP_HEAD + """Scene: the entrance of a small, lively old shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset.
- One straight narrow pedestrian shopping street (about 7 steps wide), paved with old colored tiles, runs straight up from the lower part of the image and leaves through the TOP edge. No cars, no road markings, no curbs.
- Both sides are one continuous row of small two-story shops built wall to wall, their open fronts facing the street: vegetable shop, fish shop, candy shop on the left; rice shop, bookshop, hardware store on the right. Colorful awnings, noren and goods along the shop fronts.
- On the left, a little above the middle, ONE narrow alley (about 2 steps wide) between two shops runs straight from the street to the LEFT edge, clearly visible from above.
- At the bottom of the shopping street, a small open space with a few planters, and a road (about 6 steps wide) leaving through the BOTTOM edge.
- Do NOT draw an arcade gate, lantern strings, banner poles or anything hanging across the street (they are added later as separate pictures).
- Keep the street open and empty: NO people, bicycles, carts, benches or crates in the street.
Absolutely no letters, numbers or logos anywhere.""", '開発者：もっと上からの視点で（70度ほど）。門・提灯・のぼりは部品で上に重ねる')
add('地面の絵：商店街の中ほど（上からの視点で作り直し）', ['docs/sketches/a12_v1/middle_plan.png（作りの下書き）', 'ground_a12_gate_top.png（上で作った入口の絵。角度と絵柄の見本）'], 'ground_a12_middle_top.png', AR_TOP_HEAD.replace('(much higher than the attached picture)', '(exactly the same camera as the attached picture)') + """Scene: the middle of the same shopping street, further in. Match the attached entrance picture exactly; this is the same street.
- The same straight narrow tiled street (about 7 steps wide) comes in through the BOTTOM edge (same width as the top of the attached entrance) and runs straight up. Near the top it ends at old stone steps (about 4 steps wide) that climb between trees and leave through the TOP edge toward a hill.
- Both sides are one continuous row of small two-story shops wall to wall, fronts facing the street: a watch and clock shop, an electronics shop with boxy CRT televisions, a tiny tobacco shop with a red public telephone on the left; the front of an old public bathhouse with a short curtain, a futon shop and a pharmacy on the right.
- A little above the middle, ONE narrow alley (about 2 steps wide) on each side, between two shops, runs straight from the street to the LEFT edge and to the RIGHT edge, clearly visible from above.
- Do NOT draw lantern strings, banner poles or anything hanging across the street.
- Keep the street open and empty: NO people, bicycles, carts, benches or crates in the street.
Absolutely no letters, numbers or logos anywhere.""", '入口の上からの版を見本に')
add('部品：商店街の店の並び（3軒続き・左側）', ['docs/sketches/a12_v1/rough_by_dev.png（開発者のラフ絵。目指す雰囲気）', 'docs/sketches/a12_v1/street_narrow.png（並べ方の試し。細い通りの左右に店が連なる形）', 'ground3_fest2_gate.png（1-1 の入口の地面の絵。絵柄と光の見本）'], 'parts_a12_rows.png', f"""{STYLE}

A sheet of 2 separate map parts for a top-down 2D RPG on mobile, on a plain pure white background, side by side, each part complete and uncropped with white space around it. No ground, no street, no people.
Each part is a ROW OF THREE small shops built wall to wall, standing along the LEFT side of a narrow shopping street that runs from the bottom to the top of the image. The row is tall and narrow: about 5 steps wide (left to right) and about 12 steps long (top to bottom), the three shops stacked from top to bottom sharing walls, with one continuous roofline, no gaps between them.
Camera: a steep top-down view, about 70 degrees, with NO perspective (every shop at the same angle and scale). Match the attached 1-1 map picture in anime art style, cel shading and warm sunset lighting.
Orientation (very important): the shop FRONTS are on the RIGHT edge of the row, facing the street: along the right edge, colorful awnings stick out to the right, goods stands (fruit, vegetables, flowers, candy, books) stand in front, projecting vertical banners and signboards (blank, no letters), a lamp. The LEFT part of the row is only rooftops seen from above (old metal or tile roofs, a few air conditioners, TV antennas, a water tank). Do NOT show a front wall facing the bottom of the image; only the bottom shop of the row may show a short side wall at the very bottom.
Late Showa era (1988), the look of the attached rough picture: two-story mortar and wooden shops, cozy and crowded.
- Part 1 (left): a vegetable shop, a fish shop and a candy shop with a capsule toy machine.
- Part 2 (right): a watch and clock shop, an electronics shop with boxy CRT televisions, and a barber shop with a barber pole.
Absolutely no letters, numbers or logos anywhere.""", '店を1軒ずつではなく、3軒続きの並びで頼む（屋根の線と光がそろい、すき間のない並びになる）。通りの右側は左右を返す')
add('部品：通りの手前の並び（店の裏側。背の高い建物）', ['docs/sketches/a12_v1/gate_h_kit3.png（入口に並べた写し。通りの広さと置き場所の見本）', 'parts_a12_shops_front.png（届いた正面向きの店。絵柄・角度・大きさの見本）'], 'parts_a12_backs_tall.png', af_parts(2, 3, [
    'a three-story mortar shop building seen from BEHIND: its back wall faces the viewer with small windows, a back door, an air conditioner outdoor unit, a gas meter and pipes; along the top edge of its roof, the edge of a colorful awning and the top of a blank signboard of its shop front (which faces away, toward the street behind it) just peek out.',
    'a two-story wooden shop house seen from BEHIND: tiled roof, a back door with a laundry pole and hanging clothes, potted plants and a bicycle against the wall; a blank signboard peeks over the far edge of the roof.',
    'a three-story concrete building seen from BEHIND with a flat roof, a rooftop water tank and a TV antenna, a rusty outside staircase on its back wall, small lit windows.',
    'a two-story mortar shop house seen from BEHIND: tin roof, stacked beer crates and empty bottles by the back door, a small lit window, drainpipes.',
    'a three-story narrow building seen from BEHIND with a small balcony full of potted plants on the third floor, an air conditioner unit and laundry.',
    'a two-story old wooden house seen from BEHIND with a tiled roof, a small tiled eave over the back door, a wooden fence and a persimmon tree branch.',
], """ These buildings stand on the near (bottom) side of a wide shopping street that runs left to right ABOVE them, so the viewer sees their ROOFS and their BACK walls (facing the bottom of the image); their shop fronts face away, toward the street.
Every building has the same footprint: about 5 steps wide and 3 steps deep, and they are TALL: including the roof, each building is about 7 steps tall in the picture (about 1.4 times taller than wide), clearly taller than the shops in the attached shop sheet, so a row of them closes the bottom side of the wide street. They can be lined up left to right wall to wall.
Match the attached shop sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), sunset lighting and scale. Late Showa era (1988). No people, no ground. Absolutely no letters, numbers or logos anywhere."""), '通りの手前の並び。手前（下）に向いた裏の壁と屋根が見える。家の部品（a12a_h*）は低すぎて広い通りに合わなかった')
add('部品の箱：昭和の商店街の電灯と小物（すずらん灯・ポスト・自販機など）', ['docs/sketches/a12_v1/game_gate_a.png（ゲームの画面。通りの広さと置き場所の見本）', 'parts_a12_shops_front.png（届いた正面向きの店。絵柄・角度・大きさの見本）'], 'parts_a12_street_props.png', af_parts(4, 3, [
    'a "suzuran" street lamp of a Japanese shopping street: a tall slim dark green iron post (about 4 steps tall) whose top splits into curved arms like a lily of the valley, holding five bell-shaped white glass globes that glow warmly; a small blank cloth banner (plain red and white, no letters) hangs from a bracket halfway up the post.',
    'the same suzuran street lamp, with a hanging basket of summer flowers instead of the banner.',
    'a red cylindrical Japanese post box on a short post, with a round top, about 1 step wide.',
    'a pink public telephone on a small wooden stand with a tiny roof, the kind placed in front of a tobacco shop, about 1 step wide.',
    'a boxy drink vending machine of the late 1980s, glowing from inside, with rows of small cans behind its glass, about 1.5 steps wide (blank, no letters or logos).',
    'a blank wooden A-frame stand signboard and a small bench with a standing ashtray beside it.',
    'a cluster of potted plants and morning glories in pots, with a watering can, the kind shopkeepers set out in front of their shop, about 2 steps wide.',
    'three bicycles of the 1980s (a lady\'s bicycle with a front basket, a delivery bicycle with a big rear rack, a child\'s bicycle) parked side by side on their kickstands, about 3 steps wide.',
    'stacked wooden and plastic crates of soda bottles and a small cooler box with ice, about 2 steps wide.',
    'a small shaved-ice flag on a short pole (white cloth with blue waves and a red stripe, no letters) next to a wind chime stand with glass wind chimes, about 1 step wide.',
    'a long string of small colorful triangular pennant flags hanging across a street, sagging gently, about 12 steps long, thin and airy (it will hang above people). Let it fill the whole cell width.',
    'a long string of paper summer decorations: small colorful paper streamers and paper balls hanging from a rope across a street, sagging gently, about 12 steps long, thin and airy. Let it fill the whole cell width.',
], """ These are the street lamps and small things of a lively Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era). The game places them along a wide street that runs left to right, in front of the attached shops, so the viewer sees each object from the front and a little from above, exactly like the attached shops.
Keep every object the right size against the attached shops: a person is about 1 step wide and 2 steps tall, a street lamp is clearly taller than a person but lower than the shop roofs.
Match the attached shop sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), warm sunset lighting and scale. Clean, crisp outlines including thin poles and strings. No people, no ground. Absolutely no letters, numbers or logos anywhere."""), '開発者：商店街らしい電灯や小物がない・提灯も違う → すずらん灯と昭和の商店街の小物、通りの上には提灯でなく三角の旗と夏の飾りを張る')
add('部品の箱：店先から通りにはみ出す物（八百屋の台・魚屋のトロ箱・ワゴンなど）', ['docs/sketches/a12_v1/game_gate_narrow.png（ゲームの画面。通りの広さと店の見本）', 'parts_a12_street_props.png（届いた商店街の小物。絵柄・角度・大きさの見本）'], 'parts_a12_spill.png', af_parts(3, 3, [
    'a greengrocer\'s low wooden stepped display stand set out in the street, with baskets and cardboard trays of tomatoes, cucumbers, eggplants, watermelons, corn and peaches, about 3 steps wide and 1.5 steps deep.',
    'a fishmonger\'s low stand in the street with white styrofoam boxes full of crushed ice, whole fish, squid and shellfish, and a small rubber hose on the ground, about 3 steps wide.',
    'a metal wire bargain wagon on small wheels full of folded towels, straw hats and rubber sandals, with a blank handwritten-style price card (no letters), about 2 steps wide.',
    'a low wooden bench platform (engi) in front of a candy shop with a red cloth on it, a few glass jars of candy and a small tray of cheap sweets on top, about 3 steps wide.',
    'a large wooden two-wheeled hand cart (rear cart) loaded with rice sacks and a few cases of drinks, its handle resting on the ground, about 3 steps wide.',
    'a white chest-type ice cream freezer with a sliding glass lid, the kind in front of a candy shop in summer, about 1.5 steps wide (blank, no letters or logos).',
    'a hardware store\'s display of household goods set out in the street: stacked metal washbasins and buckets, brooms and bamboo rakes leaning on a wooden rack, about 2 steps wide.',
    'a wire rack of magazines and comic books in front of a bookshop, the covers colorful but blank (no letters), about 1.5 steps wide.',
    'a florist\'s display of tin buckets full of summer flowers (sunflowers, gladiolus, chrysanthemums) on low wooden steps, about 2 steps wide.',
], """ These are the goods and stands that the shops of a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era) set out into the street in front of them, so the street feels busy and lived-in. The game places them one or two steps in front of the attached shops, in a wide street that runs left to right, so the viewer sees each object from the front and a little from above, exactly like the attached small objects.
Keep every object the right size against the attached small objects: a person is about 1 step wide and 2 steps tall; these stands are low (about waist height), wide and solid enough to hide behind.
Match the attached small-objects sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), warm sunset lighting and scale. Clean, crisp outlines. No people, no ground. Absolutely no letters, numbers or logos anywhere."""), '開発者：道の真ん中が空きすぎ → 通りを狭めた次に、店先から道にはみ出す物で埋める（砂嵐から隠れる陰にもなる）')
add('通行人の二頭身：昭和の商店街の夕方（1-2）', ['talkers_chibi.png（写しの人の二頭身。絵柄・頭身・線の太さの見本）', 'crowd_chibi.png（1-1 の通行人の一覧。並べ方と大きさの見本）'], 'crowd_a12_chibi.png', """Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, warm dusk-toned palette (amber orange and indigo), nostalgic and emotional mood. No text, no watermark, no signature.

A sheet of chibi townspeople for a top-down 2D RPG on mobile. Match the attached chibi sheets EXACTLY in art style, two-heads-tall proportions, outline thickness and the size of the character in each cell.
Layout: a grid of 3 rows by 4 columns on a plain pure white background, every cell exactly the same size (square), one character in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. No ground, no shadow, no text, no grid lines.
Shoppers and townspeople in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era). Everyday summer clothes of the late 1980s, no festival clothes, no yukata. Mix of front views, side views and back views, as if seen walking along the shopping street:
- Row 1: a housewife in an apron carrying a bamboo shopping basket with a leek sticking out (side view, walking left); a salaryman in a short-sleeved white shirt and loose tie with a briefcase and his jacket over his arm (side view, walking right); an old woman with a cloth bag and a small parasol (front view); two elementary school boys in tank tops and shorts with an insect net and a bug cage (back view).
- Row 2: a man pushing a bicycle with a shopping bag hanging from the handlebar (side view, walking right); a high school girl in a summer sailor uniform with a school bag (side view, walking left); a fishmonger in a rubber apron and a twisted headband, calling out with one hand raised (front view); an old man in an undershirt and loose cotton trousers fanning himself with a round paper fan (front view).
- Row 3: a mother holding a small child's hand, the child holding an ice candy bar (side view, walking left); a young man with big headphones of a portable cassette player around his neck (back view); a girl in a sundress and straw hat eating an ice cream cone (front view); an elderly couple walking slowly side by side, the man holding a cane (side view, walking right).
Soft cel shading, clear dark outline so each character reads at a very small size. Absolutely no letters, numbers or logos anywhere.""", '開発者：道の真ん中が空きすぎ → 狭める・店先の物の次に、行き交う人で埋める。1-1 の通行人と同じ並べ方（3行4列）。昭和63年の夏の普段着（縁日の浴衣は入れない）')
# 2026-11-30 段階313：商店街の中ほど。入口と同じ横の通り（開発者が作った屋根のない地面）を、絵の直しで作る
add('地面の絵：商店街の中ほど（入口の地面を直す）', ['ground_a12h_gate2.png（開発者が作った、屋根のない入口の地面。これを直してもらう）'], 'ground_a12h_middle2.png', f"""{STYLE}

Edit the attached ground illustration (the ground of a Japanese shopping street seen from a three-quarter top-down view, at sunset). Keep EVERYTHING exactly the same: the same size, camera angle, colors, light, the wide tiled street running left to right, the plain concrete strips above and below it, the narrow back alley going down through the bottom edge, and the same flat, empty look with no buildings.
Change only ONE thing:
- In the plain concrete strip ABOVE the street (the top part of the image), in the middle (a little right of the center, about 4 steps wide, the same width as the back alley at the bottom), add old worn stone steps that start at the upper edge of the street and climb straight up and leave through the TOP edge of the image, toward a hill. On both sides of the steps, a low old stone retaining wall with moss, and a few small bushes and the lower trunks of trees at the very top. The steps are seen from the same three-quarter view: we see the top of each step and its front face.
Everything else stays flat and empty: NO buildings, shops, awnings, lamps, poles, wires, people or text. Absolutely no letters anywhere.""", '（2026-11-30 やめた：石段だけ木が生えて雰囲気が違った。地面は入口の絵をそのまま使い、石段は部品 parts_a12_stairs.png で）')
# 2026-11-30 開発者：直した地面は、石段だけ急に木が生えて雰囲気が全然違う → 地面は入口の絵をそのまま使い、石段は店と店の間の路地の階段として部品で頼む
add('部品：店と店の間を上る路地の階段（中ほどから坂の上へ）', ['docs/sketches/a12_v1/game_gate_crowd.png（ゲームの画面。通りと店の見本）', 'parts_a12_shops_front.png（届いた正面向きの店。絵柄・角度・大きさの見本）'], 'parts_a12_stairs.png', af_parts(1, 2, [
    'a narrow stairway alley that climbs up between two shop buildings of a Japanese shopping street: old concrete steps about 4 steps wide, starting at the bottom edge of the object and climbing straight up away from the viewer, with an iron pipe handrail along the middle. On both sides, the plain side walls of two-story mortar buildings with drainpipes, a small frosted window, an air conditioner unit and a gas meter. At the top of the stairs, the steps turn out of sight; a utility pole with wires and the warm sunset sky glow above. About 4 steps wide and about 6 steps tall in the picture, with the bottom edge flat so it sits right on the street.',
    'the same stairway alley, closed at the bottom by a temporary barrier: a low wooden sawhorse barricade with red and white stripes and a coil of rope across the first step (no letters).',
], """ This stairway sits in a 4-step-wide gap between the shops of the attached street, so the shops stand right next to its left and right edges. It must look like part of the same ordinary town street in 1988 (late Showa era): concrete, mortar and iron, NO trees, NO bushes, NO stone retaining walls, NO shrine.
Match the attached shop sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom: we see the top of each step and its front face), warm sunset lighting and scale. No people, no ground around it. Absolutely no letters, numbers or logos anywhere."""), '中ほどの上の店の並びのすき間（4マス）にはめる。2つ目は3晩目まで閉じておく時の絵')
# 2026-12-01 開発者：石段は重ねただけで継ぎ接ぎになっている → 見本（段を細かくして継ぎ足した版）を渡して、石段だけをひと続きに描き直してもらう
add('地面の絵：商店街の中ほどの石段を描き直す', ['ground_a12h_middle_now.png（今の中ほどの地面。石段は段を細かくして継ぎ足した仮の絵。位置・幅・段の大きさの見本）'], 'ground_a12h_middle5.png', f"""{STYLE}

Edit the attached ground illustration (the ground of a Japanese shopping street at sunset, seen from a three-quarter top-down view). Keep EVERYTHING outside the stone stairway exactly the same.
Redraw ONLY the stone stairway at the top center (between the plain concrete areas, above the tiled street): it is currently made of two copies pasted one above the other, so it looks patched. Repaint it as ONE continuous, natural stairway:
- Exactly the same position, the same width and the same height on the image as now, from the upper edge of the street up to the top edge of the image.
- About 16 low, narrow stone steps of the same small size as now (each step much smaller than a person: a person is about 2 steps of the street grid tall, one stair step is about one seventh of a person), evenly spaced from bottom to top, with no landing and no break in the middle.
- On both sides, one straight, continuous low stone side wall (the same old stones as now), running parallel from bottom to top without any jog.
- The same sunset light and soft shadows as the rest of the image. Moss only in small amounts in the cracks. NO trees, NO bushes, NO leaves.
No people, no text. Absolutely no letters anywhere.""", '届いた絵の石段の所だけを切り取って貼る（scripts/a12_middle_steps.py の代わり）。ほかの所が少し変わっていてもかまわない')
# 2026-12-01 段階314：新しい1-2 の残りの4部屋の地面（横の通りに合わせた下書き docs/sketches/a12_v1/<部屋>_h_plan.png）
AR_H2_HEAD = f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, chimneys, stands, lamps and people on top of it later as separate pictures. It is another place of the same town as the attached ground illustration of a shopping street (1988, sunset): match it EXACTLY in art style, camera angle, scale, colors and warm sunset lighting.
{AF_CAM}
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the walkable ground, the exits and the strips where buildings will stand; do not copy its blocks, grid or colors.
"""
add('地面の絵：銭湯の裏（入口の下）', ['docs/sketches/a12_v1/bath_h_plan.png（作りの下書き）', 'ground_a12h_gate2.png（入口の地面。絵柄・角度・光の見本）'], 'ground_a12h_bath.png', AR_H2_HEAD + """Scene: the quiet back side of the shopping street, behind the shops, where an old public bathhouse (sento) stands. A little darker and calmer than the shopping street.
- Top (about 5 steps tall): a plain strip of old concrete where the backs of the shop buildings will stand, with a narrow alley of worn asphalt (about 5 steps wide) coming down from the TOP edge, a little left of the center.
- Across the middle (about 9 steps tall): a quiet back street of old cracked asphalt with a shallow concrete gutter along its upper side, running left to right and leaving through the RIGHT edge (a little above the middle). Its left end is closed by an old concrete block wall.
- Lower left of the center: an open yard of packed earth (about 8 by 3 steps) where firewood and a boiler will stand, and below it a plain concrete strip where the back of the bathhouse will stand.
- At the far lower left: a tiny hidden corner of packed earth with weeds (about 2 by 3 steps), reached only from the yard.
- Lower right: a small vegetable patch behind a low fence; the rest of the edges are dark rooftops and concrete block walls.
- Keep everything flat and open: NO buildings, chimney, firewood, boiler, poles, wires, people or text.
Absolutely no letters anywhere.""", '銭湯の煙突・ボイラー・薪・店の裏は部品で置く。上の脇道は入口の下の脇道（9〜13列）、右は倉庫の路地へ')
add('地面の絵：倉庫の路地（中ほどの下）', ['docs/sketches/a12_v1/store_h_plan.png（作りの下書き）', 'ground_a12h_gate2.png（入口の地面。絵柄・角度・光の見本）'], 'ground_a12h_store.png', AR_H2_HEAD + """Scene: the back side of the shopping street behind the middle shops, where the candy shop keeps its warehouse. Quiet and a little darker than the shopping street.
- Top (about 5 steps tall): a plain strip of old concrete where the backs of the shop buildings will stand, with a narrow alley of worn asphalt (about 5 steps wide) coming down from the TOP edge, a little left of the center.
- Across the middle (about 7 steps tall): a back street of old cracked asphalt with a shallow concrete gutter, coming in from the LEFT edge (a little above the middle) and running to the right, where it is closed by an old concrete block wall.
- Lower right: an open loading yard of worn concrete and gravel (about 11 by 4 steps) with faded tire marks, and below it a plain concrete strip where the candy shop's warehouse will stand.
- Lower left: a small patch of weeds and a few flower pots; the rest of the edges are dark rooftops and block walls.
- Keep everything flat and open: NO buildings, warehouse, crates, poles, wires, people or text.
Absolutely no letters anywhere.""", '倉庫・木箱・店の裏は部品で置く。上の脇道は中ほどの下の脇道（9〜13列）、左は銭湯の裏へ')
add('地面の絵：横丁（中ほどの右）', ['docs/sketches/a12_v1/lane_h_plan.png（作りの下書き）', 'ground_a12h_gate2.png（入口の地面。絵柄・角度・光の見本。通りの敷石を続ける）'], 'ground_a12h_lane.png', AR_H2_HEAD + """Scene: a small side street (yokocho) that continues from the shopping street, a little narrower and quieter.
- Across the middle (about 9 steps tall): the SAME colorful interlocking tile paving as the attached shopping street, coming in from the LEFT edge and running to the right, where it ends at an old wooden fence and a concrete block wall (a dead end, about 2 steps before the right edge).
- Above it (about 3 steps tall): a plain strip of old concrete where a row of small shops will stand, facing down toward the street. At its right end, a narrow gap (about 1 step wide) in the block wall leads up to a tiny hidden corner of packed earth with weeds and a small old stone statue (jizo) at the top right.
- Below the street (about 3 steps tall): a plain strip of old concrete where the backs of houses will stand; below that, dark rooftops.
- Keep everything flat and open: NO buildings, shops, awnings, lamps, poles, wires, people or text.
Absolutely no letters anywhere.""", '店（自転車屋・花屋・床屋）と家の裏は部品で置く。左は中ほどの右（6〜14行）')
add('地面の絵：坂の上（中ほどの上）', ['docs/sketches/a12_v1/hill_h_plan.png（作りの下書き）', 'ground_a12h_middle5.png（中ほどの地面。石段の見本と、絵柄・角度・光の見本）'], 'ground_a12h_hill.png', AR_H2_HEAD + """Scene: the top of the hill above the shopping street, a small lookout where you can see the whole town at sunset. This is the climax place of the chapter: beautiful, open and a little lonely.
- From the BOTTOM edge (in the center, about 4 steps wide), the SAME stone stairway as the attached picture (many small low steps, straight stone side walls) continues up for about 9 steps of the grid.
- At the top of the stairs, a lookout plaza of packed earth and fine gravel opens out (about 20 steps wide and 8 steps tall), its lower sides curving in toward the stairs, edged with summer grass and a few low bushes.
- Along the upper edge of the plaza, an old wooden railing runs from left to right at the edge of the hill (it is part of the ground picture).
- Beyond the railing, at the top of the image (about 4 steps tall), far below: the rooftops of the town glowing in the sunset, the long roof line of the shopping street, a few utility poles and a distant river, small and soft, with the orange sky glow at the very top.
- Keep the plaza flat and open: NO benches, trees inside the plaza, lamps, people or text.
Absolutely no letters anywhere.""", 'ぬしの部屋。ベンチ・街灯は部品で置く。下の石段は中ほどの石段（12〜15列）の続き')
# 2026-12-01 段階315：銭湯の裏・倉庫の路地の部品、入口の左の端の柱、石段をふさぐ柵（カメラは下から見下ろすので、見えるのは下を向いた面だけ）
add('部品の箱：銭湯・ボイラー・薪・倉庫・入口の柱・石段の柵', ['docs/sketches/a12_v1/game_rooms4.png（ゲームの画面。銭湯の裏・倉庫の路地など。置き場所と大きさの見本）', 'parts_a12_backs_tall.png（届いた背の高い店の裏。絵柄・角度・大きさの見本）'], 'parts_a12_back_props.png', af_parts(2, 3, [
    'an old Japanese public bathhouse (sento) building of the late Showa era: a large wooden building with a big, heavy tiled gable roof with ornate curved eaves (like a temple roof), its FRONT facing the viewer with a wide entrance, a blank dark blue noren curtain (no letters), a small tiled porch and a bicycle; a tall red-brick chimney rises from BEHIND the roof, much taller than the building. About 9 steps wide and, including the chimney, about 10 steps tall in the picture.',
    'a small boiler shed of a bathhouse: a low shed with a rusty tin roof and an open front, an old iron boiler with pipes and a pressure gauge inside, a pile of coal and a shovel in front, about 3 steps wide.',
    'a big stack of firewood and old scrap lumber for the bathhouse boiler, neatly piled against a short wooden frame under a small tin roof, with a wheelbarrow and a hand saw beside it, about 4 steps wide.',
    'a small old warehouse of a candy shop seen from BEHIND: rusty corrugated tin walls, a tin roof, a small wooden back door with a padlock, a ventilation window, a few empty soda crates and cardboard boxes stacked by the door; its big loading shutter faces away from the viewer. About 7 steps wide and about 5 steps tall in the picture.',
    'one tall entrance pillar of a Japanese shopping street: a square concrete post painted cream with a decorative top, a round glowing lamp on top, and a blank vertical signboard (no letters) on its front, about 1.5 steps wide and about 6 steps tall. It stands alone (its partner stands across the street).',
    'a temporary barrier that closes a stairway: two low wooden sawhorse barricades with red and white stripes side by side, a rope with small white paper strips hanging between them, about 4 steps wide (no letters).',
], """ These are objects for the back streets of a Japanese shopping street on a summer evening in 1988 (late Showa era). The game camera looks down from the BOTTOM of the image, so every building shows its roof and the wall facing the viewer (the bottom of the image).
Match the attached parts sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), warm sunset lighting and scale (a person is about 1 step wide and 2 steps tall). No people, no ground. Absolutely no letters, numbers or logos anywhere."""), '銭湯は銭湯の裏の下の帯（見えるのは向こうの通りに面した正面と屋根。煙突は屋根の奥から空き地の側に立つ）、ボイラー・薪は空き地、倉庫は倉庫の路地の下の帯、入口の柱は入口の左の端の上下、柵は中ほどの石段の上り口（3晩目まで）')
# 2026-12-01 段階317：手前の家（店の裏）の種類を増やす（開発者に見た目を聞かれ、同じ6軒のくり返しが安っぽく見える原因と答えた）
add('部品：通りの手前の並びの続き（店の裏。背の高い建物6軒）', ['parts_a12_backs_tall.png（届いた背の高い店の裏6軒。絵柄・角度・大きさ・高さの見本。これと違う家にする）', 'docs/sketches/a12_v1/game_gate_shadow.png（ゲームの画面。並べた様子の見本）'], 'parts_a12_backs_tall2.png', af_parts(2, 3, [
    'a two-story shop building seen from BEHIND covered in pale green painted corrugated tin, a flat tin roof with a small wooden laundry deck on top and white sheets drying, a rusty iron back door and a small window with a bamboo blind.',
    'a three-story narrow building seen from BEHIND with cream tile walls, a rooftop advertising tower frame (its blank sign faces away), a round water tank, small windows with iron grilles, and an outdoor unit of an air conditioner.',
    'a two-story old wooden house seen from BEHIND with dark weathered boards, a heavy black tiled roof with a small skylight, a back door with a short wooden eave, a well pump and a big earthen water jar beside it, morning glories climbing a bamboo trellis.',
    'a two-story mortar shop building seen from BEHIND with a big rusty sheet-metal extension at the back (a kitchen), a stovepipe chimney from its wall, stacked beer crates and a propane gas cylinder by the back door.',
    'a three-story apartment-like building seen from BEHIND with an outside open corridor on each floor, a row of small doors, potted plants and a child\'s tricycle on the corridors, laundry on the railings.',
    'a two-story shop house seen from BEHIND with a blue tin roof, a small enclosed back yard behind a low concrete block wall with a dog house, a bicycle, a laundry pole and a tall sunflower.',
], """ These buildings stand on the near (bottom) side of a wide shopping street that runs left to right ABOVE them, so the viewer sees their ROOFS and their BACK walls (facing the bottom of the image); their shop fronts face away, toward the street.
They must look clearly DIFFERENT from every building in the attached sheet (different roof shapes, colors and materials, different things at the back), so the street does not repeat the same houses.
Every building has the same footprint as the attached buildings: about 4 to 5 steps wide and 3 steps deep, and the same height: including the roof, about 7 steps tall in the picture (about 1.4 times taller than wide). They can be lined up left to right wall to wall with the attached buildings.
Match the attached sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), sunset lighting and scale. Late Showa era (1988). No people, no ground. Absolutely no letters, numbers or logos anywhere."""), '手前の家が5部屋で同じ6軒のくり返しになっていた。届いたら、部屋ごとにできるだけ違う家を並べる')
# 2026-12-01 段階319：平らな所に地面の小物（地面に平らに貼る。人は上を歩ける）
add('部品の箱：地面に貼る物（昭和の商店街）', ['docs/sketches/a12_v1/top_cmp.png（ゲームの画面。通りの敷石と裏の道。大きさと色の見本）', 'parts_a12_street_props.png（届いた商店街の小物。絵柄・角度・光の見本）'], 'parts_a12_decals.png', af_parts(3, 3, [
    'a shallow irregular puddle of water on the ground reflecting the orange sunset sky, with a thin wet dark edge, about 3 steps wide and 1.5 steps deep.',
    'a round cast-iron manhole cover with a simple raised pattern (no letters), set flush in the ground, about 1 step wide.',
    'a wet darkened patch on paving stones where a shopkeeper has just sprinkled water (uchimizu), with a few small drops around it, about 3 steps wide and 1.5 steps deep.',
    'children\'s chalk drawings on the ground: a hopscotch grid of squares and circles and a small smiling sun, in white, pink and yellow chalk (no letters, no numbers), about 3 steps wide and 2 steps deep.',
    'a scattering of fallen leaves, a few flower petals, a crushed paper cup and two bottle caps lying flat on the ground, about 2 steps wide.',
    'a long narrow concrete roadside gutter with a metal grate cover, horizontal, about 6 steps long and less than 1 step deep.',
    'a patch of old cracked asphalt with small weeds and moss growing in the cracks, irregular shape, about 3 steps wide.',
    'faint tire tracks and a small dark oil stain on asphalt where delivery trucks park, horizontal, about 4 steps long.',
    'a thin row of small weeds and grass tufts growing along the base of a wall, lying along the ground, horizontal, about 5 steps long and less than 1 step deep.',
], """ These are FLAT things that lie on the ground of a Japanese shopping street and its back streets on a summer evening in 1988 (late Showa era). The game draws them directly on the ground, under the people and buildings, so people walk over them.
Draw each one completely FLAT on the ground, seen from the same camera (about 50 degrees from the bottom), with NO height, NO standing parts and NO cast shadows. Soft edges that blend into the ground.
Match the attached sheet EXACTLY in anime art style, warm sunset lighting and scale (one step is about one person's shoulder width). No people. Absolutely no letters, numbers or logos anywhere."""), '開発者に見た目を聞かれ「平らな地面が広く、のっぺりしている」と答えた。通りの敷石の上（水たまり・打ち水・チョークの落書き・落ち葉）、裏の道（マンホール・側溝・ひび割れ・タイヤの跡・かべぎわの草）に、まばらに貼る')
# 2026-12-02 段階323：新しい1-2 の話せる人・清志さんの二頭身と、思い出の一枚
add('1-2 の写しの人の二頭身（話せる人4人と清志さん）', ['public/assets/sprites/walk_akari.webp（歩く二頭身のあかり。絵柄と大きさの見本）', 'crowd_a12_chibi.png（届いた昭和の通行人。時代の服装と大きさの見本）', 'public/assets/portraits/past_kiyoshi_normal.webp（写しの清志。顔・髪・服の見本）'], 'talkers_a12_chibi.png', f"""{STYLE}

A sheet of chibi characters for a top-down 2D RPG on mobile. Match the attached chibi sprite sheets EXACTLY in art style, two-heads-tall proportions, outline thickness and the size of the character in each cell.
Layout: a grid of 2 rows by 3 columns on a plain pure white background, every cell exactly the same size (square), one character standing in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. No ground, no shadow, no text, no grid lines.
These are people of a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era), seen in the warm sunset light. Everyday clothes of the late 1980s.
- Row 1, column 1: a small, kind old woman who runs a candy shop (dagashiya): white hair in a bun, a plain summer kimono-style top with a white apron (kappogi), holding a bottle of ramune. Front view, smiling, a small friendly gesture.
- Row 1, column 2: a loud, cheerful greengrocer in his fifties: a twisted towel headband, a dark apron with a big front pocket over a white undershirt, rubber boots, holding up a red tomato. Front view.
- Row 1, column 3: a quiet old tobacco shop keeper in his seventies: round glasses, a gray cardigan over a white shirt, a small cigarette box in his hand (no letters). Front view, a gentle nod.
- Row 2, column 1: an 8-year-old boy, the son of the electronics shop: short hair, a striped T-shirt and shorts, hugging a small portable transistor radio with both arms (no letters). Front view, beaming.
- Row 2, column 2: the man in the attached portrait (Kiyoshi, about 45 years old), seen from BEHIND (back view): the same hair and clothes as the portrait (a short-sleeved shirt and work trousers), shoulders a little stiff, walking away. We do not see his face.
- Row 2, column 3: the same man Kiyoshi seen from the SIDE, walking to the RIGHT with a steady stride, his face mostly turned away from the viewer.
Soft cel shading, clear dark outline so each character reads at a very small size. Absolutely no letters, numbers or logos anywhere.""", '上の段と下の段の左が、新しい1-2 の話せる写しの人（駄菓子屋のおばあちゃん・八百屋・たばこ屋・電器屋の子ども）。下の段の真ん中と右が、1晩目についていく清志さん（後ろ姿・横向きで歩く）。清志さんの顔は描かない（富美が覚えているのは後ろ姿だけ）')
# 2026-12-03（M3_explore_feel.md の 17-4）：1-2 の2晩目の自転車屋の主人。今は通行人の「自転車を押す人」を仮に借りている
add('1-2 の写しの人の二頭身：自転車屋の主人', ['talkers_a12_chibi.png（届いた1-2 の話せる人。絵柄・大きさ・時代の服装の見本）', 'public/assets/sprites/parts/a12f_bicycle.webp（横丁の自転車屋の店先。店の雰囲気の見本）'], 'talker_a12_bikeshop.png', f"""{STYLE}

A single chibi character for a top-down 2D RPG on mobile. Match the attached chibi sprite sheet EXACTLY in art style, two-heads-tall proportions, outline thickness and character size.
Square image on a plain pure white background, the character standing in the middle, feet about three quarters down the image. No ground, no shadow, no text.
A bicycle shop owner in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era), in his sixties: short gray crew-cut hair, a sturdy build, a navy work apron with a few oil stains over a white short-sleeved shirt, sleeves a little rolled, a towel around his neck. He holds a big spanner (wrench) in one hand and a small oil can in the other, ready to fix something. Front view, a confident, kind grin.
Soft cel shading, clear dark outline so he reads at a very small size. Absolutely no letters, numbers or logos anywhere.""", '2晩目に横丁の店先に立ち、話しかけると坂の上り口の止まった自転車のチェーンを直しに来てくれる人。今は通行人の「自転車を押す人」の絵を借りていて、横丁を歩く通行人と見分けにくい')
AR12_REF = ['public/assets/portraits/past_fumi_smile.webp（写しの富美）', 'public/assets/portraits/past_kiyoshi_normal.webp（写しの清志）']
AR12_HEAD = f"""{STYLE}

A single nostalgic memory photograph for a story RPG. Landscape 4:3 image. It should look like an old printed photo taken in a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era): warm faded sepia tones with only soft hints of the original colors, slight film grain, gentle light leaks and soft focus at the edges, as if remembered. Do not draw a photo frame or border; the picture fills the whole image.
The couple are the man and the woman in the attached portraits: Kiyoshi, a man of about 45, and Fumi, his wife of about 42, who has just come home from a month in hospital. Keep their hairstyles and clothes as in the portraits, drawn as small figures in a scene (not close-up portraits). Kiyoshi is always seen from behind or from the side with his face turned away, unless the scene says otherwise.
"""
AR12_TAIL = "\nAbsolutely no letters or text anywhere, no watermark."
add('思い出の一枚（1-2）：八百屋の前', AR12_REF, 'photo_m12_tomato.png', AR12_HEAD + """Scene: in front of a greengrocer's shop at sunset, with crates of vegetables and a mountain of red tomatoes. The cheerful greengrocer in a towel headband pushes a paper bag full of tomatoes into Kiyoshi's hands, laughing ("a gift for her homecoming"). Kiyoshi, seen from behind, bows his head a little, embarrassed. Shoppers blurred in the background.""" + AR12_TAIL, '1晩目（入口）。清志さんが富美さんを迎えに行く前の支度')
add('思い出の一枚（1-2）：倉庫の前の冷えたラムネ', AR12_REF, 'photo_m12_ramune.png', AR12_HEAD + """Scene: behind a small candy shop, in front of an old tin warehouse at sunset. A small old woman in a white apron lifts two bottles of ramune out of a cooler box full of ice and hands them to Kiyoshi, seen from behind. Drops of water shine on the cold glass bottles.""" + AR12_TAIL, '1晩目（倉庫の路地）。富美さんの好きなラムネ')
add('思い出の一枚（1-2）：荷台の座布団', AR12_REF, 'photo_m12_carrier.png', AR12_HEAD + """Scene: a black, sturdy old bicycle parked on its stand in a narrow side street, in front of a small bicycle shop at sunset. A soft flat floor cushion (zabuton) with a faded flower pattern is carefully tied onto the rear carrier with a cord, so that someone can sit on it comfortably. No people in the picture, only the bicycle and the long evening shadows.""" + AR12_TAIL, '2晩目（横丁）。乗る人のために、だれかが用意した')
add('思い出の一枚（1-2）：ラジオを抱えた男の子', AR12_REF, 'photo_m12_radio.png', AR12_HEAD + """Scene: in front of an electronics shop with boxy televisions in the window, at sunset. An 8-year-old boy hugging a small transistor radio waves happily at a bicycle passing by. On the bicycle, Kiyoshi pedals, seen from behind, and Fumi sits sideways on the cushion on the rear carrier, holding his shirt, smiling and waving back at the boy. Shopkeepers in the background turn to watch them, smiling.""" + AR12_TAIL, '2晩目（中ほど）。商店街じゅうが「おかえり」と迎える')
add('思い出の一枚（1-2）：最後の一枚', AR12_REF, 'photo_m12_last.png', AR12_HEAD + """Scene: at the top of a gentle hill road above the town, at sunset, with the whole town glowing orange below. Kiyoshi, on the bicycle, has stopped pedaling and turns his head back over his shoulder toward Fumi sitting on the rear carrier; we see his face only in soft profile, half hidden by the backlight, a little embarrassed. Fumi looks at him, surprised, her eyes shining. The long shadows of the two stretch down the hill.""" + AR12_TAIL, '3晩目（坂の上）。4枚そろえた人だけ。清志さんの顔が、ここで初めて見える（逆光で半分）')
add('部品：正面向きの店の続き（たばこ屋・自転車屋・花屋・床屋）', ['parts_a12_shops_front.png（届いた正面向きの店8軒。絵柄・角度・大きさ・幅の見本）', 'docs/sketches/a12_v1/game_gate_crowd.png（ゲームの画面。並べた様子の見本）'], 'parts_a12_shops_front2.png', af_parts(2, 2, [
    'a small tobacco shop: a narrow two-story wooden shop house with a small glass sales window at the front counter, a pink public telephone on the counter, a blank red signboard and shelves of cigarette boxes (no letters) behind the glass.',
    'a bicycle shop: a two-story mortar shop house with its front wide open, bicycles lined up and hanging inside, an air pump, tools and tires on the wall, a blank signboard.',
    'a florist: a two-story shop house with a green awning, buckets of colorful summer flowers on low steps under the awning, potted plants, a blank signboard.',
    'a barber shop: a two-story mortar shop house with a glass door, a red, white and blue spinning barber pole beside the door, a big window showing a barber chair, a blank signboard.',
], """ These are shops of a Japanese shopping street (shotengai) on a summer evening in 1988 (late Showa era). Each shop faces the viewer (its front faces the bottom of the image), exactly like the attached shop sheet.
Every shop has the same size as the shops in the attached sheet: about 5 steps wide, with the shop entrance on the LEFT side of the front and the shop's goods on the right side, like the attached shops.
Match the attached shop sheet EXACTLY in anime art style, camera angle (about 50 degrees from the bottom), warm sunset lighting and scale. No people, no ground. Absolutely no letters, numbers or logos anywhere."""), '中ほどの上の店は、届いている時計屋・電器屋・金物屋に、たばこ屋を足して並べる。自転車屋は横丁、花屋・床屋はほかの部屋で使う')
add('部品の箱：商店街の上にかかる物（門・提灯のひも・のぼり）', ['ground_a12_gate.png（届いた門のある入口の絵。門・提灯・のぼりの見本）', 'ground_a12_gate_clean.png（消した版。大きさの見本）'], 'parts_a12_over.png', af_parts(2, 3, [
    'the arch-shaped arcade gate exactly like the one in the attached shopping street picture: two square wooden posts with round glowing lamps on top and a glowing arch across them (no letters). About 8 steps wide; the arch is high enough for people to walk under. Let it fill the cell width.',
    'a string of red-and-white paper lanterns hanging from a rope, sagging in a gentle curve, about 8 steps long, seen from the same angle as the attached picture, exactly like the lantern strings in it. Let it fill the cell width.',
    'the same kind of lantern string with warm white paper lanterns.',
    'a tall thin wooden banner pole with a long vertical red banner (nobori) hanging from it (no letters), about 3 steps tall.',
    'the same banner pole with a yellow banner.',
    'the same banner pole with a dark blue banner.',
], ' These are things that hang over or stand in a shopping street, so people will walk under or in front of them. Draw every object complete with clean, crisp outlines, including the thin ropes and poles. Match the attached picture exactly in style, lighting and scale. No letters anywhere.'), '2枚の違いから切り抜いた上の層は、細い所が欠けたので、部品として頼み直す（開発者：クオリティー優先）')
add('部品：提灯のひも（長く、提灯を小さく）', ['ground_a12_gate.png（届いた門のある入口の絵。提灯の大きさの見本）', 'parts_a12_over.png（届いた部品の絵。絵柄の見本）'], 'parts_a12_lanterns.png', af_parts(2, 1, [
    'a LONG rope strung across a shopping street, about 9 steps long, sagging in a gentle curve, with NINE SMALL red-and-white paper lanterns hanging from it at even spacing. Each lantern is small (about half a step tall), like the lantern strings in the attached shopping street picture. Let it fill the whole cell width.',
    'the same long rope with nine small warm white paper lanterns.',
], ' Match the attached parts sheet exactly in drawing style and the attached shopping street picture in lantern size. Clean, crisp outlines including the thin rope. No letters anywhere.'), '届いた提灯のひもは、通りの幅に広げると提灯が人の頭ほどに大きくなったので、ひもを長く・提灯を小さくして頼み直す')
add('部品の箱2：地面に貼る物', AP_REF + ['kit_lane_ground.png（上で作った絵）'], 'kit_lane_decals.png', af_parts(3, 3, [
    'a long strip of grass tufts and small weeds that grows along the base of a wall, lying flat on the ground, horizontal, about 6 steps long and less than 1 step deep.',
    'a long low concrete curb with a shallow concrete gutter beside it and one small metal drain grate, lying on the ground, horizontal, about 6 steps long.',
    'a shallow puddle on packed earth reflecting the dusk sky, about 2 steps wide, irregular round shape.',
    'a patch of scattered pebbles, a few fallen leaves and bottle caps on the ground, about 2 steps wide.',
    'two worn wheel ruts in the earth where carts and light trucks pass, horizontal, about 5 steps long.',
    'an irregular patch of old stone paving with ragged broken edges, as if half buried in the earth, about 3 steps wide.',
    'a round iron manhole cover set in the ground, about 1 step wide.',
    'a patch of moss and tiny weeds on the ground, irregular shape, about 2 steps wide.',
    'a long soft shadow of house eaves lying on the ground (a dark, slightly blue, semi-transparent band with a blurred lower edge), horizontal, about 6 steps long.',
], ' Every piece here lies FLAT on the ground (no height), seen from the same view as the attached map. Give each piece a clear, slightly ragged natural outline so it can be cut out from the white background; do not fade its edges into white.'), '地面の下敷きの上に重ねる')
add('部品の箱3：裏通りの縁の部品', AP_REF, 'kit_lane_edges.png', af_parts(3, 3, [
    'the back side of a row of two old Japanese wooden houses joined together, seen from the street behind them: dark tiled roofs, wooden walls, a back door with a small warm lamp, a frosted window, an air conditioner outdoor unit, a gas meter and a few potted plants at the base. About 8 steps wide and 3 steps tall (let it fill the cell width).',
    'the same kind of house back, a different single house with a laundry pole (two metal stands and a bar) in front of it and a lit window. About 5 steps wide.',
    'only the dark tiled roofs of a row of old houses seen from above and behind (the houses face away from the viewer, so only the back slope of the roofs is visible, no walls). About 7 steps wide and 2 steps deep.',
    'an old grey concrete block wall about chest high, straight, running left to right, with a little moss at its base. About 4 steps wide.',
    'the same concrete block wall running from top to bottom (seen from its side), about 4 steps long.',
    'the same concrete block wall making an L-shaped corner (one part running left to right, the other going down from its left end). About 2 by 2 steps.',
    'an old wooden board fence running left to right, about 4 steps wide, with ONE board missing near its right end, leaving a narrow gap a child could squeeze through, with the broken board lying on the ground beside it.',
    'a dense, neatly trimmed hedge, running left to right, about 4 steps wide and waist high.',
    'a large cluster of trees and bushes for the corner of a map, dense dark green with some yellow leaves, about 3 steps wide.',
], ' Match the attached parts sheet exactly in scale, view and style.'), 'ブロック塀・生け垣・柵はつなげて長くする')

# ---- AQ. 思い出の一枚（段階301） ----
section('AQ. 思い出の一枚：新しい1-1 の4枚（段階301）', '新しい1-1 で拾う「思い出の一枚」の中身。今は写真の札に場面を言葉で書いているだけ。幼いゆうま（10歳）とひなの（7歳）の、あの夜の縁日の一場面。添付は、写しのゆうまと写しのひなのの立ち絵（顔と服をそろえるため）')
AQ_REF = ['public/assets/portraits/past_yuma_smile.webp（写しのゆうま）', 'public/assets/portraits/past_hinano_smile.webp（写しのひなの）']
AQ_HEAD = f"""{STYLE}

A single nostalgic memory photograph for a story RPG. Landscape 4:3 image. It should look like an old printed photo taken at a Japanese summer shrine festival in the late Heisei era: warm faded sepia tones with only soft hints of the original colors, slight film grain, gentle light leaks and soft focus at the edges, as if remembered. Do not draw a photo frame or border; the picture fills the whole image.
The two children are the brother and sister in the attached portraits: Yuma, a 10-year-old boy, and Hinano, his 7-year-old sister in a yukata. Keep their faces, hairstyles and outfits as in the portraits, drawn as small figures in a scene (not close-up portraits).
"""
AQ_TAIL = "\nAbsolutely no letters or text anywhere, no watermark."
add('思い出の一枚：鳥居の前', AQ_REF, 'photo_m_gate.png', AQ_HEAD + """Scene: at dusk, in front of a red shrine gate (torii) at the festival entrance, under a row of red paper lanterns. Hinano, excited, pulls her reluctant brother Yuma by the sleeve toward the festival, smiling back at him; Yuma frowns a little with his hands in his pockets. Festival crowds blurred in the background.""" + AQ_TAIL, '提灯は赤')
add('思い出の一枚：やぐらの陰', AQ_REF, 'photo_m_yagura.png', AQ_HEAD + """Scene: in the shadow of the festival drum tower (yagura), lit by white paper lanterns. Yuma alone, crouching, counts a few coins in a small cheap wallet on his palm with a serious face (enough for just one try of goldfish scooping). Dancers of the bon dance circle blurred behind him.""" + AQ_TAIL, '提灯は白')
add('思い出の一枚：屋台の裏の囲い', AQ_REF, 'photo_m_shooting.png', AQ_HEAD + """Scene: a narrow quiet spot behind the festival stalls, surrounded by old wooden board fences, under a single blue paper lantern. Hinano, alone and lost, hugs a small plastic bag with one red goldfish to her chest and calls out for her brother with teary eyes. The festival lights glow faintly beyond the fence.""" + AQ_TAIL, '提灯は青')
add('思い出の一枚：池のほとり', AQ_REF, 'photo_m_pond.png', AQ_HEAD + """Scene: at night, on stepping stones at the edge of a small pond in the shrine woods. Yuma and Hinano crouch side by side, their heads close together, peering happily into a small plastic bag with two goldfish (one red, one black), as if deciding their names. A faint firework blooms in the sky and reflects on the water.""" + AQ_TAIL, '兄妹が金魚に名前を付ける夜。区画の題「金魚の名前」につながる1枚')
add('思い出の一枚：最後の一枚（4枚そろえた人だけ）', AQ_REF + ['photo_m_pond.png（届いた池のほとりの写真。絵柄と色あせ方の見本）'], 'photo_m_last.png', AQ_HEAD + """Match the attached pond photo exactly in art style, sepia fading and the children's look.
Scene: at night, at the top of the old stone steps in front of a small shrine, fireworks bursting across the whole sky. Yuma holds the plastic bag with the two goldfish (one red, one black) in one hand; with his other hand he holds Hinano's hand. Seen slightly from behind and to the side, both look up at the fireworks; Yuma's face is turned a little toward his sister with a shy, gentle smile, as if making a promise. The warmest and brightest of the photos, but still a faded memory.""" + AQ_TAIL, '「……来年も、連れてきてやるよ」。ゆうまが忘れていた約束の一枚')

# ---- AR. 新しい1-2：地面の絵と、昭和の商店街の部品の箱（段階306） ----
section('AR. 新しい1-2：地面の絵6枚と、昭和の商店街の部品の箱3枚（段階306）', '部屋の作り方の型（`docs/design/explore.md` の 2-7）で作る最初の新しい区画。地面の絵には地面と遠くの屋根・木だけを描き、店や看板など立つ物は部品の箱で頼む。時代は昭和63年（1988年）の夏の夕暮れ。添付は、その部屋の作りの下書き（`docs/sketches/a12_v1/<部屋>_plan.png`）と、届いた1-1 の入口の地面の絵（`ground3_fest2_gate.png`。絵柄・角度・光の見本）。上から順に作る（2枚目からは、1枚目に届いた1-2 の地面の絵も添付すると、そろいやすい）')
AR_REF = 'ground3_fest2_gate.png（届いた1-1 の入口の地面の絵。絵柄・角度・光の見本）'
AR_HEAD = f"""{STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground layer: the game will place the shops, signs, utility poles, bicycles and people on top of it later as separate pictures. Match the attached ground illustration exactly in art style, camera angle, scale and dusk lighting.
{AF_CAM}
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
Era and place: a small old shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset. Warm orange sunset light with long soft shadows; old worn asphalt with patched cracks, manhole covers, painted white road lines faded, concrete gutters along the edges.
"""
AR_TAIL = """
Keep everything inside the walkable area open ground: absolutely NO shops, buildings standing inside the area, signs, utility poles, vending machines, bicycles, crates, people or text. Absolutely no letters or text anywhere."""
def ar_ground(key, title, scene):
    add(f'地面の絵：{title}', [f'docs/sketches/a12_v1/{key}_plan.png（作りの下書き）', AR_REF], f'ground_a12_{key}.png', AR_HEAD + scene + AR_TAIL, '下書きは位置の目安')
AR_SHOP_HEAD = f"""{STYLE}

Map illustration for a top-down 2D RPG on mobile. Square 1:1 image (1024×1024). Match the attached map illustration exactly in art style, camera angle, scale and dusk lighting.
Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion.
The attached colored plan is only a rough guide for WHERE the areas are (a 24 by 24 grid). Paint a natural, believable place following it loosely; do not copy its blocks, grid or colors.
"""
AR_SHOP_TAIL = """
- Keep the middle of the street open and empty so characters can walk there: NO people, no bicycles, no carts, no benches or crates in the street itself.
Absolutely no letters, numbers or logos anywhere (shop signs and banners are plain colors or simple shapes)."""
AR_CLEAN = """Edit the attached image. Keep everything else exactly the same: the shops, roofs, goods, awnings, the tiled street, the planters, the colors, the sunset lighting and the camera angle.
Remove ONLY these things that hang over or stand in the street: the arch-shaped arcade gate with its two lamp posts, the strings of paper lanterns across the street, and all the tall banner poles with their hanging banners.
Where they were, paint the tiled street and the shop fronts naturally, continuing what is around them, as if those things had never been there. Do not add anything new. Absolutely no letters or text anywhere."""
add('地面の絵：商店街の入口（店も描き込む）', ['docs/sketches/a12_v1/gate_plan.png（作りの下書き）', AR_REF], 'ground_a12_gate.png', AR_SHOP_HEAD + """Scene: the entrance of a small, lively old shopping street (shotengai) in a Japanese town in the summer of 1988, at sunset.
- One narrow pedestrian shopping street (about 7 steps wide), paved with old colored tiles, runs straight up from the lower part of the image and leaves through the TOP edge. No cars, no road markings, no curbs, no separate sidewalks.
- Both sides of the street are packed with small two-story shops built wall to wall, their open fronts facing the street: vegetable shop, fish shop, candy shop on the left; rice shop, bookshop, hardware store on the right. Colorful awnings and short split curtains (noren) stick out over the street, goods spill out in front of the shops, hanging paper lanterns and small banners (no letters) are strung across the street. The street feels narrow, cozy and full of life.
- On the left, a little above the middle, a narrow dark alley (about 2 steps wide) between two shops leads to the LEFT edge.
- At the bottom of the shopping street, an arch-shaped arcade gate (no letters) spans the street entrance; below it, a small open space with a few planters, and a road (about 6 steps wide) leaving through the BOTTOM edge.""" + AR_SHOP_TAIL, '2026-11-27 届いた（店を描き込む書き方。地面だけの書き方では、建物が薄く商店街に見えなかった）')
add('地面の絵：商店街の入口から、張り出した物を消す', ['ground_a12_gate.png（届いた入口の絵）'], 'ground_a12_gate_clean.png', AR_CLEAN, '門・提灯のひも・のぼりは、人より上に描く部品にする（提灯のひもとのぼりは1-1 の部品を使い回す。門は部品の箱3）')
add('地面の絵：商店街の中ほど（店も描き込む）', ['docs/sketches/a12_v1/middle_plan.png（作りの下書き）', 'ground_a12_gate_clean.png（届いた入口の絵。絵柄と店のそろえ方の見本）'], 'ground_a12_middle.png', AR_SHOP_HEAD + """Match the attached shopping street entrance exactly in shop style, scale, tiles and lighting; this is the same street, further in.
Scene: the middle of the same small old shopping street in the summer of 1988, at sunset.
- The same narrow tiled pedestrian street (about 7 steps wide) comes in through the BOTTOM edge and runs straight up. Near the top it ends at old stone steps (about 4 steps wide) that climb up between trees and leave through the TOP edge toward a hill.
- IMPORTANT: build the shops exactly like in the attached entrance picture. Every shop stands along the street and its open shop front faces the STREET (the shops on the left face right, the shops on the right face left), seen at an angle from above. Do NOT turn the shop fronts toward the bottom of the image.
- Both sides are one continuous row of small two-story shops built wall to wall, with no gaps between them except the two alleys below: a watch and clock shop with clocks in the window, an electronics shop with boxy CRT televisions, a tiny tobacco shop with a red public telephone on the left; the front of an old public bathhouse with a short curtain, a futon shop and a pharmacy on the right. Awnings and noren stick out over the street.
- Exactly ONE narrow dark alley (about 2 steps wide) on each side, a little above the middle, between two shops: one leads to the LEFT edge, one to the RIGHT edge.
- At the BOTTOM edge, the street has the same width as the top of the attached entrance picture (about 7 steps), with the shop rows continuing to the bottom edge on both sides, so the two pictures join seamlessly.
- Do NOT draw lantern strings, banner poles or anything hanging across the street (they are added later as separate pictures).""" + AR_SHOP_TAIL, '入口と同じく店を描き込む。通りの上にかかる物は描かない')
ar_ground('bath', '銭湯の裏', """Scene: the quiet back of an old public bathhouse (sento), a little darker than the shopping street.
- Top: a narrow path (about 4 steps wide) leaves through the TOP edge in the center; on both sides, strips for the backs of buildings.
- Upper left: the back yard of the bathhouse, packed earth with scattered wood chips and ash, where firewood and a boiler will stand.
- Middle: a back alley of packed earth and old concrete that leaves through the RIGHT edge (a little above the middle, about 4 steps wide).
- Lower left: a tiny hidden corner of weeds and damp earth behind the yard, enclosed by walls (no visible way in from the alley).
- Lower middle: the alley narrows and ends in a quiet dead end with weeds.
- The rest of the edges: tiled roofs, an old concrete block wall and bushes.""")
ar_ground('store', '倉庫の路地', """Scene: a narrow back alley behind the shops where a candy shop keeps its storehouse.
- Top: strips for the backs of houses and shops along the top, with dark roofs above them at the very top edge.
- Middle: an open space of packed earth and old concrete (about 8 steps tall) where crates are unloaded, with a darker patch of earth on the left where a small storehouse will stand. It leaves through the RIGHT edge (a little above the middle, about 4 steps wide).
- Below it: strips for the backs of buildings, and in the center a long narrow alley (about 4 steps wide) going straight down and leaving through the BOTTOM edge.
- The rest of the edges: tiled roofs and old fences.""")
ar_ground('lane', '横丁', """Scene: a narrow side street off the shopping street, where a bicycle shop is.
- Top left: a strip of sidewalk where a row of small shops will stand facing down, dark roofs behind them at the top edge.
- Middle: a narrow street of old asphalt (about 6 steps tall) that leaves through the LEFT edge (a little above the middle, about 4 steps wide) and ends at the right.
- Lower middle: a short dead-end of packed earth going down.
- Far right: behind an old wooden fence with ONE missing board, a tiny hidden corner of weeds at the right edge (reached only through the gap in the fence).
- The rest of the edges: tiled roofs, fences and potted plants.""")
ar_ground('hill', '坂の上', """Scene: the top of a hill above the town, the place where the town can be seen at sunset.
- From the BOTTOM edge in the center, old stone steps (about 4 steps wide) climb straight up through bushes.
- At the top: a small open lookout of packed earth and a patch of old stone paving in the center, surrounded by a low hedge and bushes; beyond the hedge along the top edge, the distant rooftops of the town glow in the orange sunset.
- The rest of the edges: dense bushes and trees.""")
AR_PARTS_REF = ['ground_a12_gate.png（届いた1-2 の入口の絵。門の見本・絵柄）', 'parts_stalls_front.png（届いた1-1 の屋台の表。大きさの見本）']
add('部品の箱2：店の裏・横丁の店・端と角', AR_PARTS_REF, 'parts_a12_backs.png', af_parts(3, 3, [
    'the back of a small shop seen from behind: a tiled roof, a back door, an air conditioner outdoor unit, a few crates, about 3 steps wide.',
    'the back of another small shop: a tin roof, a back window, a gas meter, potted plants, about 3 steps wide.',
    'the back of a small shop with a laundry pole and a bicycle leaning on the wall, about 3 steps wide.',
    'a small bicycle shop seen from the FRONT (facing the bottom of the image): a few old bicycles lined up in front, tools and tires hanging inside, about 3 steps wide, for a side street.',
    'a small old house seen from the FRONT with a sliding door and potted plants, about 3 steps wide, for a side street.',
    'the END of a row of shops along a street that runs from the bottom to the top of the image: a plain end wall with a drainpipe facing the bottom of the image, about 4 steps deep and 1 step long, so a row of shops does not end abruptly.',
    'only the dark tiled roofs of a row of shops seen from above (no walls), about 6 steps wide, for the edges of the map.',
    'an old concrete block wall corner with moss (L shape), about 2 by 2 steps.',
    'an old wooden board fence, left to right, about 4 steps wide, with ONE board missing leaving a narrow gap.',
], ' Match the attached shopping street picture exactly in scale, view and style. Showa era (1988). No letters or numbers anywhere.'), '路地の部屋の店の裏・端と角')
add('部品の箱3：商店街の小物', AR_PARTS_REF, 'parts_a12_props.png', af_parts(3, 4, [
    'an old concrete utility pole with wires and a small street lamp, about 1 step wide and very tall.',
    'the arch-shaped arcade gate exactly like the one in the attached shopping street picture: two square wooden posts with round lamps on top and a glowing arch across them (no letters), about 7 steps wide, the arch high enough to walk under.',
    'an old drink vending machine (1988 style, no letters or logos), about 1 step wide.',
    'a red street-side mailbox (cylindrical, old style), about 1 step wide.',
    'a long red wooden bench (engawa-style) for in front of a candy shop, about 2 steps wide.',
    'an old bicycle with a rear carrier (a sturdy black bicycle), about 2 steps wide.',
    'a stack of wooden crates of ramune bottles, about 1 step wide.',
    'a small wooden storehouse with a tin roof and a sliding door, about 3 steps wide.',
    'the back of a public bathhouse: a tall brick chimney and a small boiler shed, about 3 steps wide.',
    'a pile of firewood stacked against a wall, about 2 steps wide.',
    'a low trimmed hedge with a short wooden railing for a hilltop lookout, about 4 steps wide.',
    'a few potted plants and morning glories on a bamboo trellis, about 2 steps wide.',
], ' Match the attached shopping street picture exactly in scale, view and style. Showa era (1988). No letters, numbers or logos anywhere.'))

# ---- AS. 新しい2-1：地面の絵と、町工場・銭湯・雪の路地の部品（段階328） ----
section('AS. 新しい2-1：地面の絵6枚と、町工場・銭湯・雪の路地の部品5枚（段階328）', '新しい1-2 に続いて、部屋の作り方の型（`docs/design/explore.md` の 2-7）で作る2つ目の区画（`docs/milestones/M3_explore_feel.md` の 18.）。時代は昭和44年（1969年）の冬、雪の町工場の路地。1-2 で落ち着いた形と同じく、地面の絵には建物も屋根も描かず（平らな地面だけ）、建物はすべて部品で頼む（上側に正面を向いた建物、手前に背の高い建物の裏）。晩ごとに朝・昼すぎ・夜と時刻が変わるので、曇った雪の日のくせのない明るさで頼み、時刻の色はゲームで重ねる。添付の作りの下書きは `docs/sketches/a21_v1/<部屋>_plan.png`（全体の図は `plan.png`）。上から順に作る（2枚目からは、1枚目に届いた2-1 の絵も添付すると、そろいやすい）')
AS_STYLE = 'Anime-style illustration for a Japanese story-driven RPG. Clean line art, soft cel shading with gentle watercolor-like lighting, nostalgic and emotional mood. No text, no watermark, no signature.'
AS_CAM = 'Camera: ONE consistent three-quarter top-down view, exactly the same as the attached map illustration: the camera looks down at about 50 degrees from the bottom of the image, every object shows its top and its front side (the side facing the bottom of the image), vertical edges stay vertical, no wide-angle distortion. Match the attached illustration in art style, scale and camera angle, but NOT in its sunset colors.'
AS_ERA = 'Era and place: a small back street of family-run metal workshops (machi-koba) in a Japanese town in the winter of 1969, on a snowy day. Thin fresh snow on the ground; the trodden paths show dark wet earth and old asphalt through the snow. Soft, even, overcast daylight with gentle cool blue-grey shadows (the game adds the morning, afternoon and night colors later, so keep the light neutral).'
AS_GROUND_REF = 'public/assets/maps/a21_sento_ground.webp（届いた2-1 の銭湯の前の地面の絵。雪・色・角度の見本）'
AS_FLAT = """
- Only the exits described above lead off the edges of the picture; do NOT add any other paths or passages.
- Keep everything flat and open: NO buildings, roofs, walls, fences, poles, wires, drums, machines, benches, bicycles, people or text. Where the plan shows buildings or walls, paint only plain flat ground (they are added later as separate pictures and will cover it).
Absolutely no letters anywhere."""
def as_ground(key, title, scene, n=24, memo='下書きは位置の目安。建物・塀は部品で置く', indoor=False):
    # 屋内（工場の中）は雪・昼の光の見本合わせを外し、画風と角度だけ合わせる（18-2）
    ref = ('The attached snowy ground illustration is another room of the same place, but outdoors: match only its art style, texture and camera angle, NOT its snow or daylight.'
           if indoor else
           'The attached snowy ground illustration is another room of the same place: match its snow, colors, light and texture exactly.')
    era = ('Era and place: inside a small family-run metal workshop (machi-koba) in a Japanese town in the winter of 1969, at night. Indoors: NO snow on the floor.'
           if indoor else AS_ERA)
    add(f'地面の絵：{title}', [f'docs/sketches/a21_v1/{key}_plan.png（作りの下書き）', AS_GROUND_REF], f'ground_a21_{key}.png', f"""{AS_STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, walls, machines, drums, poles and people on top of it later as separate pictures.
{AS_CAM.replace(', but NOT in its sunset colors', '')}
{ref}
The attached colored plan shows WHERE the areas are (a {n} by {n} grid). Follow it closely for the streets, the open areas and the exits; do not copy its blocks, grid or colors.
{era}
""" + scene + AS_FLAT, memo)
as_ground('alley', '路地の入口', """Scene: the ground of a narrow snowy back street of small workshops.
- A street of packed snow and old asphalt (about 7 steps tall) runs HORIZONTALLY across the middle, entering through the LEFT edge and ending near the right edge.
- Above the street (about 5 steps tall): a plain strip of old concrete with a little snow where a row of workshops and small shops will stand, facing down toward the street. On the right of it, a passage (about 4 steps wide) goes straight up and leaves through the TOP edge.
- Below the street (about 3 steps tall): a plain strip of snow-covered earth where the backs of houses will stand.""")
as_ground('sento', '銭湯の前', """Scene: the ground of a small snowy square in front of an old public bathhouse.
- An open square of trodden snow over old concrete (about 8 steps tall) runs HORIZONTALLY across the middle and leaves through the LEFT edge and the RIGHT edge (each about 4 steps wide).
- Above the square: plain strips of old concrete where the bathhouse (left) and two workshops (right) will stand facing down; between them, a short road (about 4 steps wide) goes straight up and leaves through the TOP edge.
- Below the square: a plain strip where the backs of houses will stand; on the right, a passage (about 4 steps wide) goes straight down and leaves through the BOTTOM edge.""")
as_ground('bath', '銭湯の裏', """Scene: the ground behind the same old public bathhouse, a little darker than the square.
- A back alley of trodden snow and dark earth (about 8 steps tall) enters through the LEFT edge and runs to the right.
- Upper left: a strip of bare earth and coal dust where a boiler shed and a chimney will stand (the snow has melted there).
- A little right of the middle, a shallow FROZEN PUDDLE of thick grey-blue ice crosses the whole alley from top to bottom (about 2 steps wide).
- Beyond the ice on the right: the alley continues and turns down into a short dead end that ends a little above the bottom edge.
- Lower left: a tiny hidden corner of snow-covered weeds.""")
as_ground('yard', '雪の資材置き場', """Scene: the ground of a snowy open yard where a workshop keeps its steel materials.
- An open yard of trodden snow over gravel fills most of the picture; it leaves through the RIGHT edge (in the middle, about 4 steps wide).
- Where the plan shows steel bar stacks, paint slightly darker, flattened snow with a few rusty stains, so paths wind between them.
- Upper left: the far corner of the yard, a little quieter and whiter. Lower left: a tiny hidden corner.""")
as_ground('gate', '工場の門（16×16の部屋）', """Scene: the ground of the approach to a small factory gate (a 16 by 16 grid, drawn to fill the square image).
- A road of trodden snow (about 6 steps wide) comes in through the BOTTOM edge, goes straight up through the middle and leaves through the TOP edge.
- Across the middle, a strip of old concrete where the factory gate will stand.
- Above it: a small courtyard of swept concrete with a little snow at the edges, the full width of the room.""", 16)
as_ground('factory', '工場の中', """Scene: the floor INSIDE a small old metal workshop on a winter night, seen from above with the roof and walls removed.
- Old wooden floorboards, worn and stained with machine oil, fill the room. A short passage (about 4 steps wide) at the bottom center leaves through the BOTTOM edge.
- Where the plan shows lathes and workbenches, paint darker, oilier floor; leave the paths between them clean.
Lighting: warm yellow light from bare bulbs above (the bulbs are added later), dim at the corners.""", memo='工場の中は夜だけなので、夜の明かりで頼む。屋内なので雪は描かせない。壁・機械は部品で置く', indoor=True)
AS_FRONT_REF = ['public/assets/sprites/parts/a12f_yaoya.webp（1-2 の正面向きの店の部品。絵柄・角度・大きさ・幅の見本）', 'public/assets/sprites/parts/a12f_tobacco.webp（同じく見本）']
def as_parts(rows, cols, cells, extra='', indoor=False):
    # 屋内（工場の中）は、昼の光・屋根の雪の前置きを夜の屋内に差し替える（18-2）
    era = ('Era: Japan, winter of 1969, at night, INSIDE a small metal workshop: warm yellow light from bare bulbs, no snow anywhere.'
           if indoor else 'Era: Japan, winter of 1969. Soft, even, overcast daylight; thin snow on roofs and on top of outdoor objects.')
    lines = '\n'.join(f'- Row {i // cols + 1}, column {i % cols + 1}: {c}' for i, c in enumerate(cells))
    return f"""{AS_STYLE}

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
{AS_CAM}
Layout: a grid of {rows} rows by {cols} columns on a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one beer crate.
{era}
{lines}{extra}"""
add('部品：正面向きの建物（八百屋・煙草屋・町工場・銭湯）', AS_FRONT_REF, 'parts_a21_fronts.png', as_parts(2, 3, [
    'a small vegetable shop: a low two-story wooden shop house, its front wide open toward the bottom of the image, wooden crates of winter vegetables (daikon, cabbages, mandarins) under a short eave, snow on the roof, about 5 steps wide.',
    'a tiny tobacco shop: a narrow two-story wooden shop house with a small glass sales window at the front counter and a red public telephone on the counter, snow on the roof, about 3 steps wide.',
    'a small metal workshop (machi-koba): a two-story wooden building with tin siding, wide sliding glass doors at the front with warm light inside, metal shavings at the doorstep, snow on the roof, about 5 steps wide.',
    'another small metal workshop: a one-story building with a saw-tooth roof and a small chimney pipe, a wooden sliding door half open, a few steel bars leaning by the door, snow on the roof, about 5 steps wide.',
    'an old wooden public bathhouse (sento) seen from the FRONT: a tall heavy tiled roof with a decorative gable, a plain-colored fabric curtain (noren, no letters) over the entrance, a small attendant window beside it, snow on the roof, about 8 steps wide.',
    'the front of a small factory building behind a wall: tin siding, a row of small windows with warm light, a tall chimney pipe, snow on the roof, about 6 steps wide.',
], ' Every building faces the bottom of the image (its front is the side we see), exactly like the attached shop parts. Match the attached shop parts exactly in scale, view and style, but with winter snow instead of summer sunset. No letters, numbers or logos anywhere.'), '通りの上側に並べる。1-2 の正面向きの店と同じ形')
add('部品：通りの手前の並び（家の裏。雪）', ['public/assets/sprites/parts/a12b_wood.webp（1-2 の手前の家の裏の部品。絵柄・角度・大きさ・高さの見本）', 'parts_a21_fronts.png（上で作った正面向きの建物）'], 'parts_a21_backs.png', as_parts(2, 3, [
    'a two-story old wooden house seen from BEHIND: dark weathered boards, a heavy black tiled roof with snow, a back door with a short eave, a laundry pole with a few frozen towels, about 5 steps wide.',
    'a two-story house seen from BEHIND covered in corrugated tin, a tin roof with snow, a small back window, a water barrel, about 5 steps wide.',
    'a one-story row house seen from BEHIND: a low tiled roof heavy with snow, a back window with a bamboo blind, a pile of firewood by the wall, about 5 steps wide.',
    'a two-story workshop seen from BEHIND: tin walls, a small back door, a rusty stovepipe, snow on the roof, about 5 steps wide.',
    'a low concrete block wall with snow on top and moss in the cracks, left to right, about 5 steps wide.',
    'a corrugated tin fence with snow on top, left to right, about 5 steps wide.',
], ' Every building is seen from BEHIND (its back faces the bottom of the image), so it can stand in front of a street, exactly like the attached part. Match the attached part exactly in scale, view and style, but in winter. No letters, numbers or logos anywhere.'), '通りの下側（手前）に並べる。塀は資材置き場・銭湯の裏の端にも使う')
AS_PARTS_REF = ['parts_a21_fronts.png（上で作った正面向きの建物。絵柄・大きさの見本）']
add('部品の箱：銭湯の裏・資材置き場・工場の門', AS_PARTS_REF, 'parts_a21_yard.png', as_parts(3, 3, [
    'the back of an old public bathhouse: a small wooden boiler shed with THREE small iron fire doors in a row at the bottom (all closed and dark), about 6 steps wide.',
    'a tall brick chimney of a bathhouse with a little snow on top, about 1 step wide and very tall.',
    'a pile of split firewood, free-standing, snow on top, about 2 steps wide.',
    'two rusty steel oil drums standing side by side with snow on their lids, about 2 steps wide.',
    'a long stack of steel bars and pipes on wooden blocks, snow on top, about 5 steps wide and 2 steps deep.',
    'a smaller stack of steel plates and angle bars, snow on top, about 4 steps wide.',
    'a small factory gate: two square brick gate posts with a low sliding iron grille gate pulled OPEN to one side, about 8 steps wide, high enough to walk through.',
    'a long plain wooden bench with the snow brushed off its seat, about 3 steps wide.',
    'a wooden material shed seen from the front: a plain board wall, a tin roof covered in snow, a closed sliding door, about 6 steps wide.',
], ' Match the attached parts exactly in scale, view and style. No letters, numbers or logos anywhere.'), '銭湯の裏のボイラー・資材置き場・工場の門・銭湯の前の長いす')
add('部品の箱：工場の中', AS_PARTS_REF, 'parts_a21_factory.png', as_parts(3, 3, [
    'an old small metal lathe on a cast iron stand, painted dull green, oily, about 3 steps wide.',
    'an old drill press on a stand, painted dull green, about 2 steps wide.',
    'a BIG old lathe, long and heavy, painted dark green, with a wooden stool in front of it, about 6 steps wide (the main machine of the workshop).',
    'a wooden workbench with a vise, small files and a magnifying loupe on it, about 2 steps wide and 2 steps deep.',
    'a cast iron pot-bellied stove (daruma stove) with a kettle on top and a short chimney pipe, about 1 step wide.',
    'a wooden shelf full of small boxes of gears and screws, about 3 steps wide.',
    'a bare light bulb hanging from a cord with a tin shade, glowing warm yellow (drawn alone, the cord ends at the top of the cell).',
    'a metal trash bin full of metal shavings, about 1 step wide.',
    'the inside of a wooden workshop wall: plain boards with two small frosted windows showing snow outside, tools hanging on nails, about 8 steps wide (the back wall of the room).',
], ' Match the attached parts exactly in scale, view and style. Indoors at night: no snow on these objects, warm bulb light. No letters, numbers or logos anywhere.', indoor=True), '工場の中の機械・作業台・奥の壁。裸電球は人より上に描く')
add('部品の箱：雪の路地の小物', AS_PARTS_REF, 'parts_a21_props.png', as_parts(3, 4, [
    'an old wooden utility pole with wires and a small street lamp, snow on the crossbar, about 1 step wide and very tall.',
    'a sturdy black delivery bicycle with a big rear carrier, snow on the seat, about 2 steps wide.',
    'a red street-side mailbox (cylindrical, old style), snow on top, about 1 step wide.',
    'a small wooden stool with an old vacuum-tube radio on it (wooden case, round dial), about 1 step wide.',
    'a low wooden board fence, left to right, snow on top, about 4 steps wide.',
    'a snow-covered small pine tree in a pot, about 1 step wide.',
    'a tin bucket and a snow shovel leaning together, about 1 step wide.',
    'a pile of shoveled snow, about 2 steps wide.',
    'a small wooden cart with a few sacks under a straw mat, snow on top, about 2 steps wide.',
    'a stack of empty wooden vegetable crates with snow on top, about 1 step wide.',
    'a bare winter tree with snow on its branches, about 2 steps wide.',
    'a snowman with a tin bucket hat and charcoal eyes, about 1 step wide (small, made by children).',
], ' Match the attached parts exactly in scale, view and style. No letters, numbers or logos anywhere.'), '路地の小物')

# ---- AT. 新しい2-1 の通行人・話せる人の二頭身と、思い出の一枚（段階332） ----
section('AT. 新しい2-1：通行人と話せる人の二頭身、思い出の一枚（段階332）', '新しい2-1（`docs/milestones/M3_explore_feel.md` の 18.）の人の絵。1-2 と同じ作り方：通行人は3行4列の一覧、話せる人は1行3列、思い出の一枚は4枚＋最後の一枚（4:3）。昭和44年（1969年）の冬、雪の町工場の路地。上から順に作る（2枚目からは、届いた通行人の一覧も添付すると、そろいやすい）')
AT_CHIBI_REF = [
    'public/assets/sprites/people/a12c_housewife.webp（1-2 の通行人の二頭身。絵柄・頭身・線の太さ・大きさの見本）',
    'public/assets/sprites/people/a12t_grocer.webp（1-2 の話せる人の二頭身。同じく見本）',
    'public/assets/maps/a21_sento_ground.webp（2-1 の銭湯の前の地面の絵。雪の色と光の見本）',
]
AT_CHIBI_HEAD = f"""{AS_STYLE}

A sheet of chibi characters for a top-down 2D RPG on mobile. Match the attached chibi sprites EXACTLY in art style, two-heads-tall proportions, outline thickness and the size of the character in each cell.
"""
AT_WINTER = """Era and place: a small back street of family-run metal workshops (machi-koba) in a Japanese town in the winter of 1969, on a snowy day. Thick winter clothes of the late 1960s: wool coats, quilted hanten jackets, knitted scarves and caps, rubber boots. Light snow on shoulders and hats. Soft, even, overcast daylight (the game adds the time-of-day color later), so no warm sunset light."""
add('通行人の二頭身：昭和44年の冬の町工場の路地（2-1）', AT_CHIBI_REF, 'crowd_a21_chibi.png', AT_CHIBI_HEAD + """Layout: a grid of 3 rows by 4 columns on a plain pure white background, every cell exactly the same size (square), one character (or one small group) in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. No ground, no shadow, no text, no grid lines.
""" + AT_WINTER + """
Townspeople walking along the snowy back street. Mix of front views, side views and back views:
- Row 1: a factory worker in a gray work jacket and cap carrying a wooden toolbox (side view, walking right); a housewife in a quilted hanten jacket and apron carrying a bamboo basket with a radish sticking out (side view, walking left); an old man in a heavy wool coat and a flat cap, hands behind his back (front view); two elementary school boys in knitted caps and short pants with long socks, throwing a snowball (side view).
- Row 2: a delivery man pushing a heavy black bicycle with a crate on the rear carrier (side view, walking right); a young woman in a long wool coat and a knitted scarf, holding a washbasin with a towel and soap (going to the public bath, side view, walking left); a worker in a padded jacket shoveling snow with a wide snow shovel (front view); an old woman bent forward with a cloth bundle (furoshiki) on her back (back view).
- Row 3: a mother in a long coat holding a small child's hand, the child in a hooded coat and rubber boots (side view, walking left); a young apprentice in oil-stained work clothes blowing on his cold hands (front view); a man on his way home with a newspaper under his arm and a scarf over his mouth (back view); a girl with a red knitted hat and mittens holding a small snowman in her hands (front view).
Soft cel shading, clear dark outline so each character reads at a very small size. Absolutely no letters, numbers or logos anywhere.""", '1-2 の通行人と同じ並べ方（3行4列）。昭和44年の冬の普段着。時刻の色はゲームで重ねるので、曇りの明るさで')
add('2-1 の写しの人の二頭身（寿美・敏夫・八百屋の子ども）', ['public/assets/sprites/people/a21c_bathgirl.webp（届いた2-1 の通行人。絵柄・頭身・冬の服・大きさの見本）', AT_CHIBI_REF[1], 'public/assets/portraits/past_sumi_smile.webp（写しの寿美。顔・髪・服の見本）', 'public/assets/portraits/past_toshio_normal.webp（写しの敏夫。顔・髪・服の見本）'], 'talkers_a21_chibi.png', AT_CHIBI_HEAD + """Layout: a grid of 1 row by 3 columns on a plain pure white background, every cell exactly the same size (square), one character standing in the middle of each cell, feet on the same baseline about three quarters down the cell, at exactly the same scale. No ground, no shadow, no text, no grid lines.
""" + AT_WINTER + """
- Column 1: the young woman in the attached portrait (Sumi, 22 years old, the daughter of the public bath "Matsu-no-yu"): the same face and hairstyle as the portrait, a warm winter kimono-style top with a white apron, holding a hot-water bottle (yutanpo) wrapped in a cloth against her chest. Front view, a bright smile.
- Column 2: the young craftsman in the attached portrait (Toshio, about 25 years old, a senior workman of a small metal workshop): the same face and hairstyle as the portrait, oil-stained work clothes with a padded vest, a small file in his hand, a slightly cynical half smile. Front view.
- Column 3: an 8-year-old boy, the son of the greengrocer: a knitted cap, a thick sweater, short pants with long socks and rubber boots, red cheeks, holding a mandarin orange in each hand. Front view, beaming.
Soft cel shading, clear dark outline so each character reads at a very small size. Absolutely no letters, numbers or logos anywhere.""", '新しい2-1 の話せる写しの人（銭湯の娘・先輩の職人・八百屋の子ども）。ラジオと四角い穴は人ではないので、絵は頼まない（ラジオは小物の絵を使う）')
AT_PHOTO_REF = ['public/assets/portraits/past_isamu_serious.webp（写しの若い勇夫）', 'public/assets/portraits/past_genzo_normal.webp（写しの親方の源三）', 'public/assets/portraits/past_sumi_smile.webp（写しの寿美）']
AT_PHOTO_HEAD = f"""{AS_STYLE}

A single nostalgic memory photograph for a story RPG. Landscape 4:3 image. It should look like an old printed photo taken in a small back street of metal workshops in a Japanese town in the winter of 1969, on a snowy day: faded sepia tones with only soft hints of the original colors, slight film grain, gentle light leaks and soft focus at the edges, as if remembered. Do not draw a photo frame or border; the picture fills the whole image.
The people are those in the attached portraits: Isamu, a young apprentice of about 18; Genzo, his master, a stern craftsman of about 55; Sumi, Genzo's daughter of 22 who sits at the counter of the public bath next door. Keep their faces, hairstyles and clothes as in the portraits, drawn as small figures in a scene (not close-up portraits).
"""
AT_PHOTO_TAIL = "\nAbsolutely no letters or text anywhere, no watermark."
add('思い出の一枚（2-1）：雪の路地を駆ける', AT_PHOTO_REF, 'photo_m21_run.png', AT_PHOTO_HEAD + """Scene: early on a snowy morning in the narrow back street, between a greengrocer and small workshops with snow on their roofs. Young Isamu runs toward the workshop, his breath white, a scarf flying behind him, his face tense but eager ("today is the day"). Footprints in the fresh snow behind him.""" + AT_PHOTO_TAIL, '1晩目（路地の入口）。「今日はお前がやれ」と言われた朝')
add('思い出の一枚（2-1）：番台の窓', AT_PHOTO_REF, 'photo_m21_bandai.png', AT_PHOTO_HEAD + """Scene: dusk on the same snowy day, in front of an old public bath with a dark noren curtain at its entrance and warm light and steam coming from its small counter (bandai) window; a street lamp has just come on. Isamu walks home alone, tired, his shoulders down, his oil-stained hands in his pockets (seen from the side). From the counter window, Sumi holds out a steaming cup of tea toward him with both hands, smiling gently, as if saying "you did well today". Gentle snow falling in the lamplight.""" + AT_PHOTO_TAIL, '1晩目（銭湯の前）。2026-12-08 1枚目（雪の路地を駆ける）に窓から顔を出す寿美が描かれたので、重ならないよう夕暮れの帰り道の場面にした')
add('思い出の一枚（2-1）：布にくるんだ湯たんぽ', AT_PHOTO_REF, 'photo_m21_yutanpo.png', AT_PHOTO_HEAD + """Scene: inside a cold small metal workshop. On a worn workbench next to a lathe, a metal hot-water bottle (yutanpo) wrapped in a faded flowered cloth, giving off a little steam. Isamu's two hands, red from the cold and stained with oil, reach for it to warm themselves. In the soft-focus background, the master Genzo's broad back at his desk by the window, not turning around (he pretends not to care).""" + AT_PHOTO_TAIL, '1晩目（銭湯の裏）。寿美が持ってきた（「父さんが、あいつの手を冷やすなって」）。2026-12-08 逆さまの新聞は最後の一枚まで取っておくため、ここの親方は背中だけ')
add('思い出の一枚（2-1）：作業台のルーペ', AT_PHOTO_REF, 'photo_m21_loupe.png', AT_PHOTO_HEAD + """Scene: dusk inside the workshop, a single bare light bulb on. On the empty workbench, an old magnifying loupe with a worn brass rim has been left next to a half-finished small gear and a file. At the door in the back, the master Genzo is leaving, seen from behind, his collar turned up against the snow. No one else.""" + AT_PHOTO_TAIL, '2晩目（工場の門）。親方は何も言わず、ルーペを置いて帰っていく')
add('思い出の一枚（2-1）：最後の一枚', AT_PHOTO_REF, 'photo_m21_last.png', AT_PHOTO_HEAD + """Scene: inside the workshop in the morning, warm light from a round iron stove. The master Genzo sits at a desk with his back half turned, hiding behind a spread newspaper; the newspaper is clearly held UPSIDE DOWN (the printed columns upside down, but no readable letters, only gray lines). Young Isamu stands in front of the desk holding out a small finished gear on his palm, nervous. Sumi peeks in from the doorway with a hot-water bottle, trying not to laugh.""" + AT_PHOTO_TAIL, '3晩目（工場の中）。4枚そろえた人だけ。ほめる時に背中を向ける親方（新聞は逆さま）')

# ---- AU. 新しい2-1 の工場の正面（扉が開いた）（2026-12-09） ----
section('AU. 新しい2-1：工場の正面（扉が開いた）（2026-12-09）', '開発者：室内に入るドアが、開いていない時と開いている時の差が分からない。閉じた絵（今の工場の正面）とまったく同じ建物で、正面の鉄の扉2枚だけが開いた絵を頼む。3晩目に工場の中へ入れるようになったら、この絵に替える')
add('部品：工場の正面（扉が開いた）', ['public/assets/sprites/parts/a21f_factory.webp（今の工場の正面。扉の閉じた絵。この絵とまったく同じ建物にする）', 'public/assets/maps/a21_gate_ground.webp（工場の門の地面の絵。雪・色・角度の見本）'], 'parts_a21_factory_open.png', f"""{AS_STYLE}

A single map object (part) for a top-down 2D RPG map on mobile, on a plain pure white background, centered with clear white space around it, uncropped. No ground under it except a small soft contact shadow directly beneath. No people, no letters or numbers anywhere.
{AS_CAM}
Redraw the FIRST attached image (a small metal workshop of 1969 Japan seen from the front: a corrugated tin wall, a long row of lit windows, a snowy gable roof, a tall metal chimney, and a low concrete block wall with two square gate posts in front) EXACTLY the same: same building, same size and proportions, same camera angle, same colors, same snow, same chimney and windows. Change only ONE thing:
- the two old green iron double doors between the gate posts are now swung OPEN inward (into the building), so each door leaf is seen at a steep angle along the inside edge of the doorway, and the doorway is an open dark entrance.
- through the open doorway we see the dim inside of the workshop: a concrete floor, the dark shapes of a lathe and a workbench, and warm yellow light from a bare bulb hanging deep inside, spilling a little onto the floor at the entrance. A little snow has blown onto the threshold.
Keep everything outside the doorway identical to the attached image. Era: Japan, winter of 1969. Soft, even, overcast daylight; thin snow on the roof and the top of the walls.""", '3晩目に工場の中へ入れるようになったら、閉じた絵と入れ替える（A21_OPEN_DOORS）')

# ---- AV. 新しい2-2：地面の絵と、学校・模擬店・文化祭の部品（段階335） ----
section('AV. 新しい2-2：地面の絵6枚と、学校・模擬店・文化祭の部品5枚（段階335）', '新しい2-1 に続いて、部屋の作り方の型（`docs/design/explore.md` の 2-7）で作る区画（`docs/milestones/M3_explore_feel.md` の 19.）。時代は平成18年（2006年）の秋、高校の文化祭の一日。1-2・2-1 と同じく、地面の絵には建物も屋根も描かず（平らな地面だけ）、建物・テント・機材はすべて部品で頼む。晩ごとに朝・昼・夕方と時刻が変わるので、秋の晴れた日のくせのない明るさで頼み、時刻の色はゲームで重ねる（お化け屋敷の教室は暗幕で暗い室内、体育館は夕方の室内の明かり）。添付の作りの下書きは `docs/sketches/a22_v1/<部屋>_plan.png`（全体の図は `plan.png`）。上から順に作る（1枚目が届いたら、2枚目からはその絵も添付すると、そろいやすい）')
AV_ERA = 'Era and place: the grounds of a Japanese public high school on the day of its autumn school festival in 2006. Clear, even, neutral autumn daylight with soft short shadows (the game adds the morning, noon and evening colors later, so keep the light neutral). A few fallen ginkgo and cherry leaves.'
# 1枚目（校門の前庭）は 1-2 の地面の絵を書き方・角度の見本にした。2枚目からは、届いた2-2 の校門の前庭の絵を見本にする（2026-12-12）
AV_GROUND_REF = 'public/assets/maps/a22_gate_ground.webp（届いた2-2 の校門の前庭の地面の絵。色・明るさ・書き方・角度の見本）'
def av_ground(key, title, scene, memo='下書きは位置の目安。校舎・テント・機材は部品で置く', indoor=None):
    ref = ('The attached paved ground illustration is another place of the same school, but outdoors: match only its flat way of drawing, its texture detail and its camera angle, NOT its daylight.'
           if indoor else
           'The attached paved ground illustration is another place of the same school: match its colors, light, paving and texture exactly.')
    era = indoor or AV_ERA
    add(f'地面の絵：{title}', [f'docs/sketches/a22_v1/{key}_plan.png（作りの下書き）', AV_GROUND_REF], f'ground_a22_{key}.png', f"""{AS_STYLE}

Ground illustration for a top-down 2D RPG map on mobile. Square 1:1 image (1024×1024). This is ONLY the ground: the game will place the buildings, tents, machines, furniture and people on top of it later as separate pictures.
{AS_CAM.replace(', but NOT in its sunset colors', '')}
{ref}
The attached colored plan shows WHERE the areas are (a 24 by 24 grid). Follow it closely for the paths, the open areas and the exits; do not copy its blocks, grid or colors.
{era}
""" + scene + AS_FLAT, memo)
av_ground('gate', '校門の前庭', """Scene: the ground of the front yard just inside a school gate.
- A short paved path (about 6 steps wide) comes in through the BOTTOM edge, a little right of the center, and opens into a wide front yard of light paving stones.
- The front yard (about 10 steps tall) fills the middle of the picture. Two small round flower beds with autumn flowers in the middle, and a small flower bed in the upper left corner.
- Above the yard: plain strips of paving where the school building wings will stand (left and right); between them, a path (about 4 steps wide) goes straight up and leaves through the TOP edge.
- Just above the bottom path: a plain strip where the school wall and the gate arch will stand.""")
av_ground('courtyard', '模擬店の中庭', """Scene: the ground of a school courtyard on festival day.
- A wide courtyard of packed earth and paving fills the picture. A path (about 4 steps wide) leaves through the BOTTOM edge and another through the TOP edge, both at the center.
- In the center: a round patch of grass with roots around it, where a big tree with a round bench will stand (about 7 steps wide).
- On the left edge, a little below the middle: a narrow passage (about 3 steps wide and 4 steps tall) in the SHADOW of the school building leaves through the LEFT edge; paint it clearly darker and cooler than the courtyard.
- Four flat rectangles of slightly worn ground where the food stall tents will stand (upper left, upper right, lower left, lower right), with a few paper scraps on the ground between them.
- Along the top: a plain strip of paving where the school building will stand.""")
av_ground('bikes', '駐輪場', """Scene: the ground of a bicycle parking area behind a school building.
- Concrete ground with painted white parking lines fills the picture. The way in comes through the RIGHT edge in the middle (about 4 steps tall).
- Six long flat strips where the rows of bicycle racks will stand (three rows of two, each about 7 steps wide and 2 steps deep), with gaps of plain concrete between them so you can weave through.
- Fallen yellow ginkgo leaves gathered along the walls. Lower left: a small quiet corner by the wall where a vending machine will stand.
- Along the top: a plain strip where the back wall of the school building will stand.""")
av_ground('corridor', '渡り廊下と音楽室の前', """Scene: the ground of a roofed outdoor walkway between school buildings and the corridor in front of the music room (the roof is not drawn; show only its soft shadow on the floor).
- A path (about 4 steps wide) comes in through the BOTTOM edge at the center and widens into a walkway of grey concrete tiles (about 6 steps wide) that runs straight up through the middle.
- In the middle on the right, a short corridor (about 6 steps tall) branches off and leaves through the RIGHT edge.
- In the upper part, a corridor (about 3 steps tall) runs across the FULL width of the picture, crossing the walkway; its left half, in front of the music room, is polished wooden school floor.
- Above that corridor, at the center, a narrower path (about 4 steps wide) goes straight up and leaves through the TOP edge (toward the gymnasium).
- Everywhere else: plain ground where walls and buildings will stand.""")
av_ground('classroom', 'お化け屋敷の教室', """Scene: the floor of a high school classroom turned into a haunted house for the festival, seen from above with the ceiling removed.
- Old wooden classroom floorboards fill the room. The entrance comes in through the LEFT edge in the middle (about 4 steps tall).
- The plan's dark lines are where black curtain walls and stacked desks will stand: paint only the plain floor there, with a faint line of dust.
- Dim purple-blue light, as if all the windows are covered with black curtains; a few small pools of warm light from paper lanterns on the floor.""", memo='暗幕で暗い室内。暗幕・机・おばけは部品で置く', indoor='Era and place: inside a Japanese high school classroom during the autumn school festival of 2006, all windows covered with black curtains, dim and a little spooky but still readable.')
av_ground('gym', '体育館', """Scene: the floor INSIDE a high school gymnasium on festival day, seen from above with the roof removed.
- A wide polished wooden gym floor with colored court lines fills the room. A short passage (about 4 steps wide) at the bottom center leaves through the BOTTOM edge.
- Along the top (about 4 steps tall): a plain strip where the raised stage will stand.
- Along the left and right sides: plain floor where rows of folding chairs will stand.
- Warm light from the stage lights falls on the upper half of the floor.""", memo='体育館は夕方のステージの明かり。ステージ・いすは部品で置く', indoor='Era and place: inside a Japanese high school gymnasium during the autumn school festival of 2006, in the late afternoon: warm indoor light.')
AV_FRONT_REF = ['public/assets/sprites/parts/a12f_tobacco.webp（1-2 の正面向きの店の部品。絵柄・角度・大きさの見本）', 'public/assets/maps/a22_gate_ground.webp（届いた2-2 の校門の前庭の地面の絵。明るさ・角度の見本）']
BG_WHITE = 'a plain pure white background, every cell the same size, one object centered in each cell with clear white space around it. Objects never touch each other or the cell edges. No ground under the objects except a small soft contact shadow directly beneath each one. No people, no letters or numbers anywhere.'
BG_GREEN = 'a flat solid pure green background (#00FF00, a chroma key green screen) that fills the whole image, every cell the same size, one object centered in each cell with clear green space around it. Objects never touch each other or the cell edges. No ground and no floor: the green stays one flat color everywhere except a small soft contact shadow directly beneath each object (a slightly darker green). Do not use any green color on the objects themselves. No people, no letters or numbers anywhere.'


def av_parts(rows, cols, cells, extra='', indoor=None, keep_colors=True, green=False):
    # green：緑の背景で頼む（2027-01-02。白い背景だと足もとの影や白い物が抜けにくい。届いたパイプいすで、緑の背景はきれいに抜けた）
    # 2枚目からは届いた2-2 の部品の一覧が見本なので、色も合わせる（1枚目だけ 1-2 の夕焼けの部品を見本にしたので、色は合わせない）
    era = indoor or 'Era: a Japanese high school on its autumn festival day in 2006. Clear, even, neutral autumn daylight.'
    cam = AS_CAM.replace(', but NOT in its sunset colors', '' if keep_colors else ', but NOT in its colors')
    lines = '\n'.join(f'- Row {i // cols + 1}, column {i % cols + 1}: {c}' for i, c in enumerate(cells))
    return f"""{AS_STYLE}

A sheet of separate map objects (parts) for a top-down 2D RPG map on mobile. The game places each part one by one on top of a ground illustration, so every part is drawn alone, complete and uncropped.
{cam}
Layout: a grid of {rows} rows by {cols} columns on {BG_GREEN if green else BG_WHITE}
Scale: all objects on this sheet share one consistent scale: one step (one grid square of the map) is about one person's shoulder width, about the size of one school desk.
{era}
{lines}{extra}"""
add('部品：学校の建物（正面と裏）', AV_FRONT_REF, 'parts_a22_school.png', av_parts(2, 3, [
    'the front of a two-story concrete school building wing (about 5 steps tall), seen from the FRONT: rows of large windows, the main entrance with glass doors and a shoe-locker area visible inside, colorful hand-made festival decorations (paper flowers, blank banners) hanging from the windows, about 8 steps wide.',
    'the front of another two-story school building wing (about 5 steps tall): rows of windows, a festival poster board (blank), a drain pipe, about 8 steps wide.',
    'the front of the music room on the ground floor of a school building: windows with a piano and music stands visible inside, a sliding wooden door left half open, a few instrument cases leaning by the door, about 8 steps wide.',
    'the back wall of a school building seen from the FRONT: plain concrete, small high windows, drain pipes, an outdoor tap, about 8 steps wide.',
    'a low school boundary wall of concrete with a metal fence on top, left to right, about 5 steps wide.',
    'a hand-made school festival entrance arch: two posts wrapped in colorful paper flowers and balloons, an arch on top with a blank banner, about 6 steps wide and high enough to walk under.',
], ' Every building faces the bottom of the image (its front is the side we see), exactly like the attached shop part. Match the attached part exactly in scale, view and style. No letters, numbers or logos anywhere.'), '校門の前庭・中庭・渡り廊下の上側に並べる。塀とアーチは校門')
AV_PARTS_REF = ['parts_a22_school.png（届いた学校の建物の部品の一覧。絵柄・大きさの見本）']
add('部品の箱：模擬店の中庭', AV_PARTS_REF, 'parts_a22_stalls.png', av_parts(3, 3, [
    'a school festival food stall: a white pop-up tent with a takoyaki griddle on a folding table, a few paper boats of takoyaki, about 4 steps wide.',
    'a school festival food stall: a pastel pop-up tent with a crepe hot plate and a menu board (blank), about 4 steps wide.',
    'a school festival food stall: a striped pop-up tent with a cotton candy machine and a few bags of cotton candy hanging, about 4 steps wide.',
    'a school festival stall: a pop-up tent with a folding table, a portable cassette radio (boombox) and a stack of hand-made flyers, about 4 steps wide.',
    'a big old zelkova tree with autumn leaves and a round wooden bench built around its trunk, about 7 steps wide.',
    'a grey electrical distribution box (breaker panel) on a short pole, its small door open, with a long extension power strip on the ground in front of it, about 1 step wide.',
    'a small portable floodlight on a tripod, switched off, with a cable, about 1 step wide.',
    'a reception tent for the festival: a folding table with a cash box, a stack of pamphlets and a hand bell, about 3 steps wide.',
    'a free-standing notice board on legs with pinned festival pamphlets (blank) and a few small notes, about 2 steps wide.',
], ' Match the attached parts exactly in scale, view and style. No letters, numbers or logos anywhere.'), '中庭の模擬店・大きな木の丸いベンチ（休憩所）・分電盤と投光器（仕掛け）・校門の受付と掲示板')
add('部品の箱：駐輪場と渡り廊下', AV_PARTS_REF, 'parts_a22_bikes.png', av_parts(3, 3, [
    'a long row of student bicycles parked in a metal rack under a thin corrugated roof, seen from the front, about 7 steps wide and 2 steps deep.',
    'a shorter row of student bicycles in a rack under a thin roof, about 4 steps wide and 2 steps deep.',
    'a drink vending machine with a small trash bin beside it, about 2 steps wide.',
    'a roofed outdoor school walkway section: two thin steel posts and a flat roof, seen from the front, about 6 steps wide (the roof is translucent so the floor under it stays visible).',
    'a few music stands and two guitar cases leaning against a wall, about 2 steps wide.',
    'a school bench of wood and steel, about 3 steps wide.',
    'a stack of folded cardboard signs and festival decorations, about 2 steps wide.',
    'a tall potted plant and a fire extinguisher, about 1 step wide.',
    'a metal shoe rack full of indoor shoes, about 3 steps wide.',
], ' Match the attached parts exactly in scale, view and style. No letters, numbers or logos anywhere.'), '駐輪場の自転車の列・自販機（隅）、渡り廊下の屋根・音楽室の前の譜面台')
add('部品の箱：お化け屋敷の教室', AV_PARTS_REF, 'parts_a22_haunted.png', av_parts(3, 3, [
    'a straight wall of black curtains hung on stacked school desks, left to right, about 6 steps wide.',
    'a shorter wall of black curtains on stacked desks, left to right, about 3 steps wide.',
    'a single black curtain panel on a rail, drawn CLOSED, about 1 step wide (a gap in a curtain wall that is shut).',
    'the same single black curtain panel, drawn OPEN and gathered to one side, about 1 step wide (the same gap, now open).',
    'a reception desk for a haunted house: a school desk covered with a black cloth, a paper lantern and a small hand-drawn route map (only arrows, no letters), about 2 steps wide.',
    'a cute paper ghost and a konnyaku hanging from a string on a fishing rod, about 1 step wide.',
    'a wall of black curtains on stacked school desks running from the BACK to the FRONT of the room (so from this view it is a narrow strip going up the picture: we see its top edge and its short front end), about 1 step wide and 5 steps deep.',
    'a small group of haunted house props on the floor: a fake gravestone made of cardboard, a plastic skull and a glowing paper lantern, about 2 steps wide.',
    'the classroom blackboard wall with the black curtains pulled back at the top, about 8 steps wide (the back wall of the room).',
], ' Match the attached parts exactly in scale, view and style. Indoors, dim purple-blue light. No letters, numbers or logos anywhere.', indoor='Era: inside a Japanese high school classroom turned into a haunted house for the autumn festival of 2006, dim but readable.'), '暗幕の壁（横向き2つ・縦向き1つ）と、めくれる暗幕（閉じた・開いた の2枚。仕掛け）・受付の机（順路の張り紙）')
add('部品の箱：体育館のステージ', AV_PARTS_REF, 'parts_a22_gym.png', av_parts(2, 3, [
    'a raised wooden school gym stage seen from the front with dark red curtains pulled to the sides, about 22 steps wide (very wide; it fills the whole top of the room).',
    'a drum set on a small riser, about 3 steps wide.',
    'a guitar amplifier stack and a microphone stand, about 2 steps wide.',
    'a pair of black PA speakers on stands, about 2 steps wide.',
    'a row of folding pipe chairs, side by side, about 2 steps wide and 7 steps deep (seen from the front).',
    'a stack of folded gym mats with a basketball, about 2 steps wide.',
], ' Match the attached parts exactly in scale, view and style. Warm late-afternoon indoor light and stage lights. No letters, numbers or logos anywhere.', indoor='Era: inside a Japanese high school gymnasium during the autumn festival of 2006, in the late afternoon.'), '体育館のステージ（ぬしの奥）・パイプいす')

add('部品の箱：体育館のパイプいす（並べ直し）', ['parts_a22_gym_ref.png（届いた体育館の部品の一覧から、角度の合わないパイプいすを白で消したもの。絵柄・大きさ・色の見本）'], 'parts_a22_chairs.png', av_parts(1, 2, [
    'ONE straight horizontal row of 6 folding pipe chairs standing side by side from left to right, all facing AWAY from the viewer toward the top of the image (the stage is at the top), so we see the BACK of every chair and a little of each seat behind it. All chairs stand on the same floor line; nothing is stacked upward. About 4 steps wide.',
    'the same kind of row but only 3 folding pipe chairs side by side, facing away from the viewer toward the top of the image (we see their backs), about 2 steps wide.',
], ' The chairs face the stage at the top, in the same camera view as the attached parts (from slightly above and behind the chairs). Match the attached parts exactly in scale, view and style. Warm late-afternoon indoor light. No letters, numbers or logos anywhere.', indoor='Era: inside a Japanese high school gymnasium during the autumn festival of 2006, in the late afternoon.'), '段階336d：前のパイプいす（奥へ7脚の列）は、いすを上へ積み上げた形で見下ろしの角度と合わなかった。ステージへ向いた横の列（背もたれが見える）で頼み直す')

add('部品の箱：奥へ続く暗幕の壁（描き直し）', ['parts_a22_haunted_ref.png（届いたお化け屋敷の部品の一覧から、積み上げた形の縦の壁を白で消したもの。絵柄・大きさ・色の見本）', 'docs/sketches/a22_v1/curtain_col_guide.png（形の手本の図。左が今の横の壁、右が頼む縦の壁の見え方）'], 'parts_a22_curtain_col.png', av_parts(1, 2, [
    'a wall of school desks covered with black curtains that runs straight AWAY from the viewer, from the bottom of the picture toward the top. It is exactly the same wall as the attached long curtain wall (desks with a black curtain hung on the front), only turned 90 degrees. Because the camera looks down from the front, it appears as ONE NARROW VERTICAL BAND, exactly like the right shape in the attached sketch: we look down on the wooden desk tops, lined up one behind another in a single file going up the picture (8 desk tops, each a flat wooden rectangle seen from above, all at the SAME height above the floor), and ONLY at the lower end do we see a front face: one desk width of black curtain hanging straight down to the floor, with the desk legs at the bottom. Along the left and right edges of the band only a very thin sliver of black curtain is visible. About half a step wide and 4 steps long.',
    'the same kind of wall but shorter: 4 desk tops in a single file going up the picture, with the black curtain front face only at the lower end, exactly like the right shape in the attached sketch but half as long. About half a step wide and 2 steps long.',
], ' This is NOT a tower, NOT a stack and NOT a staircase: the desks do not rise toward the top of the picture and do not overlap each other like stacked boxes; the far desks are simply farther away on the same flat floor, so their tops continue upward as one flat band. Use the attached sketch only for the shape, and the attached parts for the art style, colors and desk size (the band is exactly one desk wide, the same desk width as in the attached long curtain wall). Match the attached parts exactly in scale, view and style. Indoors, dim purple-blue light. No letters, numbers or logos anywhere.', indoor='Era: inside a Japanese high school classroom turned into a haunted house for the autumn festival of 2006, dim but readable.', green=True), '段階336e：前の縦向きの暗幕の壁は机を上へ積み上げた形で届き、組み立てた絵（天板を並べた形）も違和感があった。形の手本の図と、積み上げた絵を消した見本を添付し、「横の壁を90度回したもの」「塔・積み上げ・階段ではない」とはっきり書いて頼み直す')

MANUAL_DONE = [
    '- **W. 拠点のメニューの絵（段階226・227）**（6 枚）：砂の底（横長の帯）、星図・武器・ライブラリ・交換所・落とし物（縦長）。ムーブメント・アルバム・編成・町の小話の縦長は、今の横長の絵を使い回すと決めたので作らない（2026-11-17 開発者と）',
    '- **X. 寄り道の町の人と寄り道のタイル**（4 枚。2026-11-17）：五郎（八百屋の主人）、善次（時計屋の常連）、初江（駄菓子屋のおばあさん）、拠点のタイル「寄り道」（縦長）',
]


def main():
    """未対応の絵を上に、指示文つきで並べる。済んだ絵は下に名前だけ（指示文はこのファイルと台帳 src/data/assets.ts に残っている）"""
    pending = [(title, note, [it for it in items if it[2] not in DONE]) for title, note, items in ITEMS]
    pending = [p for p in pending if p[2]]
    # 今いちばん急ぐ章を上に（段階270：新しい1-1 の絵）
    pending.sort(key=lambda p: -13 if p[0].startswith('AV.') else -12 if p[0].startswith('AU.') else -11 if p[0].startswith('AS.') else -10 if p[0].startswith('AR.') else -9 if p[0].startswith('AQ.') else -8 if p[0].startswith('AP.') else -7 if p[0].startswith('AO.') else -6 if p[0].startswith('AN.') else -5 if p[0].startswith('AM.') else -4 if p[0].startswith('AL.') else -3 if p[0].startswith('AK.') else -2 if p[0].startswith('AJ.') else -1 if p[0].startswith('AI.') else 0 if p[0].startswith('AH.') else 0.5 if p[0].startswith('AG.') else 1 if p[0].startswith('AF.') else 2 if p[0].startswith('AE.') else 3)
    n_left = sum(len(items) for _, _, items in pending)
    n_done = sum(1 for _, _, items in ITEMS for it in items if it[2] in DONE)
    out = ['# 絵の「そのまま貼る一覧」', '',
           f'**まだの絵：{n_left} 枚**（済んだ絵 {n_done} 枚は、いちばん下に名前だけ）。上から順に作る。**1つの枠が1枚**。', '',
           '- 枠の中の文を全部コピーして、ChatGPT に貼る。「添付」に書いたファイルを一緒に送る（リポジトリの中の場所。スマホなら GitHub の画面から保存して添付）',
           '- できた絵は「保存名」の名前で保存して、まとめて Claude に送る（Claude は、立ち絵の背景を抜いた後に `scripts/shrink_portraits.py` で縮め、差分は `scripts/portrait_parts.py` で作る）。切り抜き・縮小・台帳への記入・ゲームへのつなぎは Claude がする',
           '- 気に入らない時は、同じ文でもう一度作るか、「ここを直して」と一言足して作り直してよい',
           '- 元の決まりは `docs/ART.md`（絵柄の共通部分・頭の文）。この一覧は `python3 scripts/art_queue.py` で作り直せる（届いた絵は DONE に足すと、下の「済んだ絵」に移る）',
           '- まだ一覧にない物：探索の地図を見回る2頭身のカイ（`docs/ART.md` の 5-8 の 4.。歩く二頭身のハルトがうまくいってから）。',
           '', '## まだの絵', '']
    for title, _, items in pending:
        out.append(f'- [{title}](#{anchor(title)})：{len(items)} 枚')
    out.append('')
    n = 0
    for title, note, items in pending:
        out += [f'### {title}', '']
        if note:
            out += [note, '']
        for name, attach, save, prompt, memo in items:
            n += 1
            out += [f'#### {n}. {name}', '']
            out.append(f'- 添付：{"、".join(f"`{a}`" for a in attach) if attach else "なし"}')
            out.append(f'- 保存名：`{save}`')
            if memo:
                out.append(f'- メモ：{memo}')
            out += ['', '```', prompt, '```', '']
    out += ['## 済んだ絵', '', '届いてゲームに入れた絵（指示文は `scripts/art_queue.py` と台帳 `src/data/assets.ts`）。', '']
    for title, _, items in ITEMS:
        done = [it for it in items if it[2] in DONE]
        if done:
            out.append(f'- **{title}**（{len(done)} 枚）：' + '、'.join(it[0] for it in done))
    out += MANUAL_DONE
    out.append('')
    with open('docs/ART_QUEUE.md', 'w') as f:
        f.write('\n'.join(out))
    print(f'docs/ART_QUEUE.md：まだ {n_left} 枚、済 {n_done} 枚')


def anchor(title):
    """GitHub の見出しの飛び先（英数字・かな漢字はそのまま、記号は消し、空白は -）"""
    import re
    return re.sub(r'[\s]+', '-', re.sub(r'[^\w\s\-ぁ-んァ-ヶー一-龠々〜]', '', title.lower()))


if __name__ == '__main__':
    main()
