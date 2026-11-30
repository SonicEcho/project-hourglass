import type { AreaDef, RoomDef, RoomPart } from '../core/explore';
import { composeLayout } from '../core/explore';
import { AREAS } from './areas';
import type { CrowdFace } from './a11Rework';

// 段階312（docs/milestones/M3_explore_feel.md の 16-9）：新しい1-2「夕暮れの二人乗り」の試し。デバッグメニューの「新しい1-2」で、今の 1-2 の代わりに使う。
// 今は入口と中ほどの部屋だけ（段階313）。商店街は横に走る通りで、上に正面向きの店、手前に背の高い店の裏を並べる（写し docs/sketches/a12_v1/gate_h_backs.png）。
// 敵・宝箱・写しの人・会話のきっかけは、ほかの部屋ができてから置く

/**
 * 手前の建物の足もとの下の行（2026-11-29 開発者：道の真ん中が空きすぎ → 22 から上げて、通りを狭く見せる）。
 * 屋根の上の端は BACK_FOOT + 1 - 7.4 マスほど。屋根の後ろに隠れて歩けるのは、屋根の上の端から2行まで（それより下は建物の中なので通れない）
 */
const BACK_FOOT = 19;
const STREET_END = BACK_FOOT - 5;

/**
 * 入口の地面（map.a12h_gate_ground。開発者が作った屋根のない絵）の歩ける所。
 * 0〜4行は上の店の帯、5〜STREET_END 行は通り（左右の端まで）、その下は手前の建物の帯で、9〜13列だけ下の端へ抜ける脇道
 */
const GATE_GROUND = Array.from({ length: 24 }, (_, r) =>
  r < 5 ? '#'.repeat(24) : r <= STREET_END ? (r === 10 ? '.S' + '.'.repeat(22) : '.'.repeat(24)) : '#'.repeat(9) + '.'.repeat(5) + '#'.repeat(10),
);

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
  { part: 'a12b_mortar', cell: [-2, BACK_FOOT], w: 3, d: 3, sw: 3.68 },
  { part: 'a12b_tin', cell: [1, BACK_FOOT], w: 4, d: 3, sw: 4.53 },
  { part: 'a12b_wood', cell: [5, BACK_FOOT], w: 4, d: 3, sw: 4.46 },
  { part: 'a12b_stairs', cell: [14, BACK_FOOT], w: 3, d: 3, sw: 3.68 },
  { part: 'a12b_balcony', cell: [17, BACK_FOOT], w: 4, d: 3, sw: 3.75 },
  { part: 'a12b_persimmon', cell: [20, BACK_FOOT], w: 4, d: 3, sw: 4.82 },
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
];

/**
 * 段階313（docs/milestones/M3_explore_feel.md の 16-10）：商店街の中ほど。地面は入口の地面に、坂の上への石段（11〜16列）だけを貼った絵（map.a12h_middle_ground）。
 * 歩ける所は入口と同じで、上の店の帯の石段（12〜15列）だけ上の端まで上れる（坂の上の部屋ができたら、上の出入口にする。3晩目まで柵で閉じる）
 */
const MIDDLE_GROUND = Array.from({ length: 24 }, (_, r) =>
  r < 5 ? '#'.repeat(12) + '.'.repeat(4) + '#'.repeat(8) : r <= STREET_END ? '.'.repeat(24) : '#'.repeat(9) + '.'.repeat(5) + '#'.repeat(10),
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
  // 手前：入口と同じ店の裏6軒を、並びを変えて左右を返す
  { part: 'a12b_stairs', cell: [-2, BACK_FOOT], w: 3, d: 3, sw: 3.68, flip: true },
  { part: 'a12b_persimmon', cell: [1, BACK_FOOT], w: 4, d: 3, sw: 4.82, flip: true },
  { part: 'a12b_tin', cell: [5, BACK_FOOT], w: 4, d: 3, sw: 4.53, flip: true },
  { part: 'a12b_mortar', cell: [14, BACK_FOOT], w: 3, d: 3, sw: 3.68, flip: true },
  { part: 'a12b_wood', cell: [17, BACK_FOOT], w: 4, d: 3, sw: 4.46, flip: true },
  { part: 'a12b_balcony', cell: [20, BACK_FOOT], w: 4, d: 3, sw: 3.75, flip: true },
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
];

// 段階313：入口の右と中ほどの左を、通りの幅いっぱい（6〜14行）でつなぐ。ほかの端（入口の左・中ほどの右・下の脇道・石段の上）は、つなぐ部屋ができるまで出入口にしない
const STREET_DOOR = { at: 6, width: STREET_END - 6 + 1 };
const gate: RoomDef = {
  id: 'a12h_gate', layout: composeLayout(GATE_GROUND, A12_GATE_PARTS), exits: ['right'], exitAt: { right: STREET_DOOR.at }, exitWidth: { right: STREET_DOOR.width },
  era: 'showa_late', image: 'map.a12h_gate_ground', parts: A12_GATE_PARTS,
};
const middle: RoomDef = {
  id: 'a12h_middle', layout: composeLayout(MIDDLE_GROUND, A12_MIDDLE_PARTS), exits: ['left'], exitAt: { left: STREET_DOOR.at }, exitWidth: { left: STREET_DOOR.width },
  era: 'showa_late', image: 'map.a12h_middle_ground', parts: A12_MIDDLE_PARTS,
};

const base = AREAS.a12;

/**
 * 新しい1-2（区画の id は a12 のまま）。今は入口と中ほどの2部屋だけの試しなので、敵・宝箱・写しの人・会話のきっかけ・晩の区切りは置かない。
 */
export const A12_REWORK: AreaDef = {
  ...base,
  rooms: [gate, middle],
  links: [{ a: { room: 'a12h_gate', side: 'right' }, b: { room: 'a12h_middle', side: 'left' } }],
  nights: undefined,
  walls: [],
  hunt: undefined,
  chests: [],
  enemies: [],
  talkers: [],
  triggers: [],
  // ぬしは仮に、中ほどの石段の上（坂の上の部屋ができたら、そこへ移す）
  boss: { ...base.boss, room: 'a12h_middle', cell: [13, 1] },
};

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
  { room: 'a12h_gate', image: 'person.a12c_fishmonger', cell: [6, 6], face: 'front' },
  { room: 'a12h_gate', image: 'person.a12c_icegirl', cell: [10, 7], face: 'front' },
  { room: 'a12h_gate', image: 'person.a12c_uchiwa', cell: [10, 12], face: 'front' },
  { room: 'a12h_gate', image: 'person.a12c_parasol', cell: [17, 8], face: 'front' },
  { room: 'a12h_gate', image: 'person.a12c_bugboys', cell: [22, 10], face: 'back' },
  { room: 'a12h_gate', image: 'person.a12c_headphones', cell: [5, 9], face: 'back' },
  // 中ほど：入口より少し落ち着いた人の流れ。時計屋の前に日傘のおばあさん、たばこ屋の前にうちわのおじいさん
  { room: 'a12h_middle', image: 'person.a12c_salaryman', cell: [1, 7], face: 'right', walk: [1, 11] },
  { room: 'a12h_middle', image: 'person.a12c_housewife', cell: [22, 10], face: 'left', walk: [12, 22] },
  { room: 'a12h_middle', image: 'person.a12c_schoolgirl', cell: [9, 13], face: 'left', walk: [9, 18] },
  { room: 'a12h_middle', image: 'person.a12c_parasol', cell: [7, 6], face: 'front' },
  { room: 'a12h_middle', image: 'person.a12c_uchiwa', cell: [22, 6], face: 'front' },
  { room: 'a12h_middle', image: 'person.a12c_bugboys', cell: [13, 6], face: 'back' },
];

/** 新しい1-2 で読む絵 */
export const A12_REWORK_IMAGES: string[] = [
  ...new Set([
    ...A12_REWORK.rooms.map((r) => r.image).filter((x): x is string => !!x),
    ...A12_REWORK.rooms.flatMap((r) => (r.parts ?? []).map((p) => `part.${p.part}`)),
    ...A12_DECOR.map((d) => d.image),
    ...A12_CROWD.map((c) => c.image),
  ]),
];
