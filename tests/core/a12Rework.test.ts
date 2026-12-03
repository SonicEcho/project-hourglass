import { describe, expect, it } from 'vitest';
import { areaGrid, gadgetArea, patrolRoute, startExplore, checkArea, checkNights, followIndex, followRestart, followWaits, isWalkable, nightArea, partCells, reachableCells, roomPositions, setFollowIndex } from '../../src/core';
import { AREA_BATTLES, A12_CROWD, A12_TALKER_ART, A12_DECOR, A12_GATE_PARTS, A12_MIDDLE_PARTS, A12_REWORK, A12_REWORK_IMAGES, ASSETS, ROOM_NAMES } from '../../src/data';

// 段階312（docs/milestones/M3_explore_feel.md の 16-9）：新しい1-2 の入口（横に走る商店街）
const area = A12_REWORK;
const grid = areaGrid(area, 'a12h_gate');

describe('新しい1-2 の入口（段階312）', () => {
  it('書き間違いがない。6部屋で、どれにも名前がある', () => {
    expect(checkArea(area)).toEqual([]);
    expect(area.id).toBe('a12');
    expect(area.rooms.map((r) => r.id)).toEqual(['a12h_gate', 'a12h_middle', 'a12h_bath', 'a12h_store', 'a12h_lane', 'a12h_hill']);
    for (const r of area.rooms) expect(ROOM_NAMES[r.id]).toBeTruthy();
    expect(ROOM_NAMES.a12h_middle).toBe('商店街の中ほど');
    expect(ROOM_NAMES.a12h_gate).toBe('商店街の入口');
  });

  it('通り（6〜14行）は左右の端まで（店先の物の足もとのほか）、下の脇道（9〜13列）は下の端まで、出発点から歩ける', () => {
    const reach = reachableCells(area).a12h_gate;
    // 店先からはみ出す物（2026-11-29）の足もと以外は、すべて歩ける。店の前の列（5行）のすぐ下（6・7行）と、通りの下の方（13・14行）は端から端まで（左の端の入口の柱 (0,6)・(0,14) のほか）（通りの中には電灯・ベンチがまばらに立つ）
    for (let r = 6; r <= 14; r++) for (let c = 0; c < 24; c++) if (isWalkable(grid, [c, r])) expect(reach.has(`${c},${r}`)).toBe(true);
    for (const r of [6, 7, 13, 14]) for (let c = 1; c < 24; c++) expect(reach.has(`${c},${r}`)).toBe(true);
    for (const r of [7, 11, 13]) for (const c of [0, 23]) expect(reach.has(`${c},${r}`)).toBe(true);
    for (let r = 15; r <= 23; r++) for (let c = 9; c <= 13; c++) expect(reach.has(`${c},${r}`)).toBe(true);
  });

  it('上の店の帯と、手前の建物の帯（脇道の外）は通れない', () => {
    for (let c = 0; c < 24; c++) for (let r = 0; r <= 4; r++) expect(isWalkable(grid, [c, r])).toBe(false);
    for (let r = 15; r <= 23; r++) for (const c of [0, 4, 8, 14, 18, 23]) expect(isWalkable(grid, [c, r])).toBe(false);
  });

  it('手前の建物は、足もとがそろっていて、屋根の後ろに隠れて歩けるのは屋根の上の端から2行まで（通りの下を歩くと屋根の後ろに隠れる）', () => {
    const backs = A12_GATE_PARTS.filter((p) => p.part.startsWith('a12b_'));
    expect(backs.length).toBeGreaterThanOrEqual(4);
    const foot = backs[0].cell[1];
    // 屋根の上の端（絵の高さ7.4マスほど）から2行の通りは歩ける。その下（建物の中）は通れない
    const roofTop = Math.ceil(foot + 1 - 7.4);
    for (const c of [2, 18]) {
      expect(isWalkable(grid, [c, roofTop + 1])).toBe(true);
      expect(isWalkable(grid, [c, roofTop + 2])).toBe(false);
    }
    for (const p of backs) {
      expect(p.cell[1]).toBe(foot);
      expect(p.d).toBe(3);
      // 脇道（9〜13列）に足もとがかからない
      expect(p.cell[0] + p.w <= 9 || p.cell[0] >= 14).toBe(true);
    }
  });

  it('読む絵がすべて台帳にある', () => {
    const ids = new Set(ASSETS.map((a) => a.id));
    for (const id of A12_REWORK_IMAGES) expect(ids.has(id)).toBe(true);
    expect(A12_DECOR.every((d) => area.rooms.some((r) => r.id === d.room))).toBe(true);
  });

  it('通りを行き交う人は、電灯・ベンチ・店先の物にぶつからない行を歩き、立っている人も歩ける所にいる（2026-11-30）', () => {
    // 2026-12-02：話せる人の絵と同じ絵の通行人は置かない（段階323 で話せる人は専用の絵に）
    expect(A12_CROWD.filter((c) => c.room === 'a12h_gate').length).toBe(12);
    for (const art of Object.values(A12_TALKER_ART)) expect(A12_CROWD.some((c) => c.image === art)).toBe(false);
    for (const c of A12_CROWD) {
      const g = areaGrid(area, c.room);
      expect(isWalkable(g, c.cell)).toBe(true);
      if (!c.walk) continue;
      expect(['left', 'right']).toContain(c.face);
      for (let x = c.walk[0]; x <= c.walk[1]; x++) expect(isWalkable(g, [x, c.cell[1]])).toBe(true);
    }
  });

  it('段階313：中ほどは入口の右と通りの幅いっぱいでつながり、石段（12〜15列）は上の端まで上れる。店は石段にかからない', () => {
    const reach = reachableCells(area).a12h_middle;
    for (let r = 6; r <= 14; r++) expect(reach.has(`0,${r}`)).toBe(true);
    for (let r = 0; r <= 4; r++) for (let c = 12; c <= 15; c++) expect(reach.has(`${c},${r}`)).toBe(true);
    const mgrid = areaGrid(area, 'a12h_middle');
    for (const c of [10, 16]) expect(isWalkable(mgrid, [c, 2])).toBe(false);
    for (const p of A12_MIDDLE_PARTS.filter((x) => x.part.startsWith('a12f_'))) {
      const half = (p.sw ?? p.w) / 2;
      const [l, r] = [p.cell[0] + p.w / 2 - half, p.cell[0] + p.w / 2 + half];
      expect(r <= 11.06 || l >= 16.3).toBe(true);
    }
  });

  it('段階314：6部屋が輪（入口 → 銭湯の裏 → 倉庫の路地 → 中ほど → 入口）と、横丁・坂の上でつながり、どの部屋へも歩いて行ける', () => {
    const pos = roomPositions(area);
    expect(pos).toEqual({ a12h_gate: [0, 0], a12h_middle: [1, 0], a12h_bath: [0, 1], a12h_store: [1, 1], a12h_lane: [2, 0], a12h_hill: [1, -1] });
    const reach = reachableCells(area);
    for (const r of area.rooms) expect(reach[r.id]?.size ?? 0).toBeGreaterThan(20);
    // ぬしは坂の上の見晴らし台。お地蔵さんの隅は、横丁の通りから歩いて行ける
    expect(area.boss.room).toBe('a12h_hill');
    expect(reach.a12h_lane.has('23,1')).toBe(true);
  });

  it('段階316：新しい1-2 の部屋は、どれも部品の足もとに影を描く', () => {
    for (const r of area.rooms) expect(r.shadows).toBe(true);
  });

  it('段階317：手前の家は12軒あり、同じ部屋に同じ家が2つ並ばない。手前の家の組み合わせは部屋ごとに違う', () => {
    const sets = area.rooms.map((r) => (r.parts ?? []).filter((p) => p.part.startsWith('a12b_')).map((p) => p.part));
    const all = new Set(sets.flat());
    expect(all.size).toBe(12);
    const keys = sets.filter((x) => x.length > 0).map((x) => [...x].sort().join(','));
    expect(new Set(keys).size).toBe(keys.length);
  });

  it('段階319：地面に貼る物は平ら（flat）で、足もとを通れなくしない', () => {
    const flats = area.rooms.flatMap((r) => (r.parts ?? []).filter((p) => p.part.startsWith('a12d_')));
    expect(flats.length).toBeGreaterThan(10);
    for (const p of flats) {
      expect(p.flat).toBe(true);
      expect(partCells(p)).toEqual([]);
    }
  });

  it('段階320：晩の区切り。書き間違いがなく、コマは1晩3つ・2晩で6つ・3晩で9つ＋ぬし（返すのに10）', () => {
    expect(checkNights(area)).toEqual([]);
    const koma = (n: number) => nightArea(area, n).enemies.filter((e) => e.night === n || (n === 1 && !e.night)).reduce((k, e) => k + (AREA_BATTLES[e.battle]?.koma ?? 0), 0);
    expect([koma(1), koma(2), koma(3)]).toEqual([3, 3, 3]);
    expect(AREA_BATTLES[area.boss.battle]?.koma).toBe(1);
    expect(area.komaNeed).toBe(10);
    expect(area.nights?.map((n) => n.goal)).toEqual(['清志さんの支度を追う', '二人の帰り道をたどる', '坂の上の言葉を取り戻す']);
  });

  it('段階320：1晩目は中ほどへ行けず、坂の上へは3晩目から。石段の柵の絵は2晩目まで', () => {
    const reach1 = reachableCells(nightArea(area, 1));
    expect(reach1.a12h_middle).toBeUndefined();
    expect(reach1.a12h_bath).toBeDefined();
    expect(reach1.a12h_store).toBeDefined();
    const reach2 = reachableCells(nightArea(area, 2), { room: 'a12h_middle', cell: [7, 6] });
    expect(reach2.a12h_lane).toBeDefined();
    expect(reach2.a12h_hill).toBeUndefined();
    const barrier = (n: number) => nightArea(area, n).rooms.find((r) => r.id === 'a12h_middle')!.parts!.some((p) => p.part === 'a12x_barrier');
    expect([barrier(1), barrier(2), barrier(3)]).toEqual([true, true, false]);
  });

  it('段階320：コマを持たない砂嵐は、その晩だけ（until）', () => {
    for (const e of area.enemies) if (!(AREA_BATTLES[e.battle]?.koma ?? 0)) expect(e.until ?? e.night ?? 3).toBe(e.night ?? 1);
  });

  it('段階321：外れたチェーンは、自転車屋の主人を呼んでから直す。直すと坂の上り口のコマを持つ砂嵐が出る', () => {
    const g = (id: string) => area.gadgets!.find((x) => x.id === id)!;
    expect(g('p_chain').needs).toBe('p_bikeshop');
    const ev = area.events!.find((e) => e.id === 'ev_chain')!;
    expect(ev.when).toEqual({ on: 'solved', flag: 'p_chain' });
    const spawn = ev.steps.find((x) => x.do === 'spawn') as { enemy: string };
    const e = area.enemies.find((x) => x.id === spawn.enemy)!;
    expect(e.hidden).toBe(true);
    expect(AREA_BATTLES[e.battle]?.koma).toBe(1);
    // たばこ屋が、自転車屋の場所を教えてくれる
    expect(area.talkers.some((t) => t.gift?.kind === 'hint' && t.gift.target === 'p_bikeshop')).toBe(true);
  });

  it('段階321：思い出の一枚は4枚と、4枚そろえた人だけの最後の一枚', () => {
    const photos = area.gadgets!.filter((x) => x.kind === 'photo');
    expect(photos).toHaveLength(5);
    const last = photos.find((x) => x.after)!;
    expect(last.after).toEqual(photos.filter((x) => !x.after).map((x) => x.id));
  });

  it('段階322：清志さんについていく。最初と部屋の出入口で待ち、見失ったら最後の店から。着くと倉庫の前のコマを持つ砂嵐が出る', () => {
    const f = area.follow![0];
    expect(f.stops[0].room).toBe('a12h_gate');
    expect(f.stops.at(-1)!.room).toBe('a12h_store');
    // 部屋が変わる所は、つながった出入口の順（入口 → 銭湯の裏 → 倉庫の路地）
    expect([...new Set(f.stops.map((x) => x.room))]).toEqual(['a12h_gate', 'a12h_bath', 'a12h_store']);
    expect(followWaits(f, 0)).toBe(true);
    expect(followWaits(f, 2)).toBe(true);
    expect(followWaits(f, 1)).toBe(false);
    expect(followRestart(f, 3)).toBe(1);
    expect(followRestart(f, 7)).toBe(4);
    expect(followRestart(f, 0)).toBe(0);
    const ev = area.events!.find((e) => e.when.on === 'solved' && e.when.flag === f.id)!;
    const spawn = ev.steps.find((x) => x.do === 'spawn') as { enemy: string };
    expect(AREA_BATTLES[area.enemies.find((e) => e.id === spawn.enemy)!.battle]?.koma).toBe(1);
  });

  it('段階322：ついていく進み具合は、状態の flag に覚え、書き換えると前のものは消える', () => {
    const s0 = { area: 'a12', room: 'a12h_gate', cell: [1, 10] as [number, number], checkpoint: [1, 10] as [number, number], defeated: [], openedChests: [], koma: 0, visited: [], flags: ['x'] } as unknown as Parameters<typeof followIndex>[0];
    expect(followIndex(s0, 'f')).toBe(0);
    const s1 = setFollowIndex(setFollowIndex(s0, 'f', 2), 'f', 4);
    expect(followIndex(s1, 'f')).toBe(4);
    expect(s1.flags!.filter((x) => x.startsWith('follow:f:'))).toHaveLength(1);
    expect(s1.flags).toContain('x');
  });

  it('段階324：新しい1-2 が本番（AREAS.a12）。写真はみなライブラリの一覧にあり、最後の一枚だけが4枚そろえた人の一枚', async () => {
    const { AREAS, MEMORY_PHOTOS } = await import('../../src/data');
    expect(AREAS.a12).toBe(area);
    expect(AREAS.a12.rooms[0].id).toBe('a12h_gate');
    const photos = area.gadgets!.filter((x) => x.kind === 'photo');
    for (const g of photos) expect(MEMORY_PHOTOS.find((p) => p.id === g.id)?.area).toBe('a12');
    expect(MEMORY_PHOTOS.filter((p) => p.area === 'a12' && p.secret).map((p) => p.id)).toEqual(['m12_last']);
  });

  it('2026-12-02：どの晩も、仕掛けや写真の印を残したままでも、砂嵐の見回りの道がつながる（つながらないと画面が止まる）', () => {
    for (const n of [1, 2, 3]) {
      const a = gadgetArea(nightArea(area, n), startExplore(area), n);
      for (const e of a.enemies) {
        if (e.patrol.length < 2) continue;
        expect(patrolRoute(areaGrid(a, e.room), e.patrol).length, `${n}晩目 ${e.id}`).toBeGreaterThan(1);
      }
    }
  });
});

describe('1-2 の小物の絵と、清志さんの見つけやすさ（2026-12-03。M3_explore_feel.md の 17-3）', () => {
  it('1-1・1-2 の仕掛けは、どれも小物の絵があり（文字の印で描かない）、絵は台帳と読み込む絵の一覧にある', async () => {
    const { AREAS, ASSETS, A11_PROP_ART, A12_PROP_ART, A11_REWORK_IMAGES, A12_REWORK_IMAGES } = await import('../../src/data');
    for (const [id, art, images] of [['a11', A11_PROP_ART, A11_REWORK_IMAGES], ['a12', A12_PROP_ART, A12_REWORK_IMAGES]] as const) {
      for (const g of AREAS[id].gadgets ?? []) {
        const a = art[g.id];
        expect(a, `${id} ${g.id}`).toBeDefined();
        for (const key of [a.off, ...(a.on ? [a.on] : [])]) {
          expect(ASSETS.some((x) => x.id === key), key).toBe(true);
          expect(images, key).toContain(key);
        }
      }
    }
  });

  it('清志さんの最初の待つ場所は、1晩目の始まりから近づく距離より離れている（始まってすぐ歩き出さない）', () => {
    const f = area.follow![0];
    const start = startExplore(area);
    const first = f.stops[0];
    expect(first.room).toBe(start.room);
    expect(Math.max(Math.abs(first.cell[0] - start.cell[0]), Math.abs(first.cell[1] - start.cell[1]))).toBeGreaterThan(f.near);
  });
});

describe('1-2 の回復できる所（2026-12-03。M3_explore_feel.md の 17-6）', () => {
  it('休憩所は入口と中ほどの時計屋の前の2つ。3晩目を始める石段の下は休憩所ではないが、歩いて始められる', () => {
    const ps = area.rooms.flatMap((r) => r.layout.flatMap((line, y) => [...line].flatMap((ch, x) => (ch === 'P' ? [`${r.id}:${x},${y}`] : []))));
    expect(ps.sort()).toEqual(['a12h_gate:17,7', 'a12h_middle:5,8']);
    expect(area.nights?.[2]?.start).toEqual({ room: 'a12h_middle', cell: [13, 8] });
    expect(isWalkable(areaGrid(area, 'a12h_middle'), [13, 8])).toBe(true);
    expect(checkNights(area)).toEqual([]);
  });

  it('写しの人は、ひと休みの回復をくれない（弱点か場所の手がかり。手がかりの先は、ある仕掛け）', () => {
    for (const t of area.talkers) {
      expect(['weak', 'hint'], t.id).toContain(t.gift?.kind);
      if (t.gift?.kind === 'hint') expect(area.gadgets!.some((g) => g.id === (t.gift as { target: string }).target), t.id).toBe(true);
    }
  });
});
