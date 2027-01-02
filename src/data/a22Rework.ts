import type { AreaDef, RoomDef, RoomPart } from '../core/explore';
import { composeLayout } from '../core/explore';
import { AREAS } from './areas';

// 段階336（docs/milestones/M3_explore_feel.md の 19-3）：新しい2-2「最後の文化祭」の6部屋（どれも 24×24）。平成18年の秋、高校の文化祭。
// 2-1 と同じく、地面の絵（map.a22_<部屋>_ground）は平らな地面だけで、校舎・テント・暗幕・ステージなど立つ物はすべて部品。
// 今は6部屋の形と見た目だけ。敵・宝箱・写しの人・仕掛け・晩の区切りは次の段階で置く。デバッグメニューの「新しい2-2」で歩ける

/** 文字の地図を作る：w×h をすべて通れないマスにして、[行, 左の列, 右の列] の範囲を歩けるマスにする。marks は [列, 行, 文字] */
function ground(w: number, h: number, spans: [number, number, number][], marks: [number, number, string][] = []): string[] {
  const rows = Array.from({ length: h }, () => [...'#'.repeat(w)]);
  for (const [r, a, b] of spans) for (let c = a; c <= b; c++) rows[r][c] = '.';
  for (const [c, r, ch] of marks) rows[r][c] = ch;
  return rows.map((r) => r.join(''));
}
/** r0〜r1 行の、a〜b 列 */
const span = (r0: number, r1: number, a: number, b: number): [number, number, number][] => Array.from({ length: r1 - r0 + 1 }, (_, i) => [r0 + i, a, b]);
/** c0〜c1 列・r0〜r1 行を通れないマスにする印（花壇など、地面の絵に描かれた物） */
const block = (c0: number, c1: number, r0: number, r1: number): [number, number, string][] =>
  span(r0, r1, c0, c1).flatMap(([r, a, b]) => Array.from({ length: b - a + 1 }, (_, i): [number, number, string] => [a + i, r, '#']));

/** 学校の塀（金網つき）を from 列から右へ幅5マスずつ並べる（足もとは foot 行、奥行き1） */
function fenceRow(count: number, from: number, foot: number): RoomPart[] {
  return Array.from({ length: count }, (_, i): RoomPart => ({ part: 'a22b_wall', cell: [from + i * 5, foot], w: 5, d: 1, sw: 5.2, ...(i % 2 ? { flip: true } : {}) }));
}

/**
 * 校門の前庭（1晩目の始まり）：下の真ん中の道（9〜14 列）から入り、手作りのアーチ（17〜18 行）をくぐって広場（7〜16 行）へ。
 * 上の左右に校舎（左は昇降口）、真ん中の道（10〜13 列）を上ると中庭。花壇は地面の絵に描かれている（左上の四角・丸い花壇2つ）
 */
const GATE_GROUND = ground(
  24, 24,
  [...span(0, 6, 10, 13), ...span(7, 16, 1, 22), ...span(17, 18, 9, 14), ...span(19, 23, 9, 14)],
  [...block(1, 2, 7, 8), ...block(6, 7, 11, 11), ...block(16, 17, 11, 11), [11, 21, 'S']],
);
export const A22_GATE_PARTS: RoomPart[] = [
  // 上：校舎の表（足もと 6 行）。左は昇降口、右は窓の並ぶ校舎
  { part: 'a22f_entrance', cell: [0, 6], w: 10, d: 2, sw: 10 },
  { part: 'a22f_wing', cell: [14, 6], w: 10, d: 2, sw: 10 },
  // 受付のテントと案内の掲示板（りくのメモ）
  { part: 'a22s_reception', cell: [7, 9], w: 3, sw: 2.6 },
  { part: 'a22s_board', cell: [3, 14], w: 2, sw: 1.6 },
  { part: 'a22k_plant', cell: [21, 7], w: 1, sw: 0.75 },
  // 下：手作りのアーチ（下をくぐれる。奥行き 0 で足もとをふさがず、アーチより上にいると柱の後ろに隠れる）と、左右の塀
  { part: 'a22g_arch', cell: [8, 18], w: 8, d: 0, sw: 8 },
  ...fenceRow(2, -1, 18),
  { part: 'a22b_wall', cell: [15, 18], w: 5, d: 1, sw: 5.2, flip: true },
  { part: 'a22b_wall', cell: [20, 18], w: 4, d: 1, sw: 5.2 },
];

/**
 * 模擬店の中庭：下の道（10〜13 列）から入る広場（5〜18 行）。左右に模擬店のテント4つ、真ん中の芝生に大きな木と丸いベンチ（休憩所の予定）。
 * 左の端（10〜13 行）は校舎の陰の暗い通路で、駐輪場へ。左上の壁ぎわに分電盤（足し算の仕掛けの予定）。上の道（10〜13 列）は渡り廊下へ
 */
const COURT_GROUND = ground(24, 24, [...span(0, 4, 10, 13), ...span(5, 18, 1, 22), ...span(10, 13, 0, 0), ...span(19, 23, 10, 13)]);
export const A22_COURT_PARTS: RoomPart[] = [
  // 上：校舎の裏（足もと 4 行）
  { part: 'a22f_wing', cell: [0, 4], w: 10, d: 2, sw: 10, flip: true },
  { part: 'a22f_wing', cell: [14, 4], w: 10, d: 2, sw: 10 },
  // 模擬店：左上たこ焼き・右上クレープ・左下綿あめ・右下ラジカセ（呼びこみの曲）
  { part: 'a22s_takoyaki', cell: [2, 7], w: 4, d: 2, sw: 3.2 },
  { part: 'a22s_crepe', cell: [18, 7], w: 4, d: 2, sw: 3.2 },
  { part: 'a22s_cotton', cell: [2, 16], w: 4, d: 2, sw: 3.2 },
  { part: 'a22s_radio', cell: [18, 16], w: 4, d: 2, sw: 3.2 },
  // 真ん中：大きな木と丸いベンチ
  { part: 'a22s_tree', cell: [9, 13], w: 6, d: 3, sw: 7.4 },
  // 左上：分電盤と延長コード。暗い通路の入口に投光器（消えている）
  { part: 'a22s_breaker', cell: [1, 5], w: 1, sw: 0.85 },
  { part: 'a22s_light', cell: [1, 9], w: 1, sw: 0.8 },
  { part: 'a22k_signs', cell: [21, 12], w: 1, sw: 1.2 },
  // 下：左右の塀（足もと 19 行）。道（10〜13 列）はあける
  ...fenceRow(2, 0, 19),
  ...fenceRow(2, 14, 19),
];

/**
 * 駐輪場：右（10〜12 行）から入る。屋根の下の自転車の列（6〜7・10〜11・14〜15 行）のすき間を縫って奥（左上）へ。
 * 上は校舎の裏の壁、下は塀。左下の囲い（1〜3 列・18〜20 行）に自販機（陰が寄り道の隅）
 */
const BIKES_GROUND = ground(24, 24, [...span(3, 20, 1, 22), ...span(10, 12, 23, 23)]);
export const A22_BIKES_PARTS: RoomPart[] = [
  // 上：校舎の裏の壁（足もと 2 行）
  ...[-1, 4, 9, 14, 19].map((c, i): RoomPart => ({ part: 'a22b_back', cell: [c, 2], w: 5, d: 1, sw: 5.2, ...(i % 2 ? { flip: true } : {}) })),
  // 自転車の列（地面の絵の白線の所）。真ん中の右は短い列で、右にすき間
  { part: 'a22k_bikes_long', cell: [3, 7], w: 8, d: 2, sw: 7 },
  { part: 'a22k_bikes_long', cell: [13, 7], w: 8, d: 2, sw: 7 },
  { part: 'a22k_bikes_long', cell: [3, 11], w: 8, d: 2, sw: 7 },
  { part: 'a22k_bikes_short', cell: [13, 11], w: 4, d: 2, sw: 3.6 },
  { part: 'a22k_bikes_long', cell: [3, 15], w: 8, d: 2, sw: 7 },
  { part: 'a22k_bikes_long', cell: [13, 15], w: 8, d: 2, sw: 7 },
  // 左下：自販機
  { part: 'a22k_vending', cell: [1, 18], w: 2, sw: 1.6 },
  // 下：塀（足もと 21 行）
  ...fenceRow(5, -1, 21),
];

/**
 * 渡り廊下と音楽室の前：下の道（10〜13 列）から入り、屋根つきの渡り廊下（9〜14 列・7〜19 行）を上る。
 * 上の廊下（4〜6 行）は左が音楽室の前の板の廊下（休憩所の予定）。右の廊下（11〜14 行）は教室へ。上の道（10〜13 列）は体育館へ
 */
const CORRIDOR_GROUND = ground(24, 24, [...span(0, 3, 10, 13), ...span(4, 6, 1, 22), ...span(7, 19, 9, 14), ...span(11, 14, 15, 23), ...span(20, 23, 10, 13)]);
export const A22_CORRIDOR_PARTS: RoomPart[] = [
  // 上：左に音楽室、右に校舎（足もと 3 行）
  { part: 'a22f_music', cell: [0, 3], w: 10, d: 2, sw: 10 },
  { part: 'a22f_wing', cell: [14, 3], w: 10, d: 2, sw: 10, flip: true },
  // 音楽室の前：譜面台とギターケース、ベンチ（休憩所の予定）、靴箱
  { part: 'a22k_stands', cell: [6, 4], w: 2, sw: 1.8 },
  { part: 'a22k_bench', cell: [2, 4], w: 2, sw: 1.8 },
  { part: 'a22k_shoes', cell: [19, 4], w: 2, sw: 1.7 },
  { part: 'a22k_plant', cell: [14, 8], w: 1, sw: 0.75 },
  { part: 'a22k_signs', cell: [9, 18], w: 1, sw: 1.2 },
];

/**
 * 暗幕の壁（横）：c0〜c1 列・row 行。机は人の肩幅より狭い（半マスほど）ので、机6つの長い暗幕の絵を3マスに収めて並べる
 * （段階336b。1マスに机1つだと、壁の高さが人の倍近くになった）。端の1〜2マスは机3つの短い暗幕
 */
function curtainRow(c0: number, c1: number, row: number): RoomPart[] {
  const out: RoomPart[] = [];
  for (let c = c0, i = 0; c <= c1; i++) {
    const left = c1 - c + 1;
    const w = left >= 3 ? 3 : left;
    out.push({ part: w === 3 ? 'a22h_curtain_long' : 'a22h_curtain_short', cell: [c, row], w, d: 1, sw: w === 3 ? 3.1 : w * 0.75 + 0.1, ...(i % 2 ? { flip: true } : {}) });
    c += w;
  }
  return out;
}
/**
 * 暗幕の壁（縦）：col 列・r0〜r1 行。奥へ続く机の天板の帯と、手前の端の暗幕の面だけの絵（scripts/a22_curtain_col.py で、短い暗幕の絵から組み立てた）。
 * 段階336d（開発者：縦に机を並べた所が視点の角度と合わない）：届いた縦向きの絵は机を上へ積み上げた形だったので使わない。幅は机1つ（0.55マス）
 */
const curtainCol = (col: number, r0: number, r1: number): RoomPart[] => {
  const out: RoomPart[] = [];
  for (let r = r0; r <= r1; r += 4) {
    const foot = Math.min(r1, r + 3);
    out.push({ part: `a22h_curtain_col${foot - r + 1}`, cell: [col, foot], w: 1, d: foot - r + 1, sw: 0.55 });
  }
  return out;
};

/**
 * お化け屋敷の教室（中は暗い）：左（11〜13 行）から入る。床は 3〜19 行。机と暗幕の壁で区切った迷路。
 * 暗幕のすき間（5,9）（14,9）（8,5）（16,7）（4,15）（12,18）は、次の段階で「めくると片方があき片方がふさがる」仕掛けにする（今はどれもあいている）。
 * 右上が奥、左下の行き止まり（1〜2 列・18〜19 行）が寄り道の隅
 */
const CLASS_GROUND = ground(24, 24, [...span(3, 19, 1, 22), ...span(11, 13, 0, 0)]);
/** めくれる暗幕のすき間 [列, 行]（段階337 で仕掛けにする） */
export const A22_CURTAIN_GAPS: [number, number][] = [[8, 5], [16, 7], [5, 9], [14, 9], [4, 15], [12, 18]];
export const A22_CLASS_PARTS: RoomPart[] = [
  // 奥（上）の壁：黒板と、暗幕
  ...curtainRow(1, 7, 2),
  { part: 'a22h_blackboard', cell: [8, 2], w: 8, d: 1, sw: 6.4 },
  ...curtainRow(16, 22, 2),
  // 迷路の暗幕の壁（地面の絵の暗い線の所）
  ...curtainCol(8, 3, 4), ...curtainCol(8, 6, 8),
  ...curtainCol(16, 3, 6), ...curtainCol(16, 8, 8),
  ...curtainRow(1, 4, 9), ...curtainRow(6, 13, 9), ...curtainRow(15, 16, 9),
  ...curtainRow(1, 3, 15), ...curtainRow(5, 19, 15),
  ...curtainCol(12, 16, 17), ...curtainCol(12, 19, 19),
  // 横の壁のすき間には、開いた暗幕（歩ける飾り）
  ...A22_CURTAIN_GAPS.filter(([, r]) => r === 9 || r === 15).map(([c, r]): RoomPart => ({ part: 'a22h_curtain_open', cell: [c, r], w: 1, sw: 0.9, walk: true })),
  // 受付の机（入口の上）・おばけ・墓石
  { part: 'a22h_reception', cell: [1, 10], w: 2, sw: 1.7 },
  { part: 'a22h_ghost', cell: [4, 5], w: 1, sw: 0.9 },
  { part: 'a22h_ghost', cell: [19, 12], w: 1, sw: 0.9, flip: true },
  { part: 'a22h_props', cell: [9, 4], w: 2, sw: 1.5 },
  { part: 'a22h_props', cell: [20, 19], w: 2, sw: 1.5, flip: true },
];

/**
 * 体育館（3晩目）：下の道（10〜13 列）から入る床（6〜19 行）。上はステージ（2〜5 行。ドラム・アンプ・スピーカー）。
 * ステージの前にぬし。左右の壁ぎわにパイプいすの列、右下にマット
 */
const GYM_GROUND = ground(24, 24, [...span(6, 19, 1, 22), ...span(20, 23, 10, 13)]);
export const A22_GYM_PARTS: RoomPart[] = [
  // ステージ（足もと 5 行。床より上は通れない）と、その上の楽器
  { part: 'a22g_stage', cell: [1, 5], w: 22, d: 4, sw: 22 },
  // ステージの前の左右にスピーカー（ドラムとアンプは、ステージの絵の上に重ねる飾り A22_DECOR）
  { part: 'a22g_speakers', cell: [1, 7], w: 2, sw: 1.7 },
  { part: 'a22g_speakers', cell: [21, 7], w: 2, sw: 1.7, flip: true },
  // 客席：ステージへ向いたパイプいすの横の列（背もたれが見える。段階336e で頼み直した絵）。左右に4列ずつ、真ん中（7〜16 列）は通路。
  // 6脚の列は幅 3.6 マス（いす1脚が人の肩幅ほど）、後ろの端に3脚の列
  ...[11, 13, 15, 17].flatMap((r): RoomPart[] => [
    { part: 'a22g_row6', cell: [2, r], w: 4, sw: 3.6, ownShadow: true },
    { part: 'a22g_row6', cell: [18, r], w: 4, sw: 3.6, ownShadow: true },
  ]),
  { part: 'a22g_row3', cell: [4, 19], w: 2, sw: 1.8, ownShadow: true },
  { part: 'a22g_row3', cell: [18, 19], w: 2, sw: 1.8, ownShadow: true },
  { part: 'a22g_mats', cell: [21, 9], w: 2, sw: 1.9 },
];

/**
 * ステージの上の楽器（仲間の上に重ねる飾り。x・y は絵の左上のマス、w は絵の幅）。ステージには上がれないので、
 * 部品にするとステージの絵の後ろに隠れてしまう（足もとの行がステージより上のため）
 */
export const A22_DECOR: { room: string; image: string; x: number; y: number; w: number }[] = [
  { room: 'a22h_gym', image: 'part.a22g_drums', x: 10.1, y: 0.8, w: 2.8 },
  { room: 'a22h_gym', image: 'part.a22g_amp', x: 14.6, y: 1.8, w: 1.6 },
];

// 部屋どうしの出入口（幅が違う出入口は、並びの割合で合わせて出る。core の passDoor）
const room22 = (id: string, layout: string[], parts: RoomPart[], image: string, doors: Partial<Record<RoomDef['exits'][number], [number, number]>>): RoomDef => {
  const exits = Object.keys(doors) as RoomDef['exits'];
  return {
    id, layout: composeLayout(layout, parts), exits, era: 'heisei_mid', image, parts, shadows: 'under',
    exitAt: Object.fromEntries(exits.map((k) => [k, doors[k]![0]])), exitWidth: Object.fromEntries(exits.map((k) => [k, doors[k]![1]])),
  };
};
const gate = room22('a22h_gate', GATE_GROUND, A22_GATE_PARTS, 'map.a22_gate_ground', { top: [10, 4] });
const court = room22('a22h_court', COURT_GROUND, A22_COURT_PARTS, 'map.a22_courtyard_ground', { bottom: [10, 4], left: [10, 4], top: [10, 4] });
const bikes = room22('a22h_bikes', BIKES_GROUND, A22_BIKES_PARTS, 'map.a22_bikes_ground', { right: [10, 3] });
const corridor = room22('a22h_corridor', CORRIDOR_GROUND, A22_CORRIDOR_PARTS, 'map.a22_corridor_ground', { bottom: [10, 4], right: [11, 4], top: [10, 4] });
const classroom = room22('a22h_class', CLASS_GROUND, A22_CLASS_PARTS, 'map.a22_classroom_ground', { left: [11, 3] });
const gym = room22('a22h_gym', GYM_GROUND, A22_GYM_PARTS, 'map.a22_gym_ground', { bottom: [10, 4] });

const base = AREAS.a22;

/**
 * 新しい2-2（区画の id は a22 のまま）。今は6部屋の形だけの試しなので、敵・宝箱・写しの人・会話のきっかけ・晩の区切りは置かない（2-1 の段階329 と同じ）
 */
export const A22_REWORK: AreaDef = {
  ...base,
  rooms: [gate, court, bikes, corridor, classroom, gym],
  // 校門の前庭の上に中庭。中庭の左に駐輪場、上に渡り廊下。渡り廊下の右に教室、上に体育館
  links: [
    { a: { room: 'a22h_gate', side: 'top' }, b: { room: 'a22h_court', side: 'bottom' } },
    { a: { room: 'a22h_court', side: 'left' }, b: { room: 'a22h_bikes', side: 'right' } },
    { a: { room: 'a22h_court', side: 'top' }, b: { room: 'a22h_corridor', side: 'bottom' } },
    { a: { room: 'a22h_corridor', side: 'right' }, b: { room: 'a22h_class', side: 'left' } },
    { a: { room: 'a22h_corridor', side: 'top' }, b: { room: 'a22h_gym', side: 'bottom' } },
  ],
  nights: undefined,
  walls: [],
  hunt: undefined,
  chests: [],
  enemies: [],
  talkers: [],
  triggers: [],
  gates: [],
  gadgets: [],
  events: [],
  follow: [],
  // ぬしは体育館のステージの前
  boss: { ...base.boss, room: 'a22h_gym', cell: [11, 7] },
};

/** 新しい2-2 で読む絵 */
export const A22_REWORK_IMAGES: string[] = [
  ...new Set([
    ...A22_REWORK.rooms.map((r) => r.image).filter((x): x is string => !!x),
    ...A22_REWORK.rooms.flatMap((r) => (r.parts ?? []).map((p) => `part.${p.part}`)),
    ...A22_DECOR.map((d) => d.image),
  ]),
];
