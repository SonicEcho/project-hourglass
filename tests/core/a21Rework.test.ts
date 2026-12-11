import { describe, expect, it } from 'vitest';
import { areaGrid, checkArea, normalizeExplore, patrolRoute, checkEvents, checkNights, gadgetArea, isWalkable, nightArea, partCells, pendingEvent, reachableCells, startExplore, stokeCount, stokeSeq, useGadget } from '../../src/core';
import { A21_CROWD, A21_DECOR, A21_MELT_ART, A21_PHOTO_ART, A21_PROP_ART, A21_TALKER_ART, A21_REST_GATE, A21_REST_SENTO, A21_REWORK, A21_REWORK_IMAGES, AREA_BATTLES, AREAS, ASSETS, MEMORY_PHOTOS, ROOM_NAMES } from '../../src/data';

// 段階329（docs/milestones/M3_explore_feel.md の 18-3）：新しい2-1 の6部屋（形と見た目だけ）
const area = A21_REWORK;
const reach = reachableCells(area);
const walk = (room: string, c: number, r: number) => isWalkable(areaGrid(area, room), [c, r]);

describe('新しい2-1 の6部屋（段階329）', () => {
  it('書き間違いがない。6部屋で、どれにも名前がある', () => {
    expect(checkArea(area)).toEqual([]);
    expect(area.id).toBe('a21');
    expect(area.rooms.map((r) => r.id)).toEqual(['a21h_alley', 'a21h_sento', 'a21h_bath', 'a21h_yard', 'a21h_gate', 'a21h_factory']);
    for (const r of area.rooms) expect(ROOM_NAMES[r.id]).toBeTruthy();
  });

  it('どの部屋も 24×24（工場の門の 16×16 の絵は、画面の下があかないよう 24×24 に広げて使う）', () => {
    for (const r of area.rooms) {
      expect(r.layout.length).toBe(24);
      for (const line of r.layout) expect(line.length).toBe(24);
    }
  });

  it('路地の入口から、6部屋すべてに歩いて行ける', () => {
    for (const r of area.rooms) expect(reach[r.id]?.size ?? 0).toBeGreaterThan(20);
  });

  it('出入口のマスは、出発点から歩ける（部品の足もとでふさがっていない）', () => {
    for (const room of area.rooms) {
      const n = room.layout.length;
      for (const side of room.exits) {
        const at = room.exitAt?.[side] ?? 0;
        const width = room.exitWidth?.[side] ?? 1;
        for (let k = at; k < at + width; k++) {
          const cell = side === 'top' ? [k, 0] : side === 'bottom' ? [k, n - 1] : side === 'left' ? [0, k] : [n - 1, k];
          expect(reach[room.id].has(`${cell[0]},${cell[1]}`), `${room.id} ${side} ${cell}`).toBe(true);
        }
      }
    }
  });

  it('路地の入口：通り（8〜15 行）は左右に歩け、上の店の帯は通れない。抜け道（15〜17 列）は上の端まで', () => {
    for (const c of [1, 10, 18]) for (const r of [9, 13]) expect(walk('a21h_alley', c, r)).toBe(true);
    for (const c of [2, 10, 20]) expect(walk('a21h_alley', c, 5)).toBe(false);
    for (let r = 0; r <= 7; r++) for (let c = 15; c <= 17; c++) expect(reach.a21h_alley.has(`${c},${r}`)).toBe(true);
  });

  it('工場の門：門は柵の開いた所（13〜14 列）だけ通れ、柱と柵の所はふさがる', () => {
    for (const c of [13, 14]) for (const r of [11, 12]) expect(walk('a21h_gate', c, r)).toBe(true);
    for (const c of [2, 7, 9, 11, 16, 20]) expect(walk('a21h_gate', c, 11)).toBe(false);
  });

  it('塀はどれも幅5で同じ高さに描き、壁の部分（絵の幅の 88.5%）がとなりと重なる（2026-12-06 開発者：塀がつながっていない）', () => {
    for (const room of area.rooms) {
      const walls = (room.parts ?? []).filter((p) => p.part === 'a21b_blockwall' || p.part === 'a21b_tinfence');
      for (const p of walls) {
        expect(p.w).toBe(5);
        expect((p.sw ?? 0) * 0.885).toBeGreaterThan(5.1);
      }
    }
  });

  it('工場の門の上の工場の正面は、中へ入る建物：足もとをふさがず（奥行き 0）、透かさない。入口から上の端まで歩ける', () => {
    const gate = area.rooms.find((r) => r.id === 'a21h_gate')!;
    const front = gate.parts!.find((p) => p.part === 'a21f_factory')!;
    expect(front.door).toBe(true);
    expect(front.d).toBe(0);
    expect(partCells(front)).toEqual([]);
    for (let r = 0; r <= 3; r++) for (let c = 11; c <= 13; c++) expect(reach.a21h_gate.has(`${c},${r}`)).toBe(true);
  });

  it('工場の中：ぬしは大きな旋盤の前の歩ける所にいる', () => {
    expect(area.boss.room).toBe('a21h_factory');
    expect(reach.a21h_factory.has(`${area.boss.cell[0]},${area.boss.cell[1]}`)).toBe(true);
  });

  it('読む絵がすべて台帳にある', () => {
    const ids = new Set(ASSETS.map((a) => a.id));
    for (const id of A21_REWORK_IMAGES) expect(ids.has(id), id).toBe(true);
    expect(A21_DECOR.every((d) => area.rooms.some((r) => r.id === d.room))).toBe(true);
  });
});

// 段階330（docs/milestones/M3_explore_feel.md の 18-4）：晩の区切りと、敵・宝箱・写しの人・休憩所
describe('新しい2-1 の晩の区切り（段階330）', () => {
  const inNight = (x: { night?: number; until?: number }, n: number) => (x.night ?? 1) <= n && n <= (x.until ?? 3);
  const startOf = (n: number) => (n === 1 ? undefined : area.nights![n - 1].start as { room: string; cell: [number, number] });
  const reachN = (n: number) => reachableCells(nightArea(area, n), startOf(n));

  it('書き間違いがなく、コマは1晩3つ・2晩で6つ・3晩で9つ＋ぬし（返すのに10）。戦闘は今の 2-1 と同じ', () => {
    expect(checkNights(area)).toEqual([]);
    const koma = (n: number) => area.enemies.filter((e) => (e.night ?? 1) === n).reduce((k, e) => k + (AREA_BATTLES[e.battle]?.koma ?? 0), 0);
    expect([koma(1), koma(2), koma(3)]).toEqual([3, 3, 3]);
    expect(AREA_BATTLES[area.boss.battle]?.koma).toBe(1);
    expect(area.komaNeed).toBe(10);
    expect(new Set(area.enemies.map((e) => e.battle))).toEqual(new Set(AREAS.a21.enemies.map((e) => e.battle)));
    expect(area.nights?.map((n) => n.goal)).toEqual(['若い勇夫の朝を追う', '欠けた歯車のわけを知る', '「いい仕事だ」を取り戻す']);
  });

  it('1晩目は資材置き場と工場の門へ行けず、2晩目は工場の中へ行けない。3晩目は工場の中まで', () => {
    const r1 = reachN(1);
    expect(Object.keys(r1).sort()).toEqual(['a21h_alley', 'a21h_bath', 'a21h_sento']);
    const r2 = reachN(2);
    expect(r2.a21h_yard).toBeDefined();
    expect(r2.a21h_gate).toBeDefined();
    expect(r2.a21h_factory).toBeUndefined();
    expect(reachN(3).a21h_factory).toBeDefined();
  });

  it('休憩所は2つ（銭湯の前・工場の門の内側）。1晩目の帰り口と2晩目の始まりは銭湯の前、3晩目は工場の門の内側', () => {
    const ps = area.rooms.flatMap((r) => r.layout.flatMap((l, y) => [...l].flatMap((ch, x) => (ch === 'P' ? [`${r.id}:${x},${y}`] : []))));
    expect(ps.sort()).toEqual([`a21h_gate:${A21_REST_GATE.join(',')}`, `a21h_sento:${A21_REST_SENTO.join(',')}`]);
    expect(area.nights![0].exit).toEqual({ room: 'a21h_sento', cell: A21_REST_SENTO });
    expect(area.nights![1].start).toEqual({ room: 'a21h_sento', cell: A21_REST_SENTO });
    expect(area.nights![2].start).toEqual({ room: 'a21h_gate', cell: A21_REST_GATE });
    const cps = area.triggers.filter((t) => t.on === 'checkpoint');
    expect(cps.map((t) => [t.scene, t.room, t.cell])).toEqual([['a21_checkpoint', 'a21h_sento', A21_REST_SENTO], ['a21_gate', 'a21h_gate', A21_REST_GATE]]);
  });

  it('敵・宝箱・写しの人・採取の場所は、出る晩にその晩の始まりから歩いて行ける所にいる（仕掛けを解いた後。解く前は段階331 のテスト）', () => {
    for (let n = 1; n <= 3; n++) {
      const reach = reachN(n);
      const at = (room: string | undefined, c: [number, number]) => reach[room!]?.has(`${c[0]},${c[1]}`);
      for (const e of area.enemies) if (inNight(e, n)) for (const p of e.patrol) expect(at(e.room, p as [number, number]), `${e.id} ${p}`).toBe(true);
      // 宝箱のマスは歩けない（となりから開ける）ので、4方向のとなりのどれかへ歩ければよい
      const near = (room: string | undefined, c: [number, number]) => [[0, -1], [1, 0], [0, 1], [-1, 0]].some(([dc, dr]) => at(room, [c[0] + dc, c[1] + dr]));
      for (const c of area.chests) if (inNight(c, n)) expect(near(c.room, c.cell), c.id).toBe(true);
      for (const t of area.talkers) if (inNight(t, n)) expect(at(t.room, t.cell), t.id).toBe(true);
    }
    expect(reachN(3).a21h_factory.has(`${area.boss.cell[0]},${area.boss.cell[1]}`)).toBe(true);
    // 採取の場所は宝箱と同じマス（狩りの時は宝箱の代わり）。となりへ歩ければよい
    for (const g of area.hunt!.gathers) expect([[0, -1], [1, 0], [0, 1], [-1, 0]].some(([dc, dr]) => reach[g.room!].has(`${g.cell[0] + dc},${g.cell[1] + dr}`)), g.id).toBe(true);
  });

  it('コマを持たない砂嵐は、その晩だけ（until）', () => {
    for (const e of area.enemies) if (!(AREA_BATTLES[e.battle]?.koma ?? 0)) expect(e.until ?? 3, e.id).toBe(e.night ?? 1);
  });

  it('宝箱は3つで、今の 2-1 と同じ中身', () => {
    const sig = (cs: typeof area.chests) => cs.map((c) => `${c.id}:${c.items.join('+')}:${(c.gears ?? []).join('+')}:${c.night ?? 1}`).sort();
    expect(sig(area.chests)).toEqual(sig(AREAS.a21.chests));
  });
});

// 段階331（docs/milestones/M3_explore_feel.md の 18-5）：仕掛け2つ（ボイラーの焚き口の順番・ドラム缶を押す）
describe('新しい2-1 の仕掛け（段階331）', () => {
  const s0 = startExplore(area);
  const startOf = (n: number) => (n === 1 ? undefined : area.nights![n - 1].start as { room: string; cell: [number, number] });
  const reachWith = (n: number, flags: string[]) => reachableCells(gadgetArea(nightArea(area, n), { ...s0, flags }, n), startOf(n));
  const has = (r: Record<string, Set<string>>, room: string, c: readonly number[]) => !!r[room]?.has(`${c[0]},${c[1]}`);
  const boiler = (i: number) => area.gadgets!.find((g) => g.id === `p_boiler_${i}`)!;

  it('書き間違いがない。仕掛けは1晩目にボイラー・2晩目にドラム缶、3晩目は0。扉は凍った水たまりだけ', () => {
    expect(checkArea(area)).toEqual([]);
    expect(checkEvents(area)).toEqual([]);
    const main = area.gadgets!.filter((g) => g.kind !== 'look' && g.kind !== 'photo');
    expect(new Set(main.map((g) => `${g.group ?? g.id}:${g.night ?? 1}`))).toEqual(new Set(['p_boiler:1', 'p_drums:2']));
    expect(area.gates!.map((g) => `${g.id}:${g.by}:${g.look}`)).toEqual(['a21_g_ice:p_boiler:ice']);
    for (const id of Object.keys(A21_PROP_ART)) expect(area.gadgets!.some((g) => g.id === id), id).toBe(true);
    const ids = new Set(ASSETS.map((a) => a.id));
    for (const a of Object.values(A21_PROP_ART)) if (a.off) expect(ids.has(a.off), a.off).toBe(true);
  });

  it('1晩目：火を入れる前は、凍った水たまりの奥（コマの砂嵐）へ渡れない。回り込みもできない。火が入ると渡れる', () => {
    const plaza = area.enemies.find((e) => e.id === 'a21_e_plaza')!;
    expect(has(reachWith(1, []), 'a21h_bath', plaza.patrol[0])).toBe(false);
    expect(has(reachWith(1, ['p_boiler']), 'a21h_bath', plaza.patrol[0])).toBe(true);
    // 焚き口は、どれも下の道から火を入れられる
    const r = reachWith(1, []);
    for (const i of [0, 1, 2]) expect(has(r, 'a21h_bath', [boiler(i).cell[0], boiler(i).cell[1] + 1]), `p_boiler_${i}`).toBe(true);
  });

  it('2026-12-09：薪をくべた順に火が回る。答えは 左に1本 → 真ん中に2本 → 右に3本 → 空気戸。まちがえると薪は燃え尽きて、くべ直し', () => {
    expect([0, 1, 2].map((i) => boiler(i).cell[0])).toEqual([5, 6, 8]);
    const fire = area.gadgets!.find((g) => g.id === 'p_boiler_fire')!;
    expect(fire.kind).toBe('fire');
    expect(has(reachWith(1, []), 'a21h_bath', [fire.cell[0], fire.cell[1] + 1])).toBe(true);
    const at: [number, number] = [6, 8];
    const stoke = (st: typeof s0, seq: number[]) => seq.reduce((x, i) => useGadget(area, x, boiler(i), [], at).state, st);
    // まだくべていない
    expect(useGadget(area, s0, fire, [], at).text).toContain('まだ薪');
    // 1つの焚き口に入るのは3本まで
    const full = stoke(s0, [2, 2, 2]);
    expect(stokeCount(full, 'p_boiler', 2)).toBe(3);
    expect(useGadget(area, full, boiler(2), [], at).text).toContain('もう薪が入らない');
    // 本数は合っていても、順がちがう（右から）と燃え尽きる
    const miss = useGadget(area, stoke(s0, [2, 2, 2, 1, 1, 0]), fire, [], at);
    expect(miss.solved).toEqual([]);
    expect(miss.text).toContain('張り紙');
    expect(stokeSeq(miss.state, 'p_boiler')).toBe('');
    // 正しいくべ方
    const done = useGadget(area, stoke(miss.state, [0, 1, 1, 2, 2, 2]), fire, [], at);
    expect(done.solved).toEqual(['p_boiler']);
    expect(pendingEvent(area, done.state, 1, 'a21h_bath', { on: 'solved', flag: 'p_boiler' })?.id).toBe('ev_a21_boiler_hot');
  });

  it('手がかりは2つ（張り紙に本数・みおの話に順）。片方だけでは決まらず、2つそろうと1通り', () => {
    const note = area.gadgets!.find((g) => g.id === 'p_boiler_note')!;
    expect(note.kind).toBe('look');
    expect(note.done).toContain('煙突に近い焚き口ほど多く');
    expect(note.done).toContain('焚き口ごとに違えて、一本から');
    expect(has(reachWith(1, []), 'a21h_bath', [note.cell[0], note.cell[1] + 1])).toBe(true);
    const cold = pendingEvent(area, s0, 1, 'a21h_bath', { on: 'room' })!;
    expect(cold.steps.some((x) => x.do === 'say' && x.text.includes('少ない焚き口から順に'))).toBe(true);
    // くべ方：3つの焚き口に1〜3本ずつ、焚き口ごとにまとめてくべる順（6通り）。煙突（右の8列）に近いほど本数を多く
    const dist = [5, 6, 8].map((c) => 11 - c);
    const all: { counts: number[]; order: number[] }[] = [];
    const orders = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
    for (let a = 1; a <= 3; a++) for (let b = 1; b <= 3; b++) for (let c = 1; c <= 3; c++) for (const order of orders) all.push({ counts: [a, b, c], order });
    const byNote = (x: (typeof all)[number]) => new Set(x.counts).size === 3 && Math.min(...x.counts) === 1 && [0, 1, 2].every((i) => [0, 1, 2].every((j) => dist[i] >= dist[j] || x.counts[i] > x.counts[j]));
    const byMio = (x: (typeof all)[number]) => x.order.every((i, k) => k === 0 || x.counts[x.order[k - 1]] < x.counts[i]);
    const seq = (x: (typeof all)[number]) => x.order.map((i) => String(i).repeat(x.counts[i])).join('');
    expect(all.filter((x) => byNote(x) && byMio(x)).map(seq)).toEqual(['011222']);
    // 片方だけだと6通りずつ残る（1回試すのに薪を6本くべて空気戸まで歩くので、試すより考えるほうが早い）
    expect(all.filter(byNote).length).toBeGreaterThanOrEqual(6);
    expect(all.filter(byMio).length).toBeGreaterThanOrEqual(6);
    expect(area.gadgets!.find((g) => g.id === 'p_boiler_fire')!.answer).toBe('011222');
  });

  it('2晩目：ドラム缶を押す前は、塀ぞいの細い道（コマの砂嵐・四角い穴）へ入れない。押すマスへは歩ける。押すと入れる', () => {
    const yard1 = area.enemies.find((e) => e.id === 'a21_e_yard1')!;
    const hole = area.talkers.find((t) => t.id === 'a21_square_hole')!;
    const before = reachWith(2, []);
    expect(has(before, 'a21h_yard', yard1.patrol[0])).toBe(false);
    expect(has(before, 'a21h_yard', hole.cell)).toBe(false);
    const drums = area.gadgets!.find((g) => g.id === 'p_drums')!;
    expect(has(before, 'a21h_yard', drums.from!)).toBe(true);
    const after = reachWith(2, ['p_drums']);
    for (const p of yard1.patrol) expect(has(after, 'a21h_yard', p)).toBe(true);
    expect(has(after, 'a21h_yard', hole.cell)).toBe(true);
    // 押すマスでないと動かない。押すと、転がった後のドラム缶が出る
    expect(useGadget(area, s0, drums, [], [8, 7]).solved).toEqual([]);
    const pushed = useGadget(area, s0, drums, [], drums.from!);
    expect(pushed.solved).toEqual(['p_drums']);
    expect(pendingEvent(area, pushed.state, 2, 'a21h_yard', { on: 'solved', flag: 'p_drums' })?.id).toBe('ev_a21_drums');
  });

  it('3晩目は仕掛けを解いた後なので、資材置き場の奥・銭湯の裏の奥も歩ける', () => {
    const r = reachWith(3, ['p_boiler', 'p_drums']);
    expect(has(r, 'a21h_bath', [20, 16])).toBe(true);
    expect(has(r, 'a21h_yard', [12, 4])).toBe(true);
  });
});

// 段階332（docs/milestones/M3_explore_feel.md の 18-6）：通りを行き交う人
describe('新しい2-1 の通行人（段階332）', () => {
  it('12組の絵をどれも使い、絵は台帳にある。立つマスと歩く範囲は、その部屋の歩ける所（工場の中にはいない）', () => {
    const ids = new Set(ASSETS.map((a) => a.id));
    expect(new Set(A21_CROWD.map((c) => c.image)).size).toBe(12);
    for (const c of A21_CROWD) {
      expect(ids.has(c.image), c.image).toBe(true);
      expect(A21_REWORK_IMAGES).toContain(c.image);
      expect(c.room).not.toBe('a21h_factory');
      expect(walk(c.room, c.cell[0], c.cell[1]), `${c.image} ${c.room} ${c.cell}`).toBe(true);
      if (c.walk) for (let x = c.walk[0]; x <= c.walk[1]; x++) expect(walk(c.room, x, c.cell[1]), `${c.image} ${c.room} ${x},${c.cell[1]}`).toBe(true);
    }
  });

  it('歩く人は、同じ絵なら同じ向き（絵で確かめた向き。2026-12-08：主婦が後ろ向きに歩いていた）', () => {
    const face: Record<string, string> = { 'person.a21c_worker': 'right', 'person.a21c_delivery': 'right', 'person.a21c_housewife': 'left', 'person.a21c_bathgirl': 'left', 'person.a21c_mother': 'left' };
    for (const c of A21_CROWD.filter((x) => face[x.image] && x.walk)) expect(c.face, `${c.image} ${c.room}`).toBe(face[c.image]);
  });

  it('話せる人と同じマスには立たない', () => {
    for (const c of A21_CROWD.filter((x) => !x.walk)) expect(area.talkers.some((t) => t.room === c.room && t.cell[0] === c.cell[0] && t.cell[1] === c.cell[1]), c.image).toBe(false);
  });
});

describe('新しい2-1 の話せる人の二頭身（段階332）', () => {
  it('四角い穴のほかは、話せる人にみんな絵がある。絵は台帳にあり、読む絵に入っている', () => {
    const ids = new Set(ASSETS.map((a) => a.id));
    for (const t of area.talkers) {
      if (t.label === '四角い穴') continue;
      const art = A21_TALKER_ART[t.label ?? ''];
      expect(art, t.id).toBeTruthy();
      expect(ids.has(art), art).toBe(true);
      expect(A21_REWORK_IMAGES).toContain(art);
    }
  });
});

describe('新しい2-1 の思い出の一枚（段階332）', () => {
  const photos = area.gadgets!.filter((g) => g.kind === 'photo');
  it('4枚＋最後の一枚。最後の一枚は4枚そろえた後、3晩目の工場の中。どれも絵が台帳にあり、読む絵に入っている', () => {
    expect(photos.map((g) => g.id).sort()).toEqual(Object.keys(A21_PHOTO_ART).sort());
    const last = photos.find((g) => g.after)!;
    expect(last.id).toBe('m21_last');
    expect([...last.after!].sort()).toEqual(photos.filter((g) => !g.after).map((g) => g.id).sort());
    expect([last.room, last.night]).toEqual(['a21h_factory', 3]);
    const ids = new Set(ASSETS.map((a) => a.id));
    for (const img of Object.values(A21_PHOTO_ART)) {
      expect(ids.has(img), img).toBe(true);
      expect(A21_REWORK_IMAGES).toContain(img);
    }
  });

  it('どの写真も、出る晩に、仕掛けを解いた後の地図でとなりのマスまで歩いて行ける', () => {
    const s0 = startExplore(area);
    for (const g of photos) {
      const n = g.night ?? 1;
      const start = n === 1 ? undefined : (area.nights![n - 1].start as { room: string; cell: [number, number] });
      const flags = ['p_boiler', 'p_drums', ...photos.filter((x) => !x.after).map((x) => x.id)];
      const reach = reachableCells(gadgetArea(nightArea(area, n), { ...s0, flags: flags.filter((f) => f !== g.id) }, n), start);
      const [c, r] = g.cell;
      expect([[c, r - 1], [c + 1, r], [c, r + 1], [c - 1, r]].some(([x, y]) => reach[g.room!]?.has(`${x},${y}`)), g.id).toBe(true);
    }
  });
});

// 2026-12-09（開発者：氷はとけても残って見える）：地面の絵の氷は、とけた後に濡れた土の絵で隠す
describe('新しい2-1 のとけた水たまり', () => {
  it('凍った水たまりの扉ごとに、氷のマスを覆う濡れた土の絵があり、絵は台帳にある', () => {
    const ids = new Set(ASSETS.map((a) => a.id));
    for (const gate of (A21_REWORK.gates ?? []).filter((g) => g.look === 'ice')) {
      const art = A21_MELT_ART[gate.id];
      expect(art, gate.id).toBeDefined();
      expect(ids.has(art.image)).toBe(true);
      expect(A21_REWORK_IMAGES).toContain(art.image);
      for (const [c, r] of gate.cells) {
        expect(c >= art.x && c + 1 <= art.x + art.w, `${c},${r}`).toBe(true);
        expect(r >= art.y && r + 1 <= art.y + art.h, `${c},${r}`).toBe(true);
      }
    }
  });
});

describe('新しい2-1 を本番に（段階333）', () => {
  it('AREAS.a21 が新しい2-1。写真はみなライブラリの一覧にあり、最後の一枚だけが4枚そろえた人の一枚', () => {
    expect(AREAS.a21).toBe(area);
    expect(AREAS.a21.rooms[0].id).toBe('a21h_alley');
    const photos = area.gadgets!.filter((x) => x.kind === 'photo');
    expect(photos).toHaveLength(5);
    for (const g of photos) {
      const p = MEMORY_PHOTOS.find((x) => x.id === g.id);
      expect(p?.area, g.id).toBe('a21');
      expect(p?.image, g.id).toBe(A21_PHOTO_ART[g.id]);
    }
    expect(MEMORY_PHOTOS.filter((p) => p.area === 'a21' && p.secret).map((p) => p.id)).toEqual(['m21_last']);
    // 「いい仕事だ」の一言は、最後の一枚まで書かない
    for (const p of MEMORY_PHOTOS.filter((x) => x.area === 'a21' && !x.secret)) expect(`${p.caption}${p.story}${p.comment ?? ''}`, p.id).not.toContain('いい仕事');
  });

  it('前の 2-1 の部屋のセーブは、新しい2-1 の最初の部屋から。倒した砂嵐・開けた宝箱・コマは残す', () => {
    const old = { area: 'a21', room: 'factory_alley', cell: [8, 30], checkpoint: [8, 30], checkpointRoom: 'factory_alley', visited: ['factory_alley', 'bath_alley'], openedChests: [area.chests[0].id], defeated: [area.enemies[0].id], seen: [], cleared: false, koma: 2 };
    const got = normalizeExplore(area, old);
    expect(got?.room).toBe('a21h_alley');
    expect(got?.checkpointRoom).toBe('a21h_alley');
    expect(got?.defeated).toEqual([area.enemies[0].id]);
    expect(got?.openedChests).toEqual([area.chests[0].id]);
    expect(got?.koma).toBe(2);
  });

  it('どの晩も、仕掛けや写真の印を残したままでも、砂嵐の見回りの道がつながる（つながらないと画面が止まる）', () => {
    for (const n of [1, 2, 3]) {
      const a = gadgetArea(nightArea(area, n), startExplore(area), n);
      for (const e of a.enemies) {
        if (e.patrol.length < 2) continue;
        expect(patrolRoute(areaGrid(a, e.room), e.patrol).length, `${n}晩目 ${e.id}`).toBeGreaterThan(1);
      }
    }
  });
});
