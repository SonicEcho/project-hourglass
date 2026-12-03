import type { AreaDef, RoomDef, RoomPart } from '../core/explore';
import { composeLayout } from '../core/explore';
import { AREAS } from './areas';
import { box } from './rooms';
import { ITEMS } from './weapons';
import { A11_CHEST_ART, type CrowdFace } from './a11Rework';

// 段階312（docs/milestones/M3_explore_feel.md の 16-9）：新しい1-2「夕暮れの二人乗り」。段階324 で本番にした（AREAS.a12 を差し替える）。
// 今は6部屋の形と見た目だけ（段階313・314）。商店街は横に走る通りで、上に正面向きの店、手前に背の高い店の裏を並べる（写し docs/sketches/a12_v1/gate_h_backs.png）。
// 敵・宝箱・写しの人・会話のきっかけは、ほかの部屋ができてから置く

/**
 * 手前の建物の足もとの下の行（2026-11-29 開発者：道の真ん中が空きすぎ → 22 から上げて、通りを狭く見せる）。
 * 屋根の上の端は BACK_FOOT + 1 - 7.4 マスほど。屋根の後ろに隠れて歩けるのは、屋根の上の端から2行まで（それより下は建物の中なので通れない）
 */
const BACK_FOOT = 19;
const STREET_END = BACK_FOOT - 5;

/** 段階320：文字の地図のマスに印を書く（P はチェックポイント・休憩所） */
function mark(rows: string[], marks: [number, number, string][]): string[] {
  const out = rows.map((l) => [...l]);
  for (const [c, r, ch] of marks) out[r][c] = ch;
  return out.map((r) => r.join(''));
}

/**
 * 入口の地面（map.a12h_gate_ground。開発者が作った屋根のない絵）の歩ける所。
 * 0〜4行は上の店の帯、5〜STREET_END 行は通り（左右の端まで）、その下は手前の建物の帯で、9〜13列だけ下の端へ抜ける脇道
 */
const GATE_GROUND = mark(
  Array.from({ length: 24 }, (_, r) =>
    r < 5 ? '#'.repeat(24) : r <= STREET_END ? (r === 10 ? '.S' + '.'.repeat(22) : '.'.repeat(24)) : '#'.repeat(9) + '.'.repeat(5) + '#'.repeat(10),
  ),
  [[17, 7, 'P']],
);

/**
 * 段階317：手前の家（店の裏）12軒の絵の横縦の比（幅÷高さ）。届いた絵から測った。どの家も絵の高さ BACK_H マスで描く
 */
const BACK_RATIO: Record<string, number> = {
  a12b_mortar: 0.498, a12b_wood: 0.603, a12b_stairs: 0.498, a12b_tin: 0.612, a12b_balcony: 0.507, a12b_persimmon: 0.652,
  a12b_greentin: 0.879, a12b_tile: 0.688, a12b_well: 0.855, a12b_kitchen: 0.857, a12b_apart: 0.844, a12b_yard: 0.987,
};
const BACK_H = 7.4;
/**
 * 手前の家を、from 列から右へすき間なく並べる（足もとの下の行は foot、奥行き3）。足もとの幅は絵の幅より少し狭く（切り捨て）、
 * 絵は少し広く描くので、となりと重なってすき間ができない。名前の前に ~ を付けると左右を返す
 */
function backsRow(names: string[], from: number, foot: number): RoomPart[] {
  let c = from;
  return names.map((n) => {
    const flip = n.startsWith('~');
    const part = flip ? n.slice(1) : n;
    const natural = BACK_H * BACK_RATIO[part];
    const w = Math.max(1, Math.floor(natural));
    const out: RoomPart = { part, cell: [c, foot], w, d: 3, sw: natural + 0.1, ...(flip ? { flip: true } : {}) };
    c += w;
    return out;
  });
}

/** 入口の部品。cell は足もとの左下、w・d は足もとの幅・奥行き、sw は絵の幅（マス） */
export const A12_GATE_PARTS: RoomPart[] = [
  // 上：正面を向いた店（通りを向く）。幅5マスずつ、すき間なく
  { part: 'a12f_yaoya', cell: [0, 4], w: 5, d: 2, sw: 5.2 },
  { part: 'a12f_fish', cell: [5, 4], w: 5, d: 2, sw: 5.2 },
  { part: 'a12f_candy', cell: [10, 4], w: 5, d: 2, sw: 5.2 },
  { part: 'a12f_rice', cell: [15, 4], w: 5, d: 2, sw: 5.2 },
  { part: 'a12f_books', cell: [20, 4], w: 5, d: 2, sw: 5.2 },
  // 手前：背の高い店の裏（裏の壁と屋根がこちらを向く）。絵の高さが7.4マスほどになる幅で、屋根が通りの下の2マスほどにかかる。
  // 足もとより上の通りの下の方を歩くと、屋根の後ろに隠れる（2026-11-28 開発者）。脇道（9〜13列）はあける
  // 段階317（同じ家のくり返しをやめる）：部屋ごとに12軒から違う組み合わせ
  ...backsRow(['a12b_greentin', 'a12b_mortar'], -1, BACK_FOOT),
  ...backsRow(['a12b_wood', 'a12b_yard'], 14, BACK_FOOT),
  // 段階315：左の端（外への出口）の入口の柱。通りの上の側と下の側に1本ずつ
  { part: 'a12x_pillar', cell: [0, 6], w: 1, sw: 1.7 },
  { part: 'a12x_pillar', cell: [0, 14], w: 1, sw: 1.7, flip: true },
  // 2026-11-28（開発者：商店街らしい電灯や小物がない）：店先（5行）に、すずらん灯と昭和の商店街の小物。
  // 手前の建物の側は、屋根が通りの下の方にかかるので、電灯や小物を置いても屋根に隠れる。置くのは上の店の側だけ
  // 2026-11-30（開発者：はみ出しすぎて道の真ん中にぽつんと見える・大きさがおかしい）：店先の台も、それぞれの店の前の一列（5行）に入れる。
  // 大きさは人（幅1・高さ2マス）に合わせ、台は腰の高さ（絵の高さ1.5マスほど）
  // 2026-11-30（開発者：店前に全部一列は違和感。電灯・ベンチ・灰皿は道の真ん中にあってもおかしくない）：電灯は通りの中に、行をずらしてまばらに立てる。
  // ベンチと灰皿も通りの中に。旗と紙飾りは電灯のてっぺんどうしに張る（A12_DECOR）
  { part: 'a12p_lamp_flower', cell: [3, 10], w: 1, sw: 2.45 },
  { part: 'a12p_lamp_flower', cell: [12, 8], w: 1, sw: 2.45 },
  { part: 'a12p_lamp_flower', cell: [20, 11], w: 1, sw: 2.45 },
  { part: 'a12p_bench', cell: [7, 12], w: 2, sw: 1.9 },
  { part: 'a12p_ashtray', cell: [9, 12], w: 1, sw: 0.5 },
  { part: 'a12p_bench', cell: [15, 9], w: 2, sw: 1.9, flip: true },
  // 2026-11-30（開発者：上の店はだいたい左側が入口）：店先の物は、それぞれの店の右寄り（右の3列）に置き、入口の前（左の2列）はあける
  // 八百屋（0〜4列。入口 0〜1）
  { part: 'a12s2_yaoya', cell: [2, 5], w: 2, sw: 2.1 },
  { part: 'a12p_pots', cell: [4, 5], w: 1, sw: 1.3 },
  // 魚屋（5〜9列。入口 5〜6）
  { part: 'a12s2_fish', cell: [7, 5], w: 2, sw: 1.8 },
  { part: 'a12p_sign', cell: [9, 5], w: 1, sw: 0.95 },
  // 駄菓子屋（10〜14列。入口 10〜11。かき氷の旗は入口のわきに立てる）
  { part: 'a12p_kakigori', cell: [11, 5], w: 1, sw: 1.3 },
  { part: 'a12s2_engi', cell: [12, 5], w: 2, sw: 2.1 },
  { part: 'a12s2_freezer', cell: [14, 5], w: 1, sw: 1.3 },
  // こめ屋（15〜19列。入口 15〜16）
  { part: 'a12p_vending', cell: [17, 5], w: 1, sw: 1.25 },
  { part: 'a12p_phone', cell: [18, 5], w: 1, sw: 0.85 },
  { part: 'a12p_post', cell: [19, 5], w: 1, sw: 0.9 },
  // 本屋（20〜24列。入口 20〜21）
  { part: 'a12s2_books', cell: [22, 5], w: 1, sw: 1.25 },
  { part: 'a12p_crates', cell: [23, 5], w: 1, sw: 1.7 },
  // 止めてある自転車は、店先に入らないので通りの中に（電灯・ベンチと同じく、まばらに）
  { part: 'a12p_bikes', cell: [9, 9], w: 3, sw: 2.6 },
  // 段階319：地面にじかに描く平らな物（通れなくしない。敷石には水たまり・マンホール・落ち葉、アスファルトには落書き・打ち水・ひび割れ・タイヤの跡・かべぎわの草）
  { part: 'a12d_puddle', cell: [15, 12], w: 3, sw: 3, flat: true },
  { part: 'a12d_manhole', cell: [7, 10], w: 1, sw: 0.8, flat: true },
  { part: 'a12d_litter', cell: [10, 13], w: 2, sw: 1.8, flat: true },
];

/**
 * 段階313（docs/milestones/M3_explore_feel.md の 16-10）：商店街の中ほど。地面は入口の地面に、坂の上への石段（11〜16列）だけを貼った絵（map.a12h_middle_ground）。
 * 歩ける所は入口と同じで、上の店の帯の石段（11〜15列。2026-12-02 左の縁まで広げた）だけ上の端まで上れる（坂の上の部屋ができたら、上の出入口にする。3晩目まで柵で閉じる）
 */
const MIDDLE_GROUND = mark(
  Array.from({ length: 24 }, (_, r) =>
    r < 5 ? '#'.repeat(11) + '.'.repeat(5) + '#'.repeat(8) : r <= STREET_END ? '.'.repeat(24) : '#'.repeat(9) + '.'.repeat(5) + '#'.repeat(10),
  ),
  // 2026-12-03（開発者：狭い区画に回復できる所が多すぎる）：石段の下（13,8）の休憩所はやめ、3晩目を始める所としてだけ使う
  [[5, 8, 'P']],
);

/** 中ほどの部品。上の店は石段（11〜16.3列）にかからないように、左右に2軒ずつ。店先の物は、入口と同じく各店の右寄り */
export const A12_MIDDLE_PARTS: RoomPart[] = [
  // 左の端は、床屋の右半分だけが見える（入口から続く通りの店）
  { part: 'a12f_barber', cell: [-4, 4], w: 5, d: 2, sw: 5.2 },
  { part: 'a12f_hardware', cell: [1, 4], w: 5, d: 2, sw: 5.2 },
  // 時計屋（2晩目の始まり・休憩所の予定）
  { part: 'a12f_clock', cell: [6, 4], w: 5, d: 2, sw: 5 },
  // 電器屋（2晩目の番人の予定）・たばこ屋
  { part: 'a12f_tv', cell: [17, 4], w: 4, d: 2, sw: 5.2 },
  { part: 'a12f_tobacco', cell: [21, 4], w: 5, d: 2, sw: 5.2 },
  // 段階315・320：石段の上り口の柵。2晩目まで描く（その間は、壁 a12_wall_stairs で通れない）
  { part: 'a12x_barrier', cell: [12, 4], w: 4, sw: 4, walk: true, until: 2 },
  // 店先の物（入口は左の2列なので、右寄りに）
  { part: 'a12s2_hardware', cell: [3, 5], w: 2, sw: 1.9 },
  { part: 'a12p_ashtray', cell: [5, 5], w: 1, sw: 0.5 },
  { part: 'a12p_pots', cell: [8, 5], w: 2, sw: 1.6 },
  { part: 'a12p_sign', cell: [10, 5], w: 1, sw: 0.95 },
  { part: 'a12s2_wagon', cell: [18, 5], w: 2, sw: 1.8 },
  { part: 'a12p_vending', cell: [23, 5], w: 1, sw: 1.25 },
  // 通りの中：電灯・ベンチ・灰皿・止めた自転車をまばらに（入口とは違う位置に）
  { part: 'a12p_lamp_flower', cell: [3, 9], w: 1, sw: 2.45 },
  { part: 'a12p_lamp_flower', cell: [10, 11], w: 1, sw: 2.45 },
  { part: 'a12p_lamp_flower', cell: [20, 8], w: 1, sw: 2.45 },
  // 手前の屋根にかかる行（12行より下）には置かない（隠れて見えない）
  { part: 'a12p_bench', cell: [14, 9], w: 2, sw: 1.9, flip: true },
  { part: 'a12p_ashtray', cell: [16, 9], w: 1, sw: 0.5 },
  { part: 'a12p_bikes', cell: [6, 11], w: 3, sw: 2.6 },
  // 手前：段階317 で入口と違う家に（左右を返した家も混ぜる）
  ...backsRow(['a12b_tile', 'a12b_well'], -2, BACK_FOOT),
  ...backsRow(['~a12b_persimmon', 'a12b_apart'], 14, BACK_FOOT),
  // 段階319：地面にじかに描く平らな物（通れなくしない。敷石には水たまり・マンホール・落ち葉、アスファルトには落書き・打ち水・ひび割れ・タイヤの跡・かべぎわの草）
  { part: 'a12d_puddle', cell: [5, 9], w: 3, sw: 3, flat: true },
  { part: 'a12d_litter', cell: [17, 13], w: 2, sw: 1.8, flat: true },
  { part: 'a12d_manhole', cell: [22, 11], w: 1, sw: 0.8, flat: true },
  // 2026-12-02（開発者：部屋によって小物や人にかたよりがある）：入口のほかの部屋にも足した
  { part: 'a12p_phone', cell: [7, 5], w: 1, sw: 0.85 },
  { part: 'a12p_crates', cell: [21, 5], w: 1, sw: 1.4 },
];

/**
 * 段階314（docs/milestones/M3_explore_feel.md の 16-11）：残りの4部屋。地面の絵は物を置かない地面だけ（map.a12h_<部屋>_ground）。
 * 文字の地図は届いた絵にマス目を重ねて測った。行ごとに、歩ける列の範囲を書く（[行, 左の列, 右の列]）
 */
function ground(spans: [number, number, number][]): string[] {
  const rows = Array.from({ length: 24 }, () => [...'#'.repeat(24)]);
  for (const [r, a, b] of spans) for (let c = a; c <= b; c++) rows[r][c] = '.';
  return rows.map((r) => r.join(''));
}
const span = (r0: number, r1: number, a: number, b: number): [number, number, number][] => Array.from({ length: r1 - r0 + 1 }, (_, i) => [r0 + i, a, b]);

/** 銭湯の裏（入口の下）：上の脇道 7〜9列、裏の道 8〜14行（右へ倉庫の路地）、下の空き地 15〜18行。2026-12-01 開発者の地図直し（段階117。左下の隅はやめた） */
const BATH_GROUND = [
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#.......................',
  '#.......................',
  '#.......................',
  '#.......................',
  '#.......................',
  '#.......................',
  '#..............#########',
  '####...........#########',
  '####...........#########',
  '####...........#########',
  '####...........#########',
  '########################',
  '########################',
  '########################',
  '########################',
  '########################',
];
/** 倉庫の路地（中ほどの下）：上の脇道 7〜9列、裏の道 8〜14行（左へ銭湯の裏。右はかべ）、右下の荷さばきの空き地 15〜19行。2026-12-01 開発者の地図直し（段階117） */
const STORE_GROUND = [
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '#######...##############',
  '.......................#',
  '.......................#',
  '.......................#',
  '.......................#',
  '.......................#',
  '.......................#',
  '##.....................#',
  '######.................#',
  '######.................#',
  '######.................#',
  '######.................#',
  '######.................#',
  '########################',
  '########################',
  '########################',
  '########################',
];
/** 横丁（中ほどの右）：敷石の通り 7〜15行、右上のお地蔵さんの隅（20〜23列）。2026-12-01 開発者の地図直し（段階117。店先の物の足もとも含む） */
const LANE_GROUND = [
  '########################',
  '#####################...',
  '#####################.#.',
  '####################..#.',
  '####################....',
  '####################....',
  '####################.###',
  '..###..##...##........##',
  '......................##',
  '......................##',
  '.................#....##',
  '........#.............##',
  '............##........##',
  '......................##',
  '......................##',
  '......................##',
  '########################',
  '########################',
  '########################',
  '########################',
  '########################',
  '########################',
  '########################',
  '########################',
];
/** 坂の上（中ほどの上）：石段 10〜13列（15〜23行）、見晴らし台 6〜14行（下の角は草と茂み）。柵の向こうは通れない */
const HILL_GROUND = ground([...span(6, 11, 1, 22), [12, 2, 20], [13, 4, 18], [14, 6, 17], ...span(15, 23, 10, 13)]);


export const A12_BATH_PARTS: RoomPart[] = [
  // 上の帯：入口の手前の家を裏の道から見たもの。段階317 で入口と違う組み合わせに（脇道 7〜9列はあける）
  ...backsRow(['a12b_kitchen', 'a12b_balcony'], -2, 7),
  ...backsRow(['a12b_yard', 'a12b_mortar', 'a12b_wood'], 10, 7),
  // 段階315：下の帯に銭湯（見えるのは向こうの通りに面した正面と屋根。煙突は屋根の奥から空き地の側に立つ）。空き地にボイラー小屋と薪の山。
  // 左右は家（左下の寄り道の隅は、左の家の屋根に隠れる）
  ...backsRow(['a12b_tin'], -2, 23),
  ...backsRow(['~a12b_apart', 'a12b_wood', '~a12b_mortar'], 12, 23),
  { part: 'a12x_sento', cell: [3, 23], w: 9, d: 3, sw: 8.5 },
  // 2026-12-01（開発者：ボイラー・薪が大きすぎる。銭湯のまわりが少しさびしい）：小さくして、空き地と裏の道に物を足した。
  // 空き地の18行は銭湯の屋根に隠れるので、物は15〜17行に
  { part: 'a12x_boiler', cell: [5, 16], w: 2, sw: 2.2 },
  { part: 'a12p_bench', cell: [7, 15], w: 2, sw: 1.7 },
  { part: 'a12x_firewood', cell: [10, 16], w: 3, sw: 2.6 },
  { part: 'a12p_vending', cell: [14, 15], w: 1, sw: 1.25 },
  { part: 'a12p_pots', cell: [12, 17], w: 2, sw: 1.4 },
  { part: 'a12p_lamp_flower', cell: [2, 14], w: 1, sw: 2.45 },
  { part: 'a12p_bikes', cell: [16, 13], w: 3, sw: 2.6 },
  { part: 'a12p_ashtray', cell: [9, 15], w: 1, sw: 0.5 },
  // 段階319：地面にじかに描く平らな物（通れなくしない。敷石には水たまり・マンホール・落ち葉、アスファルトには落書き・打ち水・ひび割れ・タイヤの跡・かべぎわの草）
  { part: 'a12d_chalk', cell: [3, 12], w: 3, sw: 2.4, flat: true },
  { part: 'a12d_manhole', cell: [12, 10], w: 1, sw: 0.8, flat: true },
  { part: 'a12d_cracks', cell: [18, 13], w: 3, sw: 2.8, flat: true },
  { part: 'a12d_weeds', cell: [12, 8], w: 5, sw: 5, flat: true },
  // 2026-12-02（開発者：部屋によって小物や人にかたよりがある）：入口のほかの部屋にも足した
  { part: 'a12p_crates', cell: [21, 8], w: 1, sw: 1.4 },
];
export const A12_STORE_PARTS: RoomPart[] = [
  ...backsRow(['~a12b_apart', 'a12b_stairs'], -2, 7),
  ...backsRow(['a12b_tile', '~a12b_persimmon', 'a12b_greentin'], 10, 7),
  // 段階315：下の帯に駄菓子屋の倉庫（裏の壁が見える）と家。荷さばきの空き地に木箱とリヤカー
  ...backsRow(['a12b_yard', '~a12b_well', 'a12b_balcony'], -3, 23),
  ...backsRow(['~a12b_greentin'], 20, 23),
  { part: 'a12x_warehouse', cell: [13, 23], w: 7, d: 3, sw: 7 },
  // 2026-12-01（開発者：台車が大きすぎる）：小さくした
  { part: 'a12p_crates', cell: [8, 16], w: 2, sw: 1.4 },
  { part: 'a12s2_cart', cell: [17, 16], w: 2, sw: 2.2 },
  // 段階319：地面にじかに描く平らな物（通れなくしない。敷石には水たまり・マンホール・落ち葉、アスファルトには落書き・打ち水・ひび割れ・タイヤの跡・かべぎわの草）
  { part: 'a12d_tires', cell: [3, 11], w: 4, sw: 4, flat: true },
  { part: 'a12d_puddle', cell: [12, 10], w: 3, sw: 2.6, flat: true },
  { part: 'a12d_manhole', cell: [19, 12], w: 1, sw: 0.8, flat: true },
  { part: 'a12d_cracks', cell: [12, 18], w: 3, sw: 3, flat: true },
  { part: 'a12d_weeds', cell: [17, 19], w: 5, sw: 5, flat: true },
  // 2026-12-02（開発者：部屋によって小物や人にかたよりがある）：入口のほかの部屋にも足した
  { part: 'a12p_bikes', cell: [2, 8], w: 3, sw: 2.6 },
  { part: 'a12p_vending', cell: [14, 8], w: 1, sw: 1.25 },
  { part: 'a12p_ashtray', cell: [15, 8], w: 1, sw: 0.5 },
  { part: 'a12p_lamp_flower', cell: [18, 13], w: 1, sw: 2.45 },
  { part: 'a12p_pots', cell: [3, 14], w: 2, sw: 1.4 },
];
/** 横丁：上に自転車屋・花屋・床屋・こめ屋の続き（足もとは 5〜6行）、店先の物は右寄り。手前の家の裏は足もと 20 行（屋根が通りの下の2行にかかる） */
export const A12_LANE_PARTS: RoomPart[] = [
  { part: 'a12f_bicycle', cell: [0, 6], w: 5, d: 2, sw: 5.2 },
  { part: 'a12f_florist', cell: [5, 6], w: 5, d: 2, sw: 5.2 },
  { part: 'a12f_barber', cell: [10, 6], w: 5, d: 2, sw: 5.2 },
  { part: 'a12f_rice', cell: [15, 6], w: 5, d: 2, sw: 5.2, flip: true },
  { part: 'a12p_bikes', cell: [2, 7], w: 3, sw: 2.6 },
  { part: 'a12s2_flowers', cell: [7, 7], w: 2, sw: 1.7 },
  { part: 'a12p_pots', cell: [12, 7], w: 2, sw: 1.6 },
  { part: 'a12p_lamp_flower', cell: [8, 11], w: 1, sw: 2.45 },
  { part: 'a12p_lamp_flower', cell: [17, 10], w: 1, sw: 2.45 },
  { part: 'a12p_bench', cell: [12, 12], w: 2, sw: 1.9 },
  // 手前の家の裏（段階317：12軒から）
  ...backsRow(['a12b_balcony', 'a12b_greentin', 'a12b_stairs', '~a12b_well', 'a12b_tin', '~a12b_kitchen'], -2, 20),
  // 段階319：地面にじかに描く平らな物（通れなくしない。敷石には水たまり・マンホール・落ち葉、アスファルトには落書き・打ち水・ひび割れ・タイヤの跡・かべぎわの草）
  { part: 'a12d_puddle', cell: [13, 14], w: 3, sw: 3, flat: true },
  { part: 'a12d_litter', cell: [3, 9], w: 2, sw: 1.8, flat: true },
  // 2026-12-02（開発者：部屋によって小物や人にかたよりがある）：入口のほかの部屋にも足した
  { part: 'a12p_sign', cell: [11, 7], w: 1, sw: 0.95 },
  { part: 'a12p_vending', cell: [17, 7], w: 1, sw: 1.25 },
  { part: 'a12p_ashtray', cell: [14, 12], w: 1, sw: 0.5 },
];
/** 坂の上：見晴らし台の柵の手前にベンチを2つ（町を見わたす） */
export const A12_HILL_PARTS: RoomPart[] = [
  { part: 'a12p_bench', cell: [4, 7], w: 2, sw: 1.9 },
  { part: 'a12p_bench', cell: [18, 7], w: 2, sw: 1.9, flip: true },
  // 2026-12-02（開発者：部屋によって小物や人にかたよりがある）：入口のほかの部屋にも足した
  { part: 'a12p_lamp_flower', cell: [2, 7], w: 1, sw: 2.45 },
  { part: 'a12p_lamp_flower', cell: [21, 7], w: 1, sw: 2.45 },
];

/** 頭の上の飾り（仲間の上に重ねる。x・y は絵の左上のマス、w は絵の幅。1-1 の A11_DECOR と同じ形） */
export const A12_DECOR: { room: string; image: string; x: number; y: number; w: number; to?: [number, number] }[] = [
  // 2026-11-28（開発者：提灯は違う）：すずらん灯のてっぺんから隣の灯へ、三角の旗と夏の紙飾りを張る。
  // 2026-11-30：電灯を通りの中にまばらに立てたので、灯のてっぺん（足もとの下の端から4マス上の少し下）どうしを斜めに結ぶ（to まで。w は使わない）
  { room: 'a12h_gate', image: 'part.a12p_pennants', x: -4, y: 7.6, w: 0, to: [3.5, 7.5] },
  { room: 'a12h_gate', image: 'part.a12p_streamers', x: 3.5, y: 7.5, w: 0, to: [12.5, 5.5] },
  { room: 'a12h_gate', image: 'part.a12p_pennants', x: 12.5, y: 5.5, w: 0, to: [20.5, 8.5] },
  { room: 'a12h_gate', image: 'part.a12p_streamers', x: 20.5, y: 8.5, w: 0, to: [28, 8.6] },
  // 中ほど：灯は (3,9)・(10,11)・(20,8)。てっぺんは足もとの行 − 2.5 マスほど
  { room: 'a12h_middle', image: 'part.a12p_streamers', x: -4, y: 6.6, w: 0, to: [3.5, 6.5] },
  { room: 'a12h_middle', image: 'part.a12p_pennants', x: 3.5, y: 6.5, w: 0, to: [10.5, 8.5] },
  { room: 'a12h_middle', image: 'part.a12p_streamers', x: 10.5, y: 8.5, w: 0, to: [20.5, 5.5] },
  { room: 'a12h_middle', image: 'part.a12p_pennants', x: 20.5, y: 5.5, w: 0, to: [28, 5.6] },
  // 横丁：灯は (8,11)・(17,10)
  { room: 'a12h_lane', image: 'part.a12p_pennants', x: -4, y: 8.6, w: 0, to: [8.5, 8.5] },
  { room: 'a12h_lane', image: 'part.a12p_streamers', x: 8.5, y: 8.5, w: 0, to: [17.5, 7.5] },
];

// 段階313・314：部屋どうしの出入口。幅が違う出入口は、並びの割合で合わせて出る（core の passDoor）
const STREET_DOOR = { at: 6, width: STREET_END - 6 + 1 };
const ALLEY_DOOR = { at: 9, width: 5 };
const room12 = (id: string, layout: string[], parts: RoomPart[], image: string, doors: Partial<Record<RoomDef['exits'][number], [number, number]>>): RoomDef => {
  const exits = Object.keys(doors) as RoomDef['exits'];
  return {
    id, layout: composeLayout(layout, parts), exits, era: 'showa_late', image, parts, shadows: true,
    exitAt: Object.fromEntries(exits.map((k) => [k, doors[k]![0]])), exitWidth: Object.fromEntries(exits.map((k) => [k, doors[k]![1]])),
  };
};
const gate = room12('a12h_gate', GATE_GROUND, A12_GATE_PARTS, 'map.a12h_gate_ground', {
  right: [STREET_DOOR.at, STREET_DOOR.width], bottom: [ALLEY_DOOR.at, ALLEY_DOOR.width],
});
const middle = room12('a12h_middle', MIDDLE_GROUND, A12_MIDDLE_PARTS, 'map.a12h_middle_ground', {
  left: [STREET_DOOR.at, STREET_DOOR.width], right: [STREET_DOOR.at, STREET_DOOR.width], bottom: [ALLEY_DOOR.at, ALLEY_DOOR.width], top: [12, 4],
});
const bath = room12('a12h_bath', BATH_GROUND, A12_BATH_PARTS, 'map.a12h_bath_ground', { top: [7, 3], right: [8, 6] });
const store = room12('a12h_store', STORE_GROUND, A12_STORE_PARTS, 'map.a12h_store_ground', { top: [7, 3], left: [8, 6] });
const lane = room12('a12h_lane', LANE_GROUND, A12_LANE_PARTS, 'map.a12h_lane_ground', { left: [7, 9] });
const hill = room12('a12h_hill', HILL_GROUND, A12_HILL_PARTS, 'map.a12h_hill_ground', { bottom: [10, 4] });

const base = AREAS.a12;

/**
 * 新しい1-2（区画の id は a12 のまま）。今は6部屋の形だけの試しなので、敵・宝箱・写しの人・会話のきっかけ・晩の区切りは置かない。
 */
export const A12_REWORK: AreaDef = {
  ...base,
  rooms: [gate, middle, bath, store, lane, hill],
  // 輪：入口 → 銭湯の裏 → 倉庫の路地 → 中ほど → 入口。中ほどの右に横丁、石段の上に坂の上
  links: [
    { a: { room: 'a12h_gate', side: 'right' }, b: { room: 'a12h_middle', side: 'left' } },
    { a: { room: 'a12h_gate', side: 'bottom' }, b: { room: 'a12h_bath', side: 'top' } },
    { a: { room: 'a12h_bath', side: 'right' }, b: { room: 'a12h_store', side: 'left' } },
    { a: { room: 'a12h_middle', side: 'bottom' }, b: { room: 'a12h_store', side: 'top' } },
    { a: { room: 'a12h_middle', side: 'right' }, b: { room: 'a12h_lane', side: 'left' } },
    { a: { room: 'a12h_middle', side: 'top' }, b: { room: 'a12h_hill', side: 'bottom' } },
  ],
  // 段階320（docs/milestones/M3_explore_feel.md の 16-17）：晩の区切り。戦闘・コマの数（3・3・3＋ぬし）・途中の会話は今の 1-2 のまま、置き場所だけ新しい部屋へ。
  // 1晩目：入口・銭湯の裏・倉庫の路地。2晩目：中ほど（時計屋の休憩所から）・横丁も。3晩目：中ほどの石段から坂の上
  nights: [
    // 1晩目は中ほどへ行けないので、帰り口は入口の駄菓子屋の前の休憩所
    { koma: 3, goal: '清志さんの支度を追う', exit: { room: 'a12h_gate', cell: [17, 7] } },
    { koma: 6, goal: '二人の帰り道をたどる', start: { room: 'a12h_middle', cell: [5, 8] } },
    { goal: '坂の上の言葉を取り戻す', start: { room: 'a12h_middle', cell: [13, 8] } },
  ],
  walls: [
    // 入口の右（中ほどへ）と、倉庫の路地の上の脇道（中ほどへ）は2晩目から
    { id: 'a12_wall_middle', room: 'a12h_gate', cells: box(23, 23, 6, 14), opens: 2 },
    { id: 'a12_wall_store', room: 'a12h_store', cells: box(7, 9, 1, 1), opens: 2 },
    // 中ほどの石段（坂の上へ）は3晩目から。2晩目までは柵の絵
    // 2026-12-02（開発者：もう1マス左にもノイズ）：石段の左の縁（11列）まで
    { id: 'a12_wall_stairs', room: 'a12h_middle', cells: box(11, 15, 3, 4), opens: 3 },
  ],
  hunt: {
    gathers: [
      { id: 'a12_gather_clock', room: 'a12h_bath', cell: [4, 18], items: [ITEMS.ramuneGlass.id, ITEMS.phoneCord.id] },
      { id: 'a12_gather_slope', room: 'a12h_hill', cell: [3, 8], items: [ITEMS.tinSpring.id, ITEMS.menkoCard.id] },
      { id: 'a12_gather_tv', room: 'a12h_middle', cell: [17, 10], items: [ITEMS.phoneCord.id] },
      { id: 'a12_gather_alley', room: 'a12h_lane', cell: [21, 1], items: [ITEMS.ramuneGlass.id, ITEMS.tinSpring.id] },
    ],
  },
  // 宝箱：銭湯の屋根の陰（煙突の下。誘導なし）・横丁のお地蔵さんの隅・坂の上の見晴らし台の左
  chests: [
    { id: 'a12_chest_clock', room: 'a12h_bath', cell: [4, 18], items: [ITEMS.ramuneGlass.id], chainSnaps: ['c17_strobe'] },
    { id: 'a12_chest_alley', room: 'a12h_lane', cell: [21, 1], night: 2, items: [ITEMS.tinSpring.id], chainSnaps: ['c17_wide'] },
    { id: 'a12_chest_hill', room: 'a12h_hill', cell: [3, 8], night: 3, items: [ITEMS.ramuneGlass.id] },
  ],
  enemies: [
    // ---- 1晩目：コマは八百屋の前・駄菓子屋の前・倉庫の奥 ----
    { id: 'a12_e_gate', room: 'a12h_gate', patrol: [[2, 8], [8, 8]], battle: 'a12_n1_gate' },
    { id: 'a12_e_lower', room: 'a12h_gate', move: 'chase', patrol: [[14, 7], [10, 7]], battle: 'a12_n1_lower' },
    // 段階322：清志さんについていくと、倉庫の前に現れる（地図の出来事 ev_follow）
    { id: 'a12_e_middle', room: 'a12h_store', hidden: true, patrol: [[12, 17], [21, 17]], battle: 'a12_n1_mid' },
    { id: 'a12_e_entry', room: 'a12h_gate', until: 1, patrol: [[14, 13], [21, 13]], battle: 'a12_n1_entry' },
    { id: 'a12_e_tobacco', room: 'a12h_bath', until: 1, move: 'chase', patrol: [[4, 10], [14, 10]], battle: 'a12_n1_tobacco' },
    // 銭湯の裏の空き地の逃げる砂嵐（段階59）
    { id: 'a12_e_runner', room: 'a12h_bath', until: 1, move: 'flee', patrol: [[11, 15]], battle: 'a12_runner' },
    // ---- 2晩目：コマは時計屋の前・電器屋の前の番人・坂の上り口 ----
    { id: 'a12_e_upper', room: 'a12h_middle', night: 2, patrol: [[3, 7], [9, 7]], battle: 'a12_n2_upper' },
    // 段階321：外れたチェーンを直すと、坂の上り口に現れる（地図の出来事 ev_chain）
    { id: 'a12_e_alley2', room: 'a12h_middle', night: 2, hidden: true, patrol: [[11, 6], [16, 6]], battle: 'a12_n2_alley2' },
    { id: 'a12_e_guard', room: 'a12h_middle', night: 2, move: 'guard', patrol: [[19, 7]], look: [[0, 1], [0, 1], [-1, 0], [0, 1], [0, 1], [1, 0]], battle: 'a12_n2_guard', scene: 'a12_guard' },
    { id: 'a12_e_alley1', room: 'a12h_store', night: 2, until: 2, move: 'chase', patrol: [[2, 10], [20, 10]], battle: 'a12_n2_alley1' },
    { id: 'a12_e_lane1', room: 'a12h_lane', night: 2, until: 2, patrol: [[2, 14], [19, 14]], battle: 'a12_n2_lane1' },
    { id: 'a12_e_lane2', room: 'a12h_lane', night: 2, until: 2, move: 'chase', patrol: [[4, 9], [15, 9]], battle: 'a12_n2_lane2' },
    // ---- 3晩目：コマは坂の途中・坂の上 2つ ----
    { id: 'a12_e_slope', room: 'a12h_middle', night: 3, patrol: [[3, 12], [9, 12]], battle: 'a12_n3_slope' },
    { id: 'a12_e_slope2', room: 'a12h_hill', night: 3, move: 'chase', patrol: [[6, 9], [17, 9]], battle: 'a12_n3_slope2' },
    // 段階324：コマを持たない砂嵐は、ぬしの近くに置かない（決め所の会話の前に戦闘を強いない。段階99）。中ほどの通りに
    { id: 'a12_e_hill1', room: 'a12h_middle', night: 3, move: 'chase', patrol: [[15, 13], [20, 13]], battle: 'a12_n3_hill1' },
    { id: 'a12_e_hill2', room: 'a12h_hill', night: 3, patrol: [[14, 11], [19, 11]], battle: 'a12_n3_hill2' },
  ],
  // ぬしは坂の上の見晴らし台
  boss: { ...base.boss, room: 'a12h_hill', cell: [11, 8] },
  // 写しの人（今の 1-2 と同じ4人。くれる物は 1-1 と同じ形：弱点・手がかり。2026-12-03：ひと休みの回復はやめた）
  talkers: [
    { id: 'a12_voice_candy', room: 'a12h_gate', cell: [13, 7], until: 1, scene: 'a12_voice_candy', label: '駄菓子屋のおばあちゃん', gift: { kind: 'hint', target: 'm12_ramune', text: '駄菓子屋のおばあちゃん「倉庫の路地の奥に、写真が一枚落ちてたよ」\n（思い出の一枚のありかが地図に出た）' } },
    { id: 'a12_voice_grocer', room: 'a12h_gate', cell: [1, 7], until: 1, scene: 'a12_voice_grocer', label: '八百屋', gift: { kind: 'weak', enemy: 'ramuneNoise', element: 'physical', text: '八百屋「ラムネの砂嵐？ 思いきり叩けば、びんみたいに割れちまうよ」\n（ラムネノイズの弱点：物理 が分かった）' } },
    { id: 'a12_voice_tobacco', room: 'a12h_bath', cell: [16, 10], until: 1, scene: 'a12_voice_tobacco', label: 'たばこ屋', gift: { kind: 'weak', enemy: 'tinNoise', element: 'thunder', text: 'たばこ屋「ブリキのやつは、ビリッとくるのが苦手らしいね」\n（ブリキノイズの弱点：雷 が分かった）' } },
    { id: 'a12_voice_tv', room: 'a12h_middle', cell: [17, 10], night: 2, until: 2, scene: 'a12_voice_tv', label: '電器屋の子ども', gift: { kind: 'weak', enemy: 'phoneNoise', element: 'ice', text: '電器屋の子ども「黒電話のおばけ、冷たくすると鳴りやむんだよ」\n（黒電話ノイズの弱点：氷 が分かった）' } },
    { id: 'a12_voice2_grocer', room: 'a12h_lane', cell: [5, 13], night: 2, until: 2, scene: 'a12_voice2_grocer', label: '八百屋', gift: { kind: 'weak', enemy: 'menkoNoise', element: 'fire', text: '八百屋「めんこの砂嵐は、火にくべりゃ一発さ」\n（めんこノイズの弱点：火 が分かった）' } },
    { id: 'a12_voice2_candy', room: 'a12h_store', cell: [10, 12], night: 2, until: 2, scene: 'a12_voice2_candy', label: '駄菓子屋のおばあちゃん', gift: { kind: 'hint', target: 'm12_carrier', text: '駄菓子屋のおばあちゃん「横丁の奥にも、写真が落ちてたっけねえ」\n（思い出の一枚のありかが地図に出た）' } },
    { id: 'a12_voice2_tobacco', room: 'a12h_middle', cell: [22, 7], night: 2, until: 2, scene: 'a12_voice2_tobacco', label: 'たばこ屋', gift: { kind: 'hint', target: 'p_bikeshop', text: 'たばこ屋「坂の下で、自転車が止まってたよ。チェーンなら、横丁の自転車屋に頼むといい」\n（右上の地図に印が付いた）' } },
    { id: 'a12_voice3_grocer', room: 'a12h_middle', cell: [5, 8], night: 3, scene: 'a12_voice3_grocer', label: '八百屋', gift: { kind: 'hint', target: 'm12_radio', text: '八百屋「電器屋の前に、写真が一枚落ちてたぜ」\n（思い出の一枚のありかが地図に出た）' } },
    { id: 'a12_voice3_candy', room: 'a12h_hill', cell: [18, 10], night: 3, scene: 'a12_voice3_candy', label: '駄菓子屋のおばあちゃん', gift: { kind: 'weak', enemy: 'phoneNoise', element: 'ice', text: '駄菓子屋のおばあちゃん「坂の上の黒電話のおばけは、冷たいのが苦手だよ」\n（黒電話ノイズの弱点：氷 が分かった）' } },
  ],
  // 段階321（docs/milestones/M3_explore_feel.md の 16-18）：仕掛け。2晩目の外れたチェーン（横丁の自転車屋の主人を呼ぶ → 坂の上り口の砂嵐が出る）。
  // 2晩目の番人（電器屋の前）は、見つかる範囲で出し抜く（仕組みは 1-1 と同じ）。1晩目の「清志さんについていく」は follow
  gadgets: [
    { id: 'p_bikeshop', room: 'a12h_lane', night: 2, cell: [1, 8], kind: 'item', mark: '工', label: '自転車屋の主人', done: '自転車屋の主人「チェーンが外れた？ 坂の手前だな。よし、道具を持っていってやる」\n（自転車屋の主人が、坂の上り口へ向かった）' },
    { id: 'p_chain', room: 'a12h_middle', night: 2, cell: [10, 6], kind: 'use', needs: 'p_bikeshop', mark: '輪', label: '止まった自転車', need: '写しの二人の自転車が止まっている。……チェーンが外れているみたいだ', done: '自転車屋の主人が、手早くチェーンをかけ直した！' },
    // 思い出の一枚（4枚＋最後の一枚）。絵とライブラリの一覧は、新しい1-2 を本番にする時に（今の 1-2 で「？？？」が出ないように）
    { id: 'm12_tomato', room: 'a12h_gate', cell: [3, 6], kind: 'photo', mark: '写', label: '思い出の一枚', done: '思い出の一枚（八百屋の前）\n店先に、赤いトマトが山のように積んである。「退院祝いだ、持っていきな！」' },
    { id: 'm12_ramune', room: 'a12h_store', cell: [21, 16], kind: 'photo', mark: '写', label: '思い出の一枚', done: '思い出の一枚（倉庫の前）\n氷の箱の中で、ラムネのびんが冷えている。「富美さんの好きなやつ、とっといたよ」' },
    { id: 'm12_carrier', room: 'a12h_lane', night: 2, cell: [19, 12], kind: 'photo', mark: '写', label: '思い出の一枚', done: '思い出の一枚（横丁）\n自転車の荷台に、座布団がくくりつけてある。……乗る人のために、だれかが用意したらしい' },
    { id: 'm12_radio', room: 'a12h_middle', night: 2, cell: [21, 12], kind: 'photo', mark: '写', label: '思い出の一枚', done: '思い出の一枚（電器屋の前）\nラジオを抱えた男の子が、自転車の二人に手をふっている。「おばちゃん、おかえり！」' },
    { id: 'm12_last', room: 'a12h_hill', night: 3, cell: [16, 6], kind: 'photo', after: ['m12_tomato', 'm12_ramune', 'm12_carrier', 'm12_radio'], mark: '写', label: '最後の一枚', done: '思い出の一枚（最後の一枚）\n夕焼けの坂の上で、自転車をこぐ人が、荷台のほうを振り返っている' },
  ],
  // 段階322（docs/milestones/M3_explore_feel.md の 16-19）：1晩目、写しの清志さんの後ろ姿についていく。
  // 入口の八百屋 → 駄菓子屋 → 下の脇道 → 銭湯の裏 → 倉庫の路地の倉庫の前。店では立ち止まり、部屋の出入口では主人公を待つ。6マスより離れると見失う。
  // 清志さんの二頭身は、後ろ姿と横向き（段階323）
  follow: [
    {
      id: 'f_kiyoshi',
      night: 1,
      until: 1,
      image: 'person.a12t_kiyoshi_back',
      side: 'person.a12t_kiyoshi_side',
      label: '清志さんの写し',
      near: 3,
      lose: 6,
      stepMs: 460,
      lost: '清志さんを見失った……\n最後に立ち寄った店の前に、戻ってみよう',
      stops: [
        // 2026-12-03：晩の始まり（1,10）から3マスだと、始まってすぐ歩き出して見失っていた → 4マス離れた八百屋の前の右寄りで待つ
        { room: 'a12h_gate', cell: [4, 6], shop: true },
        { room: 'a12h_gate', cell: [12, 7], shop: true, pause: 1800 },
        { room: 'a12h_gate', cell: [11, 17] },
        { room: 'a12h_bath', cell: [8, 3] },
        { room: 'a12h_bath', cell: [12, 12], shop: true, pause: 1500 },
        { room: 'a12h_bath', cell: [22, 10] },
        { room: 'a12h_store', cell: [2, 10] },
        { room: 'a12h_store', cell: [12, 12] },
        { room: 'a12h_store', cell: [20, 15] },
      ],
    },
  ],
  events: [
    {
      id: 'ev_follow',
      room: 'a12h_store',
      when: { on: 'solved', flag: 'f_kiyoshi' },
      steps: [
        { do: 'camera', to: [20, 16], ms: 450 },
        { do: 'say', name: 'あかり', text: '清志さん、倉庫の前で……消えちゃった' },
        { do: 'say', name: 'ハルト', text: '冷えたラムネの箱……ここで、何か買っていったのか' },
        { do: 'shake' },
        { do: 'spawn', enemy: 'a12_e_middle' },
        { do: 'say', name: 'ハルト', text: '砂嵐だ。コマを持ってる！' },
      ],
    },
    {
      id: 'ev_chain',
      room: 'a12h_middle',
      when: { on: 'solved', flag: 'p_chain' },
      steps: [
        { do: 'camera', to: [13, 5], ms: 450 },
        { do: 'say', name: 'あかり', text: 'チェーンが直った……あ、自転車が坂のほうへ' },
        { do: 'shake' },
        { do: 'spawn', enemy: 'a12_e_alley2' },
        { do: 'say', name: 'ハルト', text: '待て、坂の前に砂嵐だ！' },
      ],
    },
  ],
  // 途中の会話は今の 1-2 のまま。チェックポイント（休憩所）は、入口の通り（1晩目）・中ほどの時計屋の前の通り（2晩目の始まり）の2つ（3晩目は石段の下の通りから始めるが、休憩所ではない。2026-12-03）。
  // 2026-12-02（開発者：休憩所が隠れて分かりにくい）：店の前のすぐ下は店先の物に光の柱が隠れるので、通りの開けた所に
  triggers: base.triggers.map((t) =>
    t.on === 'checkpoint' ? (t.scene === 'a12_clockshop' ? { ...t, room: 'a12h_middle', cell: [5, 8] } : { ...t, room: 'a12h_gate', cell: [17, 7] }) : t,
  ),
};

/**
 * 段階324（docs/milestones/M3_explore_feel.md の 16-21。2026-12-02 開発者：本番にする）：1-2 の区画を新しい1-2 に差し替える。
 * 物語の流れ・帰す画面・ライブラリ・狩りなど、AREAS.a12 を見る所はすべて新しい1-2 になる（前の 1-2 の部屋の定義は rooms.ts に残す）
 */
(AREAS as Record<string, AreaDef>).a12 = A12_REWORK;

/**
 * 通りを行き交う人（2026-11-30。開発者：道の真ん中が空きすぎ）。1-1 の A11_CROWD と同じ仕組み：通り抜けられる写しの人々で、セピア色で少し透かす。
 * face は絵がもともと向いている側（届いた絵で確かめた：会社帰り・自転車・老夫婦は右、主婦・高校生・親子は左。2026-11-30 開発者：主婦と老夫婦が逆向き → 直した）。walk は行ったり来たりする列の範囲。
 * 歩く人は、電灯・ベンチのない行（7・11・12・13行）を歩かせる
 */
export const A12_CROWD: { room: string; image: string; cell: [number, number]; face: CrowdFace; walk?: [number, number] }[] = [
  { room: 'a12h_gate', image: 'person.a12c_housewife', cell: [1, 7], face: 'left', walk: [1, 9] },
  { room: 'a12h_gate', image: 'person.a12c_schoolgirl', cell: [21, 7], face: 'left', walk: [13, 21] },
  { room: 'a12h_gate', image: 'person.a12c_salaryman', cell: [5, 11], face: 'right', walk: [5, 17] },
  { room: 'a12h_gate', image: 'person.a12c_bikeman', cell: [11, 12], face: 'right', walk: [11, 19] },
  { room: 'a12h_gate', image: 'person.a12c_mother', cell: [8, 13], face: 'left', walk: [1, 8] },
  { room: 'a12h_gate', image: 'person.a12c_elders', cell: [22, 13], face: 'right', walk: [14, 22] },
  // 立ち止まっている人：魚屋の入口で呼び込み、駄菓子屋の前でアイス、灰皿のわきでうちわ、電灯の下で日傘、虫取りの子ども、ヘッドホンの若者
  { room: 'a12h_gate', image: 'person.a12c_icegirl', cell: [10, 7], face: 'front' },
  { room: 'a12h_gate', image: 'person.a12c_headphones', cell: [5, 9], face: 'back' },
  // 段階323：話せる人が専用の絵になったので、仮の絵に使っていた通行人を戻す
  { room: 'a12h_gate', image: 'person.a12c_fishmonger', cell: [6, 6], face: 'front' },
  { room: 'a12h_gate', image: 'person.a12c_uchiwa', cell: [10, 12], face: 'front' },
  { room: 'a12h_gate', image: 'person.a12c_parasol', cell: [20, 8], face: 'front' },
  { room: 'a12h_gate', image: 'person.a12c_bugboys', cell: [22, 10], face: 'back' },
  { room: 'a12h_middle', image: 'person.a12c_parasol', cell: [9, 7], face: 'front' },
  { room: 'a12h_bath', image: 'person.a12c_uchiwa', cell: [12, 11], face: 'front' },
  // 中ほど：入口より少し落ち着いた人の流れ。時計屋の前に日傘のおばあさん、たばこ屋の前にうちわのおじいさん
  { room: 'a12h_middle', image: 'person.a12c_salaryman', cell: [1, 7], face: 'right', walk: [1, 11] },
  { room: 'a12h_middle', image: 'person.a12c_housewife', cell: [22, 10], face: 'left', walk: [12, 22] },
  { room: 'a12h_middle', image: 'person.a12c_schoolgirl', cell: [9, 13], face: 'left', walk: [9, 18] },
  // 段階314：裏の道は静か。銭湯へ向かうおじいさん、横丁に子どもと女の子
  { room: 'a12h_bath', image: 'person.a12c_mother', cell: [20, 10], face: 'left', walk: [3, 20] },
  { room: 'a12h_lane', image: 'person.a12c_icegirl', cell: [9, 8], face: 'front' },
  { room: 'a12h_lane', image: 'person.a12c_bikeman', cell: [3, 12], face: 'right', walk: [3, 11] },
  // 2026-12-02（開発者：部屋によって小物や人にかたよりがある）：商店街の通り（中ほど・横丁）は入口に近いにぎわい、
  // 裏の道（銭湯の裏・倉庫の路地）は少し静かに、坂の上は夕焼けを見にきた数人
  { room: 'a12h_middle', image: 'person.a12c_mother', cell: [9, 14], face: 'left', walk: [2, 9] },
  { room: 'a12h_middle', image: 'person.a12c_elders', cell: [12, 13], face: 'right', walk: [12, 20] },
  { room: 'a12h_middle', image: 'person.a12c_bikeman', cell: [14, 14], face: 'right', walk: [14, 22] },
  { room: 'a12h_middle', image: 'person.a12c_icegirl', cell: [18, 9], face: 'front' },
  { room: 'a12h_middle', image: 'person.a12c_headphones', cell: [1, 11], face: 'back' },
  { room: 'a12h_lane', image: 'person.a12c_elders', cell: [3, 15], face: 'right', walk: [3, 15] },
  { room: 'a12h_lane', image: 'person.a12c_schoolgirl', cell: [16, 10], face: 'left', walk: [5, 16] },
  { room: 'a12h_lane', image: 'person.a12c_parasol', cell: [19, 11], face: 'front' },
  { room: 'a12h_lane', image: 'person.a12c_headphones', cell: [7, 9], face: 'back' },
  { room: 'a12h_bath', image: 'person.a12c_schoolgirl', cell: [20, 9], face: 'left', walk: [2, 20] },
  { room: 'a12h_bath', image: 'person.a12c_bugboys', cell: [6, 17], face: 'back' },
  { room: 'a12h_bath', image: 'person.a12c_icegirl', cell: [19, 12], face: 'front' },
  { room: 'a12h_store', image: 'person.a12c_bikeman', cell: [2, 11], face: 'right', walk: [2, 20] },
  { room: 'a12h_store', image: 'person.a12c_housewife', cell: [20, 9], face: 'left', walk: [5, 20] },
  { room: 'a12h_store', image: 'person.a12c_uchiwa', cell: [16, 15], face: 'front' },
  { room: 'a12h_store', image: 'person.a12c_bugboys', cell: [9, 13], face: 'back' },
  { room: 'a12h_hill', image: 'person.a12c_elders', cell: [8, 6], face: 'right' },
  { room: 'a12h_hill', image: 'person.a12c_icegirl', cell: [15, 6], face: 'front' },
  { room: 'a12h_hill', image: 'person.a12c_headphones', cell: [13, 7], face: 'back' },
];

/**
 * 話せる写しの人の二頭身（2026-12-02。開発者：1-1 で決めた話せる人の見せ方が 1-2 にない）。label から台帳の id。
 * 絵があると、1-1 と同じく、はっきり描いて足元に光の輪、頭上は「…」、画面を切り替えず地図の上で話す。
 * 段階323：専用の二頭身が届いた（talkers_a12_chibi.png）。新しい1-2 の時だけ使う（今の 1-2 は変えない）
 */
export const A12_TALKER_ART: Record<string, string> = {
  駄菓子屋のおばあちゃん: 'person.a12t_candy',
  八百屋: 'person.a12t_grocer',
  たばこ屋: 'person.a12t_tobacco',
  電器屋の子ども: 'person.a12t_tvboy',
};

/**
 * 段階323：新しい1-2 の思い出の一枚の絵（仕掛けの id → 台帳の id）。ライブラリの一覧（MEMORY_PHOTOS）には、新しい1-2 を本番にする時に入れる。
 * それまでは、拾った時の札にだけ出す
 */
export const A12_PHOTO_ART: Record<string, string> = {
  m12_tomato: 'photo.m12_tomato',
  m12_ramune: 'photo.m12_ramune',
  m12_carrier: 'photo.m12_carrier',
  m12_radio: 'photo.m12_radio',
  m12_last: 'photo.m12_last',
};

/**
 * 2026-12-03（M3_explore_feel.md の 17-3。開発者：1-2 は写しなど文字のアイコンのまま）：新しい1-2 の仕掛けの小物の絵（1-1 の A11_PROP_ART と同じ形）。
 * 思い出の一枚は 1-1 と同じ落ちている写真、自転車屋の主人は専用の二頭身、止まった自転車は商店街の自転車3台から荷台の大きい1台を切り出した絵。
 * gone：解いた後は描かない（自転車屋の主人は坂の上り口へ向かう）
 */
export const A12_PROP_ART: Record<string, { off: string; on?: string; w: number; gone?: boolean }> = {
  // 2026-12-03（17-4）：専用の二頭身が届いた（talker_a12_bikeshop.png）。話せる人と同じ背の高さ（1.55マス）になる幅
  p_bikeshop: { off: 'person.a12t_bikeshop', w: 1.1, gone: true },
  p_chain: { off: 'prop.a12_bike', w: 1.2 },
  m12_tomato: { off: 'prop.photo', w: 0.8 },
  m12_ramune: { off: 'prop.photo', w: 0.8 },
  m12_carrier: { off: 'prop.photo', w: 0.8 },
  m12_radio: { off: 'prop.photo', w: 0.8 },
  m12_last: { off: 'prop.photo', w: 0.8 },
};

/** 新しい1-2 で読む絵 */
export const A12_REWORK_IMAGES: string[] = [
  ...new Set([
    ...A12_REWORK.rooms.map((r) => r.image).filter((x): x is string => !!x),
    ...A12_REWORK.rooms.flatMap((r) => (r.parts ?? []).map((p) => `part.${p.part}`)),
    ...A12_DECOR.map((d) => d.image),
    ...A12_CROWD.map((c) => c.image),
    ...(A12_REWORK.follow ?? []).flatMap((f) => [f.image, ...(f.side ? [f.side] : [])]),
    ...Object.values(A12_PHOTO_ART),
    ...Object.values(A12_PROP_ART).flatMap((a) => [a.off, ...(a.on ? [a.on] : [])]),
    ...Object.values(A12_TALKER_ART),
    A11_CHEST_ART.closed,
    A11_CHEST_ART.open,
  ]),
];
