import type { AreaDef, RoomDef, RoomPart } from '../core/explore';
import { composeLayout } from '../core/explore';
import { type CrowdFace } from './a11Rework';
import { AREAS } from './areas';
import { box } from './rooms';
import { ITEMS } from './weapons';

// 段階329（docs/milestones/M3_explore_feel.md の 18-3）：新しい2-1「親方の背中」の6部屋（どれも 24×24）。昭和44年の冬、雪の町工場の路地。
// 1-2 で落ち着いた形（16-8）と同じく、地面の絵（map.a21_<部屋>_ground）は平らな地面だけで、建物・塀・機械・小物はすべて部品。
// 段階330 で晩の区切り・敵・宝箱・写しの人・休憩所、段階331 で仕掛け2つ（ボイラーの焚き口・ドラム缶）を置いた。段階333 で本番にした（AREAS.a21 を差し替える）

/** 文字の地図を作る：w×h をすべて通れないマスにして、[行, 左の列, 右の列] の範囲を歩けるマスにする */
function ground(w: number, h: number, spans: [number, number, number][], marks: [number, number, string][] = []): string[] {
  const rows = Array.from({ length: h }, () => [...'#'.repeat(w)]);
  for (const [r, a, b] of spans) for (let c = a; c <= b; c++) rows[r][c] = '.';
  for (const [c, r, ch] of marks) rows[r][c] = ch;
  return rows.map((r) => r.join(''));
}
/** r0〜r1 行の、a〜b 列 */
const span = (r0: number, r1: number, a: number, b: number): [number, number, number][] => Array.from({ length: r1 - r0 + 1 }, (_, i) => [r0 + i, a, b]);

/**
 * 部品の絵の横縦の比（高さ÷幅）。届いた絵から測った（切り出した絵の大きさ）。足もとの幅を決める時に、絵の高さが何マスになるかの目安
 * 手前の家の裏は、幅5マスで描くと高さ4〜5.6マス。屋根が通りの下の2行ほどにかかる
 */
const BACK_W = 5.2;
/** 手前の家の裏・塀を、from 列から右へ幅5マスずつ並べる（足もとの下の行は foot、奥行き3）。名前の前に ~ を付けると左右を返す */
function backsRow(names: string[], from: number, foot: number): RoomPart[] {
  return names.map((n, i) => {
    const flip = n.startsWith('~');
    return { part: flip ? n.slice(1) : n, cell: [from + i * 5, foot], w: 5, d: 3, sw: BACK_W, ...(flip ? { flip: true } : {}) };
  });
}

/**
 * 塀（ブロック塀・トタン塀）の絵は、幅の 88.5%（左右に 5.5% ずつ余白）が壁。幅5マスの足もとに、壁が5.2マスになる幅で描き、
 * となりの塀と少し重ねて、つなぎ目にすき間ができないようにする（2026-12-06 開発者：塀がつながっていない）。どの塀も幅5で、高さをそろえる
 */
const WALL_SW = 5.2 / 0.885;
function wall(part: 'a21b_blockwall' | 'a21b_tinfence', c: number, foot: number, d = 1, flip = false): RoomPart {
  return { part, cell: [c, foot], w: 5, d, sw: WALL_SW, ...(flip ? { flip: true } : {}) };
}

/**
 * 路地の入口（1晩目の始まり）：左から入る横の路地。通りは 8〜17 行（16・17 行は手前の家の屋根の後ろ）。
 * 上はコンクリートの帯（3〜7 行）に正面を向いた店、右寄りの 15〜17 列だけ上の端へ抜ける（銭湯の前へ）。
 * 届いた絵（map.a21_alley_ground）にマス目を重ねて測った
 */
const ALLEY_GROUND = ground(24, 24, [...span(0, 7, 15, 17), ...span(8, 17, 0, 23)], [[1, 11, 'S']]);
export const A21_ALLEY_PARTS: RoomPart[] = [
  // 上：正面を向いた店（足もとは 6〜7 行）。左から八百屋・煙草屋（ラジオ）・町工場。抜け道の右にのこぎり屋根の町工場
  { part: 'a21f_yaoya', cell: [0, 7], w: 5, d: 2, sw: 5.2 },
  { part: 'a21f_tobacco', cell: [5, 7], w: 3, d: 2, sw: 3.2 },
  { part: 'a21f_works', cell: [9, 7], w: 5, d: 2, sw: 5.4 },
  { part: 'a21f_sawtooth', cell: [18, 7], w: 6, d: 2, sw: 6 },
  // 手前：家の裏（足もと 20 行）。屋根が通りの下の方（16・17 行）にかかる
  ...backsRow(['a21b_wood', 'a21b_row', 'a21b_tin', '~a21b_works', '~a21b_row'], -1, 20),
  // 通りの小物：店先に電柱・煙草屋の前のラジオと赤いポスト・町工場の前の自転車。右の端は雪の山と荷車でふさがっている
  { part: 'a21p_pole', cell: [4, 8], w: 1, sw: 3 },
  { part: 'a21p_radio', cell: [6, 8], w: 1, sw: 1 },
  { part: 'a21p_mailbox', cell: [8, 8], w: 1, sw: 0.9 },
  { part: 'a21p_bicycle', cell: [12, 8], w: 2, sw: 2.2 },
  { part: 'a21p_bucket', cell: [19, 8], w: 1, sw: 0.9 },
  { part: 'a21p_snowman', cell: [3, 14], w: 1, sw: 1 },
  { part: 'a21p_snowpile', cell: [21, 10], w: 2, sw: 2.6 },
  { part: 'a21p_crates', cell: [22, 12], w: 1, sw: 1.1 },
  { part: 'a21p_cart', cell: [21, 15], w: 2, sw: 2.4 },
];

/**
 * 銭湯の前：雪の広場（9〜15 行）が左右の端へ抜ける（左は資材置き場、右は銭湯の裏）。上の真ん中の道（10〜13 列）は工場の門へ。
 * 下の右寄り（15〜17 列）の抜け道は路地の入口へ。上の左に銭湯、右に町工場2軒。手前は家の裏（屋根が 16〜18 行にかかる）
 */
/** 休憩所（段階330）：銭湯の前の長いすのわき（1晩目の帰り口・2晩目の始まり）と、工場の門の内側の中庭（3晩目の始まり） */
export const A21_REST_SENTO: [number, number] = [6, 11];
export const A21_REST_GATE: [number, number] = [17, 8];
const SENTO_GROUND = ground(24, 24, [...span(0, 8, 10, 13), ...span(9, 18, 0, 23), ...span(19, 23, 15, 17)], [[...A21_REST_SENTO, 'P']]);
export const A21_SENTO_PARTS: RoomPart[] = [
  { part: 'a21f_sento', cell: [1, 8], w: 8, d: 2, sw: 8.6 },
  { part: 'a21f_works', cell: [14, 8], w: 5, d: 2, sw: 5.2, flip: true },
  { part: 'a21f_sawtooth', cell: [19, 8], w: 5, d: 2, sw: 5.2, flip: true },
  // 銭湯の前の長いす（休憩所の予定）
  { part: 'a21y_bench', cell: [4, 10], w: 2, sw: 2.2 },
  { part: 'a21p_pole', cell: [9, 9], w: 1, sw: 3 },
  { part: 'a21p_bucket', cell: [14, 9], w: 1, sw: 0.9 },
  { part: 'a21p_snowman', cell: [20, 9], w: 1, sw: 1 },
  { part: 'a21p_snowpile', cell: [0, 16], w: 2, sw: 2.4 },
  { part: 'a21p_bicycle', cell: [19, 15], w: 2, sw: 2.2, flip: true },
  // 手前：家の裏（足もと 21 行）。抜け道（15〜17 列）はあける
  ...backsRow(['~a21b_tin', 'a21b_wood', '~a21b_row'], -1, 21),
  ...backsRow(['a21b_works'], 18, 21),
];

/**
 * 銭湯の裏：左から入る裏の道（8〜15 行）。上は黒い土の帯にボイラー小屋（焚き口3つ）と煙突と薪。
 * 14〜15 列の凍った水たまりの向こうは、右下へ曲がる行き止まり（19〜21 列）。左下の隅（0〜3 列）は寄り道の隅。
 * 段階331：凍った水たまり（7〜14 行）は、ボイラーに火が入るまで通れない（扉 a21_g_ice）。水たまりの下（15〜17 行）は雪の山でふさぎ、回り込めないようにした
 */
const BATH_GROUND = ground(24, 24, [...span(8, 15, 0, 23), ...span(16, 17, 0, 17), ...span(16, 20, 19, 21), ...span(18, 20, 0, 3)]);
export const A21_BATH_PARTS: RoomPart[] = [
  { part: 'a21y_boiler', cell: [4, 7], w: 6, d: 2, sw: 6.5 },
  { part: 'a21y_chimney', cell: [11, 7], w: 1, sw: 1.9 },
  { part: 'a21y_firewood', cell: [1, 7], w: 2, sw: 2.4 },
  // 煙突と家の間は、1行奥にブロック塀（煙突と家の後ろに隠れる）
  wall('a21b_blockwall', 11, 6),
  // 右の上：家の裏（裏の道に裏口を向ける）
  ...backsRow(['a21b_tin', '~a21b_wood'], 15, 7),
  // 左下の隅の手前に薪の山（隅は誘導なしの寄り道）。下の帯は長屋の裏と塀
  { part: 'a21y_firewood', cell: [2, 17], w: 2, sw: 2.4, flip: true },
  ...backsRow(['a21b_row'], 4, 20),
  wall('a21b_tinfence', 9, 20, 3),
  wall('a21b_blockwall', 14, 20, 3),
  { part: 'a21p_bucket', cell: [13, 8], w: 1, sw: 0.9 },
  { part: 'a21p_crates', cell: [22, 8], w: 1, sw: 1.1 },
  // 段階331：凍った水たまりの下を回り込めないよう、雪の山を2つ重ねる
  { part: 'a21p_snowpile', cell: [14, 17], w: 2, d: 2, sw: 2.6 },
  { part: 'a21p_snowpile', cell: [14, 15], w: 2, sw: 2.2, flip: true },
  { part: 'a21p_snowpile', cell: [16, 15], w: 2, sw: 2.2 },
];

/**
 * 雪の資材置き場：右から入る（9〜13 行）。鉄の棒の山6つの間を道が縫う。
 * 上は資材小屋の裏とトタン塀、下はブロック塀。左下（0〜1 列・17〜19 行）は寄り道の隅。
 * 段階331：上の鉄の山の列（6〜7 行）の奥は、塀ぞいの細い道（4〜5 行。コマの砂嵐と四角い穴）。山の列の左右の端は雪の山と鉄板でふさぎ、
 * 入れるのは真ん中の1マスの間（9 列）だけ。そこを雪に埋もれたドラム缶がふさぐ（下から押すと、転がって奥の塀に止まる）
 */
const YARD_GROUND = ground(24, 24, span(4, 19, 0, 23));
export const A21_YARD_PARTS: RoomPart[] = [
  { part: 'a21y_shed', cell: [1, 3], w: 6, d: 2, sw: 6.4 },
  ...[7, 12, 17, 22].map((c, i) => wall('a21b_tinfence', c, 3, 2, i % 2 === 1)),
  // 鉄の棒の山（届いた絵の暗い地面の所）
  { part: 'a21y_steel_long', cell: [2, 7], w: 7, d: 2, sw: 7 },
  { part: 'a21p_snowpile', cell: [0, 7], w: 2, d: 2, sw: 2.4 },
  { part: 'a21y_steel_plates', cell: [17, 7], w: 5, d: 2, sw: 5.2, flip: true },
  { part: 'a21p_snowpile', cell: [22, 7], w: 2, d: 2, sw: 2.4, flip: true },
  { part: 'a21y_steel_long', cell: [10, 7], w: 7, d: 2, sw: 7, flip: true },
  { part: 'a21y_steel_plates', cell: [0, 12], w: 6, d: 2, sw: 6 },
  { part: 'a21y_steel_long', cell: [11, 12], w: 7, d: 2, sw: 7.4 },
  { part: 'a21y_steel_plates', cell: [2, 17], w: 5, d: 2, sw: 5.6, flip: true },
  { part: 'a21y_steel_long', cell: [11, 17], w: 7, d: 2, sw: 7.2, flip: true },
  // 置きっぱなしのドラム缶（飾り。押すのは上の山の間の物）
  { part: 'a21y_drums', cell: [8, 10], w: 2, sw: 2 },
  { part: 'a21p_snowpile', cell: [20, 5], w: 2, sw: 2.4 },
  { part: 'a21p_cart', cell: [20, 17], w: 2, sw: 2.4, flip: true },
  // 下：ブロック塀
  ...[-1, 4, 9, 14, 19].map((c, i) => wall('a21b_blockwall', c, 21, 1, i % 2 === 1)),
];

/**
 * 工場の門：届いた地面の絵は 16×16 の通り道として頼んだが、16 行では画面の下があいてしまうので、24×24 の部屋に1.5倍に広げて使う
 * （道は 8〜15 列の8マス幅）。下から上へ抜ける雪の道。真ん中（11〜12 行）に門、その上は中庭（4〜10 行）、上の端は工場の正面（入口から工場の中へ）。
 * 門は柵を片側へ引いてあり、通れるのは右の 13〜14 列。門の柱の外は塀でふさがる
 */
const GATE_GROUND = ground(24, 24, [...span(0, 3, 11, 13), ...span(4, 10, 1, 22), ...span(11, 12, 13, 14), ...span(13, 20, 1, 22), ...span(21, 23, 8, 15)], [[...A21_REST_GATE, 'P']]);
export const A21_GATE_PARTS: RoomPart[] = [
  // 上の端：工場の正面（塀と鉄の門つき）。門（11〜13 列）は工場の中への入口。奥行き 0 で足もとをふさがず、入ると建物の陰に隠れる。
  // walk の部品はいつも仲間の下に描くので、建物の上を歩いて見えてしまう。後ろにいる時に透かすと建物を突き抜けて見える（2026-12-06 開発者）ので、door で透かさない。
  // 入口から上の端までは3行（0〜2 行）
  { part: 'a21f_factory', cell: [9, 3], w: 6, d: 0, sw: 6.6, door: true },
  ...[-1, 4, 15, 20].map((c) => wall('a21b_blockwall', c, 3, 1, c > 10)),
  // 真ん中：工場の門（れんがの門柱と、片側へ引いた鉄の柵）。通れるのは柵の右の開いた所（13〜14 列）。奥行き 0 で、門より上にいると柱の後ろに隠れる。左右は塀
  { part: 'a21y_gate', cell: [7, 12], w: 10, d: 0, sw: 10 },
  wall('a21b_blockwall', -3, 12, 2),
  wall('a21b_blockwall', 2, 12, 2, true),
  wall('a21b_blockwall', 17, 12, 2),
  wall('a21b_blockwall', 22, 12, 2, true),
  // 下：家の裏（足もと 23 行）。道（8〜15 列）はあける
  ...backsRow(['a21b_row', '~a21b_wood'], -2, 23),
  ...backsRow(['a21b_tin', '~a21b_row'], 16, 23),
  { part: 'a21p_pine', cell: [3, 7], w: 1, sw: 1.3 },
  { part: 'a21p_pine', cell: [20, 7], w: 1, sw: 1.3, flip: true },
  { part: 'a21y_drums', cell: [18, 16], w: 2, sw: 2 },
  { part: 'a21p_snowpile', cell: [2, 17], w: 2, sw: 2.4 },
];

/**
 * 工場の中（夜だけ）：板の床（3〜17 行）。奥（上）は板壁、その前に大きな旋盤（ぬしの機械）。左右に機械と作業台。
 * 下の真ん中の通路（10〜13 列）から工場の門へ
 */
const FACTORY_GROUND = ground(24, 24, [...span(3, 17, 0, 23), ...span(18, 23, 10, 13)]);
export const A21_FACTORY_PARTS: RoomPart[] = [
  { part: 'a21k_wall', cell: [0, 2], w: 8, d: 3, sw: 8 },
  { part: 'a21k_wall', cell: [8, 2], w: 8, d: 3, sw: 8, flip: true },
  { part: 'a21k_wall', cell: [16, 2], w: 8, d: 3, sw: 8 },
  { part: 'a21k_biglathe', cell: [9, 4], w: 6, d: 2, sw: 6.4 },
  // 左の列：旋盤・旋盤・棚。内側に作業台
  { part: 'a21k_lathe', cell: [2, 7], w: 3, d: 2, sw: 3.4 },
  { part: 'a21k_lathe', cell: [2, 11], w: 3, d: 2, sw: 3.4, flip: true },
  { part: 'a21k_shelf', cell: [2, 15], w: 3, d: 2, sw: 3.4 },
  { part: 'a21k_bench', cell: [7, 7], w: 2, d: 2, sw: 2.2 },
  { part: 'a21k_bench', cell: [7, 11], w: 2, d: 2, sw: 2.2 },
  // 右の列：旋盤・旋盤・ボール盤とくず入れ。内側に作業台
  { part: 'a21k_lathe', cell: [19, 7], w: 3, d: 2, sw: 3.6, flip: true },
  { part: 'a21k_lathe', cell: [19, 11], w: 3, d: 2, sw: 3.6 },
  { part: 'a21k_drill', cell: [20, 15], w: 2, d: 2, sw: 1.9 },
  { part: 'a21k_bin', cell: [22, 15], w: 1, sw: 0.9 },
  { part: 'a21k_bench', cell: [15, 7], w: 2, d: 2, sw: 2.2, flip: true },
  { part: 'a21k_bench', cell: [15, 11], w: 2, d: 2, sw: 2.2, flip: true },
  // 真ん中の通路のわきに、だるまストーブ
  { part: 'a21k_stove', cell: [9, 14], w: 1, sw: 1.1 },
];

/** 頭の上の飾り（仲間の上に重ねる。x・y は絵の左上のマス、w は絵の幅）：工場の中の裸電球 */
export const A21_DECOR: { room: string; image: string; x: number; y: number; w: number }[] = [
  { room: 'a21h_factory', image: 'part.a21k_bulb', x: 3.1, y: 3.6, w: 0.8 },
  { room: 'a21h_factory', image: 'part.a21k_bulb', x: 11.6, y: 5.6, w: 0.8 },
  { room: 'a21h_factory', image: 'part.a21k_bulb', x: 20.1, y: 3.6, w: 0.8 },
  { room: 'a21h_factory', image: 'part.a21k_bulb', x: 7.1, y: 12.6, w: 0.8 },
  { room: 'a21h_factory', image: 'part.a21k_bulb', x: 16.1, y: 12.6, w: 0.8 },
];

// 部屋どうしの出入口（幅が違う出入口は、並びの割合で合わせて出る。core の passDoor）
const room21 = (id: string, layout: string[], parts: RoomPart[], image: string, doors: Partial<Record<RoomDef['exits'][number], [number, number]>>): RoomDef => {
  const exits = Object.keys(doors) as RoomDef['exits'];
  return {
    id, layout: composeLayout(layout, parts), exits, era: 'showa_mid', image, parts, shadows: true,
    exitAt: Object.fromEntries(exits.map((k) => [k, doors[k]![0]])), exitWidth: Object.fromEntries(exits.map((k) => [k, doors[k]![1]])),
  };
};
const alley = room21('a21h_alley', ALLEY_GROUND, A21_ALLEY_PARTS, 'map.a21_alley_ground', { top: [15, 3] });
const sento = room21('a21h_sento', SENTO_GROUND, A21_SENTO_PARTS, 'map.a21_sento_ground', {
  bottom: [15, 3], left: [10, 5], right: [10, 5], top: [10, 4],
});
const bath = room21('a21h_bath', BATH_GROUND, A21_BATH_PARTS, 'map.a21_bath_ground', { left: [10, 5] });
const yard = room21('a21h_yard', YARD_GROUND, A21_YARD_PARTS, 'map.a21_yard_ground', { right: [9, 5] });
const gate = room21('a21h_gate', GATE_GROUND, A21_GATE_PARTS, 'map.a21_gate_ground', { bottom: [8, 8], top: [11, 3] });
const factory = room21('a21h_factory', FACTORY_GROUND, A21_FACTORY_PARTS, 'map.a21_factory_ground', { bottom: [10, 4] });

const base = AREAS.a21;

/**
 * 新しい2-1（区画の id は a21 のまま）。段階333 で本番にした（下で AREAS.a21 を差し替える）
 */
export const A21_REWORK: AreaDef = {
  ...base,
  rooms: [alley, sento, bath, yard, gate, factory],
  // 路地の入口の上に銭湯の前。その左に資材置き場、右に銭湯の裏、上に工場の門、その上に工場の中
  links: [
    { a: { room: 'a21h_alley', side: 'top' }, b: { room: 'a21h_sento', side: 'bottom' } },
    { a: { room: 'a21h_sento', side: 'left' }, b: { room: 'a21h_yard', side: 'right' } },
    { a: { room: 'a21h_sento', side: 'right' }, b: { room: 'a21h_bath', side: 'left' } },
    { a: { room: 'a21h_sento', side: 'top' }, b: { room: 'a21h_gate', side: 'bottom' } },
    { a: { room: 'a21h_gate', side: 'top' }, b: { room: 'a21h_factory', side: 'bottom' } },
  ],
  // 段階330（docs/milestones/M3_explore_feel.md の 18-4）：晩の区切り。戦闘・コマの数（3・3・3＋ぬし）・途中の会話は今の 2-1 のまま、置き場所だけ新しい部屋へ。
  // 1晩目：路地の入口・銭湯の前・銭湯の裏。2晩目：銭湯の前から資材置き場・工場の門。3晩目：工場の門の内側から工場の中
  nights: [
    { koma: 3, goal: '若い勇夫の朝を追う', exit: { room: 'a21h_sento', cell: A21_REST_SENTO } },
    { koma: 6, goal: '欠けた歯車のわけを知る', start: { room: 'a21h_sento', cell: A21_REST_SENTO } },
    { goal: '「いい仕事だ」を取り戻す', start: { room: 'a21h_gate', cell: A21_REST_GATE } },
  ],
  // ノイズの壁：銭湯の前の左（資材置き場へ）と上の道（工場の門へ）は2晩目から。工場の門の上の入口（工場の中へ）は3晩目から
  walls: [
    // 左の端の雪の山（0〜1 列・16 行）はもともと通れないので、その上と下
    { id: 'a21_wall_yard', room: 'a21h_sento', cells: [...box(0, 0, 9, 15), ...box(0, 0, 17, 18)], opens: 2 },
    { id: 'a21_wall_gate', room: 'a21h_sento', cells: box(10, 13, 0, 1), opens: 2 },
    { id: 'a21_wall_factory', room: 'a21h_gate', cells: box(11, 13, 2, 3), opens: 3 },
  ],
  // 宝箱（誘導なしの隠し場所）：銭湯の裏の薪の山の奥の隅・資材置き場の鉄の棒の陰の隅・銭湯の前の左下（家の屋根の陰）
  chests: [
    { id: 'a21_chest_bath', room: 'a21h_bath', cell: [0, 19], items: [ITEMS.brassBolt.id], gears: ['armorPierce'], chainSnaps: ['c17_bigShot'] },
    { id: 'a21_chest_left', room: 'a21h_yard', cell: [0, 18], night: 2, items: [ITEMS.rustyScrew.id], gears: ['thunderBoost'], chainSnaps: ['c17_burst'] },
    { id: 'a21_chest_right', room: 'a21h_sento', cell: [1, 18], night: 2, items: [], gears: ['firstAid'], chainSnaps: ['c17_split'] },
  ],
  // 狩り（段階43）：採取の場所は、1回目の宝箱の所と、煙草屋のラジオの前
  hunt: {
    gathers: [
      { id: 'a21_gather_left', room: 'a21h_yard', cell: [0, 18], items: [ITEMS.rustyScrew.id, ITEMS.tubeGlass.id], gears: ['comboBoost'] },
      { id: 'a21_gather_right', room: 'a21h_sento', cell: [1, 18], items: [ITEMS.abacusBead.id, ITEMS.wornGear.id] },
      { id: 'a21_gather_radio', room: 'a21h_alley', cell: [7, 9], items: [ITEMS.tubeGlass.id] },
      { id: 'a21_gather_bath', room: 'a21h_bath', cell: [0, 19], items: [ITEMS.rustyScrew.id, ITEMS.filament.id] },
    ],
  },
  // コマを持たない砂嵐は、その晩だけ（段階287。until）
  enemies: [
    // ---- 1晩目：コマは路地の通り・銭湯の前の広場・銭湯の裏の奥（凍った水たまりの向こう。ボイラーの仕掛けの先） ----
    { id: 'a21_e_gate', room: 'a21h_alley', patrol: [[6, 12], [13, 12]], battle: 'a21_n1_gate' },
    { id: 'a21_e_lower', room: 'a21h_alley', until: 1, patrol: [[12, 15], [19, 15]], battle: 'a21_n1_lower' },
    { id: 'a21_e_road', room: 'a21h_sento', patrol: [[8, 13], [14, 13]], battle: 'a21_n1_road' },
    { id: 'a21_e_plaza', room: 'a21h_bath', patrol: [[20, 16], [20, 19]], battle: 'a21_n1_plaza' },
    { id: 'a21_e_bath1', room: 'a21h_bath', until: 1, patrol: [[3, 10], [11, 10]], battle: 'a21_n1_bath1' },
    // 銭湯の裏の道：近づくと追ってくる（寄り道。コマなし）
    { id: 'a21_e_alley', room: 'a21h_bath', until: 1, move: 'chase', patrol: [[6, 14], [12, 14]], battle: 'a21_alley' },
    // ---- 2晩目：コマは資材置き場の奥・工場の門の左・門の番人 ----
    // 段階331：ドラム缶の奥の、塀ぞいの細い道
    { id: 'a21_e_yard1', room: 'a21h_yard', night: 2, patrol: [[12, 4], [18, 4]], battle: 'a21_n2_yard1' },
    // 資材置き場の逃げる敵（寄り道。コマなし、レアの素材）
    { id: 'a21_e_runner', room: 'a21h_yard', night: 2, until: 2, move: 'flee', patrol: [[15, 14]], battle: 'a21_runner' },
    { id: 'a21_e_yard2', room: 'a21h_yard', night: 2, until: 2, move: 'chase', patrol: [[4, 19], [12, 19]], battle: 'a21_n2_yard2' },
    { id: 'a21_e_left', room: 'a21h_gate', night: 2, patrol: [[2, 15], [6, 15]], battle: 'a21_n2_left' },
    { id: 'a21_e_right', room: 'a21h_sento', night: 2, until: 2, patrol: [[17, 12], [21, 12]], battle: 'a21_n2_right' },
    // 工場の門の番人（2晩目の山場。戦う前の会話）：門の開いた所（13〜14 列）の前に立つ
    { id: 'a21_e_guard', room: 'a21h_gate', night: 2, until: 2, move: 'guard', patrol: [[13, 14]], battle: 'a21_n2_guard', scene: 'a21_guard' },
    // ---- 3晩目：コマは門の内側の中庭・工場の中 2つ＋ぬし ----
    { id: 'a21_e_top', room: 'a21h_gate', night: 3, patrol: [[5, 8], [10, 8]], battle: 'a21_n3_top' },
    { id: 'a21_e_corner', room: 'a21h_factory', night: 3, move: 'chase', patrol: [[5, 9], [5, 13]], battle: 'a21_n3_corner' },
    { id: 'a21_e_steps', room: 'a21h_factory', night: 3, patrol: [[17, 9], [21, 9]], battle: 'a21_n3_steps' },
    // 段階99：コマを持たない砂嵐は、ぬしの前ではなく晩の始まりの近くに（決め所の会話の前に戦闘を強いない）
    { id: 'a21_e_inner', room: 'a21h_gate', night: 3, patrol: [[15, 17], [20, 17]], battle: 'a21_n3_inner' },
  ],
  // 写しの人（今の 2-1 と同じ顔ぶれ）。くれる物は 1-1・1-2 と同じ形：弱点（ひと休みの回復はなし。17-6）
  talkers: [
    { id: 'a21_voice_bath', room: 'a21h_sento', cell: [7, 9], until: 1, scene: 'a21_voice_bath', label: '銭湯の娘', gift: { kind: 'weak', enemy: 'abacusNoise', element: 'ice', text: '銭湯の娘「そろばんの砂嵐？ 冷たい水をかけたら、珠が固まっちゃうかもね」\n（そろばんノイズの弱点：氷 が分かった）' } },
    { id: 'a21_voice_senior', room: 'a21h_alley', cell: [11, 9], until: 1, scene: 'a21_voice_senior', label: '先輩の職人', gift: { kind: 'weak', enemy: 'gearNoise', element: 'thunder', text: '先輩の職人「歯車のやつは、ビリッとくると噛み合わせが狂うんだ」\n（歯車ノイズの弱点：雷 が分かった）' } },
    { id: 'a21_voice_radio', room: 'a21h_alley', cell: [6, 9], scene: 'a21_voice_radio', label: 'ラジオ' },
    { id: 'a21_voice_kid', room: 'a21h_alley', cell: [2, 9], until: 2, scene: 'a21_voice_kid', label: '八百屋の子ども', gift: { kind: 'weak', enemy: 'screwNoise', element: 'fire', text: '八百屋の子ども「ネジのおばけはね、ストーブの火がこわいんだって」\n（ネジノイズの弱点：火 が分かった）' } },
    { id: 'a21_voice2_senior', room: 'a21h_sento', cell: [15, 10], night: 2, scene: 'a21_voice2_senior', label: '先輩の職人', gift: { kind: 'weak', enemy: 'tubeNoise', element: 'physical', text: '先輩の職人「真空管は、ガツンとやりゃ割れる。遠慮はいらねえ」\n（真空管ノイズの弱点：物理 が分かった）' } },
    // 雪景色の四角い穴（2-1-14。カイの「切り取る」の前触れ）：資材置き場の奥
    { id: 'a21_square_hole', room: 'a21h_yard', cell: [3, 4], night: 2, until: 2, scene: 'a21_square_hole', label: '四角い穴' },
  ],
  // 途中の会話は今の 2-1 のまま。チェックポイント（休憩所）は銭湯の前の長いす（ムーブメントの開放）と、工場の門の内側
  triggers: base.triggers.map((t) =>
    t.on === 'checkpoint' ? (t.scene === 'a21_gate' ? { ...t, room: 'a21h_gate', cell: A21_REST_GATE } : { ...t, room: 'a21h_sento', cell: A21_REST_SENTO }) : t,
  ),
  // 段階331（docs/milestones/M3_explore_feel.md の 18-5）：仕掛けは1晩目に1つ・2晩目に1つ（門の番人は段階330 のまま）、3晩目は0。
  // 1-1・1-2 は「取ってきて渡す」が多かったので、2-1 は「順番」と「押す」
  gates: [
    // 銭湯の裏の凍った水たまり：ボイラーに火が入ると、湯気でとける
    { id: 'a21_g_ice', room: 'a21h_bath', cells: box(14, 15, 8, 14), by: 'p_boiler', look: 'ice', label: '凍った水たまり' },
  ],
  gadgets: [
    // ボイラーの焚き口3つ（絵に描いてある。焚き口のマスは小屋の足もとで、下の道から薪をくべる）と、煙突の空気戸（火を入れる所）。
    // 2026-12-09（開発者：順番だけでは、試せば解けてしまう。もう少し頭をひねるように）：薪をくべた順に火が回る。答えは 左に1本 → 真ん中に2本 → 右に3本 → 空気戸。
    // 手がかりは2つ：小屋の柱の張り紙（親方の字）「煙突に近い焚き口ほど、薪を多く」、銭湯の裏に入った時のみおの話（じいちゃん＝勇夫の教え）「薪の少ない焚き口から順にくべる」。
    // 片方だけでは決まらない（くべ方は 6通りの順 × 本数で何百通り）。まちがえると、くべた薪は燃え尽きて、くべ直し
    ...([[5, 0, '左'], [6, 1, '真ん中'], [8, 2, '右']] as const).map(([c, i, side]) => ({
      id: `p_boiler_${i}`,
      room: 'a21h_bath',
      until: 1,
      cell: [c, 7] as [number, number],
      kind: 'stoke' as const,
      group: 'p_boiler',
      index: i,
      mark: '薪',
      label: `${side}の焚き口`,
      done: '',
    })),
    {
      id: 'p_boiler_fire',
      room: 'a21h_bath',
      until: 1,
      cell: [11, 7],
      kind: 'fire',
      group: 'p_boiler',
      answer: '011222',
      mark: '火',
      label: '煙突の空気戸',
      need: '空気戸を開けて火を入れた。……火がうまく回らず、くべた薪はくすぶって燃え尽きた。張り紙と、みおの話を思い出そう',
      done: '空気戸を開けて火を入れた！ 3つの焚き口に火が回り、ボイラーがごうごうと鳴る。裏の道に湯気があふれ出す',
    },
    // ボイラー小屋の柱の張り紙（薪の本数の手がかり。2026-12-09）
    { id: 'p_boiler_note', room: 'a21h_bath', until: 1, cell: [9, 7], kind: 'look', mark: '紙', label: '張り紙', done: '小屋の柱の張り紙（親方の字）「火入れの心得」\n一、薪は、煙突に近い焚き口ほど多くくべること\n一、本数は焚き口ごとに違えて、一本から' },
    // 資材置き場：雪に埋もれたドラム缶。下から押すと転がって、奥の塀ぞいの道があく
    { id: 'p_drums', room: 'a21h_yard', night: 2, cell: [9, 7], kind: 'push', from: [9, 8], mark: '缶', label: 'ドラム缶', need: 'こっちから押しても、奥の雪につかえて動かない。……下から押せば', done: '雪に埋もれたドラム缶を、力いっぱい押した！ ごろごろと転がっていく' },
    { id: 'p_drums_rest', room: 'a21h_yard', night: 2, after: ['p_drums'], cell: [9, 4], kind: 'look', mark: '缶', label: '転がったドラム缶', done: '転がったドラム缶。塀にぶつかって止まっている' },
    // 思い出の一枚（段階332。4枚＋最後の一枚）。1-1・1-2 と同じく、拾うと札で見られる。誘導はしない
    { id: 'm21_run', room: 'a21h_alley', cell: [3, 8], kind: 'photo', mark: '写', label: '思い出の一枚', done: '思い出の一枚（雪の路地）\n雪の朝、若い勇夫が工場へ駆けていく。戸口で親方が腕を組んで待ち、窓から寿美さんが笑っている' },
    { id: 'm21_bandai', room: 'a21h_sento', cell: [2, 9], kind: 'photo', mark: '写', label: '思い出の一枚', done: '思い出の一枚（番台の窓）\n夕暮れの帰り道。番台の窓から、寿美さんが湯気の立つお茶を差し出している' },
    { id: 'm21_yutanpo', room: 'a21h_bath', cell: [11, 9], kind: 'photo', mark: '写', label: '思い出の一枚', done: '思い出の一枚（布にくるんだ湯たんぽ）\n作業台の湯たんぽに、かじかんだ手をかざす勇夫。窓ぎわの親方は、振り向かない' },
    { id: 'm21_loupe', room: 'a21h_gate', night: 2, cell: [4, 5], kind: 'photo', mark: '写', label: '思い出の一枚', done: '思い出の一枚（作業台のルーペ）\n誰もいない作業台に、真鍮の縁のすり減ったルーペ。親方の背中が、雪の中へ帰っていく' },
    { id: 'm21_last', room: 'a21h_factory', night: 3, cell: [21, 4], kind: 'photo', after: ['m21_run', 'm21_bandai', 'm21_yutanpo', 'm21_loupe'], mark: '写', label: '最後の一枚', done: '思い出の一枚（最後の一枚）\n削り上げた歯車を差し出す勇夫。親方は新聞の陰から、目だけでそれを見ている。……新聞が、逆さまだ' },
  ],
  events: [
    {
      // 銭湯の裏に初めて入った時：火の落ちたボイラーと、凍った水たまり。順番の手がかり
      id: 'ev_a21_boiler_cold',
      room: 'a21h_bath',
      until: 1,
      when: { on: 'room' },
      steps: [
        { do: 'camera', to: [7, 9], ms: 450 },
        { do: 'say', name: 'ハルト', text: 'ボイラーの火が落ちてる。……だから水たまりが凍って、奥へ渡れないのか' },
        { do: 'say', name: 'あかり', text: '焚き口が3つあるね。薪をくべて、火を入れるのかな' },
        { do: 'say', name: 'みお', text: 'じいちゃんが言ってました。薪は、少ない焚き口から順にくべていくんだって。……何本ずつだったかな' },
        { do: 'camera', to: [9, 8], ms: 450 },
        { do: 'say', name: 'あかり', text: '小屋の柱に、何か貼ってあるよ。火を入れるのは……煙突の空気戸かな' },
        { do: 'camera', to: [14, 11], ms: 450 },
        { do: 'say', name: 'ハルト', text: '湯が沸けば、あの氷もとけるはずだ' },
        { do: 'camera', to: 'hero', ms: 450 },
      ],
    },
    {
      id: 'ev_a21_boiler_hot',
      room: 'a21h_bath',
      until: 1,
      when: { on: 'solved', flag: 'p_boiler' },
      steps: [
        { do: 'shake' },
        { do: 'camera', to: [14, 11], ms: 600 },
        { do: 'flash', times: 1 },
        { do: 'open', gate: 'a21_g_ice' },
        { do: 'say', name: 'ハルト', text: '湯気で、氷がとけていく……' },
        { do: 'say', name: 'あかり', text: '奥へ渡れるね。あっちに、砂嵐の気配がする' },
        { do: 'camera', to: 'hero', ms: 500 },
      ],
    },
    {
      // ドラム缶が転がって、奥の塀に止まる
      id: 'ev_a21_drums',
      room: 'a21h_yard',
      night: 2,
      when: { on: 'solved', flag: 'p_drums' },
      steps: [
        { do: 'slide', mark: '缶', from: [9, 7], to: [9, 4], art: 'part.a21y_drums', w: 2 },
        { do: 'shake' },
        { do: 'say', name: 'みお', text: 'うわっ、転がった！' },
        { do: 'camera', to: [14, 4], ms: 450 },
        { do: 'say', name: 'ハルト', text: '山の奥に、塀ぞいの細い道がある。……砂嵐が見える' },
        { do: 'camera', to: 'hero', ms: 450 },
      ],
    },
  ],
  follow: [],
  boss: { ...base.boss, room: 'a21h_factory', cell: [12, 6] },
};

/**
 * 段階333（docs/milestones/M3_explore_feel.md の 18-7。2026-12-11 開発者：次へ進める）：2-1 の区画を新しい2-1 に差し替える。
 * 物語の流れ・帰す画面・ライブラリ・狩りなど、AREAS.a21 を見る所はすべて新しい2-1 になる（前の 2-1 の部屋の定義は rooms.ts に残す）
 */
(AREAS as Record<string, AreaDef>).a21 = A21_REWORK;

/**
 * 新しい2-1 の仕掛けの描き方（段階331）。off：絵の名前・w：幅（マス）。
 * onPart：絵は部品（ボイラー小屋）に描いてあるので、吹き出しと、火が入った時の光だけ描く（dx・dy は光の位置をマスの真ん中からずらす。マス単位）
 */
export const A21_PROP_ART: Record<string, { off?: string; w: number; onPart?: boolean; dx?: number; dy?: number }> = {
  // ボイラーの絵（幅 6.5 マス・足もと 4〜9 列）の焚き口の真ん中は 5.6・7.0・8.3 列、7.1 行
  // 焚き口の光の位置（0＝左・1＝真ん中・2＝右）。煙突の空気戸は、煙突の根もとに吹き出しだけ
  p_boiler_0: { w: 0.9, onPart: true, dx: 0.09, dy: 0.13 },
  p_boiler_1: { w: 0.9, onPart: true, dx: 0.47, dy: 0.13 },
  p_boiler_2: { w: 0.9, onPart: true, dx: -0.18, dy: 0.13 },
  p_boiler_fire: { w: 0.6, onPart: true, dx: 0, dy: 0.1 },
  p_boiler_note: { off: 'part.a21p_note', w: 0.55 },
  // 2026-12-07（開発者：同じドラム缶なのに大きさが違う）：飾りのドラム缶（幅2）とそろえる
  p_drums: { off: 'part.a21y_drums', w: 2 },
  p_drums_rest: { off: 'part.a21y_drums', w: 2 },
  m21_run: { off: 'prop.photo', w: 0.8 },
  m21_bandai: { off: 'prop.photo', w: 0.8 },
  m21_yutanpo: { off: 'prop.photo', w: 0.8 },
  m21_loupe: { off: 'prop.photo', w: 0.8 },
  m21_last: { off: 'prop.photo', w: 0.8 },
};

/** 段階332：思い出の一枚の絵（仕掛けの id → 台帳の id）。ライブラリの一覧（MEMORY_PHOTOS）には段階333 で入れた */
export const A21_PHOTO_ART: Record<string, string> = {
  m21_run: 'photo.m21_run',
  m21_bandai: 'photo.m21_bandai',
  m21_yutanpo: 'photo.m21_yutanpo',
  m21_loupe: 'photo.m21_loupe',
  m21_last: 'photo.m21_last',
};

/**
 * 通りを行き交う人（段階332。docs/milestones/M3_explore_feel.md の 18-6）。1-1・1-2 と同じ仕組み：通り抜けられる写しの人々で、セピア色で少し透かす。
 * face は絵がもともと向いている側（届いた絵で確かめた：職人・配達の人は右、主婦・銭湯へ行く人・親子・雪合戦の子どもは左。2026-12-08 開発者：主婦が後ろ向きに歩いていた → 左に直した）。walk は行ったり来たりする列の範囲。
 * 路地の入口と銭湯の前はにぎやかに、銭湯の裏・資材置き場・工場の門は少なく、工場の中（夜だけ）にはいない
 */
export const A21_CROWD: { room: string; image: string; cell: [number, number]; face: CrowdFace; walk?: [number, number] }[] = [
  // 路地の入口：店の前の通り（8〜17 行）。話せる人（9 行）と重ならない行を歩く。16 行より下は手前の家の屋根に隠れるので置かない
  { room: 'a21h_alley', image: 'person.a21c_worker', cell: [3, 10], face: 'right', walk: [3, 20] },
  { room: 'a21h_alley', image: 'person.a21c_housewife', cell: [18, 14], face: 'left', walk: [4, 18] },
  { room: 'a21h_alley', image: 'person.a21c_delivery', cell: [5, 11], face: 'right', walk: [5, 13] },
  { room: 'a21h_alley', image: 'person.a21c_mother', cell: [21, 13], face: 'left', walk: [8, 21] },
  { room: 'a21h_alley', image: 'person.a21c_snowball', cell: [22, 11], face: 'left' },
  { room: 'a21h_alley', image: 'person.a21c_snowgirl', cell: [14, 9], face: 'front' },
  { room: 'a21h_alley', image: 'person.a21c_oldman', cell: [19, 10], face: 'front' },
  // 銭湯の前：銭湯へ向かう人、雪かき、上の道へ帰っていく人
  { room: 'a21h_sento', image: 'person.a21c_bathgirl', cell: [21, 12], face: 'left', walk: [9, 21] },
  { room: 'a21h_sento', image: 'person.a21c_shovel', cell: [19, 16], face: 'front' },
  { room: 'a21h_sento', image: 'person.a21c_apprentice', cell: [12, 16], face: 'front' },
  { room: 'a21h_sento', image: 'person.a21c_bundle', cell: [3, 15], face: 'back' },
  { room: 'a21h_sento', image: 'person.a21c_newspaper', cell: [12, 11], face: 'back' },
  { room: 'a21h_sento', image: 'person.a21c_housewife', cell: [2, 14], face: 'left', walk: [2, 12] },
  // 銭湯の裏：静か
  { room: 'a21h_bath', image: 'person.a21c_oldman', cell: [2, 12], face: 'front' },
  { room: 'a21h_bath', image: 'person.a21c_bathgirl', cell: [12, 15], face: 'left', walk: [4, 12] },
  // 資材置き場・工場の門：仕事の人が少し
  { room: 'a21h_yard', image: 'person.a21c_worker', cell: [20, 10], face: 'front' },
  { room: 'a21h_yard', image: 'person.a21c_delivery', cell: [12, 14], face: 'right', walk: [12, 21] },
  { room: 'a21h_gate', image: 'person.a21c_apprentice', cell: [18, 15], face: 'front' },
  { room: 'a21h_gate', image: 'person.a21c_newspaper', cell: [10, 19], face: 'back' },
];

/**
 * 話せる写しの人の二頭身（段階332。talkers_a21_chibi.png）。label から台帳の id。新しい2-1 の時だけ使う（今の 2-1 は変えない）。
 * ラジオは人ではないので、路地の小物のラジオの絵（木の台に載ったラジオ。台ごと人の背の高さ）を使う。四角い穴は絵を頼んでいない
 */
export const A21_TALKER_ART: Record<string, string> = {
  銭湯の娘: 'person.a21t_sumi',
  先輩の職人: 'person.a21t_toshio',
  八百屋の子ども: 'person.a21t_kid',
  ラジオ: 'part.a21p_radio',
};

/** 新しい2-1 で読む絵 */
/**
 * 2026-12-09（開発者：氷は溶けても残っているように見える）：地面の絵に氷が描いてあるので、とけた後は、その上に濡れた土の絵を重ねて氷を隠す。
 * 絵は地面の絵から作った（scripts/a21_melt.py）。x・y・w・h はマス
 */
export const A21_MELT_ART: Record<string, { image: string; x: number; y: number; w: number; h: number }> = {
  a21_g_ice: { image: 'part.a21h_melt', x: 13.0625, y: 6.4375, w: 3.6875, h: 9.875 },
};

/**
 * 2026-12-09（開発者：室内に入るドアが開いていない時と開いている時の差が分からない）：中へ入れる建物の正面は、
 * 入口のノイズの壁がほどけたら、扉の開いた絵に替える（絵は docs/ART_QUEUE.md の AU. で頼んだ）
 */
export const A21_OPEN_DOORS: { room: string; part: string; wall: string; open: string }[] = [
  { room: 'a21h_gate', part: 'a21f_factory', wall: 'a21_wall_factory', open: 'part.a21f_factory_open' },
];

export const A21_REWORK_IMAGES: string[] = [
  ...new Set([
    ...A21_REWORK.rooms.map((r) => r.image).filter((x): x is string => !!x),
    ...A21_REWORK.rooms.flatMap((r) => (r.parts ?? []).map((p) => `part.${p.part}`)),
    ...A21_DECOR.map((d) => d.image),
    ...A21_CROWD.map((c) => c.image),
    ...Object.values(A21_TALKER_ART),
    ...Object.values(A21_PHOTO_ART),
    ...Object.values(A21_PROP_ART).flatMap((a) => (a.off ? [a.off] : [])),
    ...Object.values(A21_MELT_ART).map((a) => a.image),
    ...A21_OPEN_DOORS.map((d) => d.open),
  ]),
];
