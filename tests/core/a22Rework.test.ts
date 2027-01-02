import { describe, expect, it } from 'vitest';
import { areaGrid, checkArea, isWalkable, reachableCells } from '../../src/core';
import { A22_CURTAIN_GAPS, A22_DECOR, A22_REWORK, A22_REWORK_IMAGES, AREAS, ASSETS, ROOM_NAMES } from '../../src/data';

// 段階336（docs/milestones/M3_explore_feel.md の 19-3）：新しい2-2 の6部屋（形と見た目だけ）
const area = A22_REWORK;
const reach = reachableCells(area);
const walk = (room: string, c: number, r: number) => isWalkable(areaGrid(area, room), [c, r]);

describe('新しい2-2 の6部屋（段階336）', () => {
  it('書き間違いがない。6部屋で、どれにも名前がある。今の 2-2（AREAS.a22）は変えない', () => {
    expect(checkArea(area)).toEqual([]);
    expect(area.id).toBe('a22');
    expect(area.rooms.map((r) => r.id)).toEqual(['a22h_gate', 'a22h_court', 'a22h_bikes', 'a22h_corridor', 'a22h_class', 'a22h_gym']);
    for (const r of area.rooms) expect(ROOM_NAMES[r.id]).toBeTruthy();
    expect(AREAS.a22.rooms[0].id).toBe('school_gate');
  });

  it('どの部屋も 24×24', () => {
    for (const r of area.rooms) {
      expect(r.layout.length).toBe(24);
      for (const line of r.layout) expect(line.length).toBe(24);
    }
  });

  it('校門の前庭から、6部屋すべてに歩いて行ける', () => {
    for (const r of area.rooms) expect(reach[r.id]?.size ?? 0, r.id).toBeGreaterThan(20);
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

  it('校門の前庭：アーチの下（9〜14 列）はくぐれ、左右は塀でふさがる。花壇は通れない', () => {
    for (const c of [9, 11, 14]) for (const r of [17, 18]) expect(walk('a22h_gate', c, r)).toBe(true);
    for (const c of [3, 20]) expect(walk('a22h_gate', c, 18)).toBe(false);
    expect(walk('a22h_gate', 1, 7)).toBe(false);
    expect(walk('a22h_gate', 6, 11)).toBe(false);
  });

  it('お化け屋敷の教室：暗幕の壁は通れず、すき間（今はあいている）は通れる。すき間を通れば迷路の部屋すべてに行ける', () => {
    for (const [c, r] of [[8, 3], [8, 7], [2, 9], [10, 9], [16, 4], [10, 15], [12, 16]]) expect(walk('a22h_class', c, r), `${c},${r}`).toBe(false);
    for (const [c, r] of A22_CURTAIN_GAPS) expect(walk('a22h_class', c, r), `${c},${r}`).toBe(true);
    for (const [c, r] of [[3, 4], [12, 4], [20, 4], [3, 18], [18, 18]]) expect(reach.a22h_class.has(`${c},${r}`), `${c},${r}`).toBe(true);
  });

  it('体育館：ぬしはステージの前の歩ける所にいる', () => {
    expect(area.boss.room).toBe('a22h_gym');
    expect(reach.a22h_gym.has(`${area.boss.cell[0]},${area.boss.cell[1]}`)).toBe(true);
  });

  it('昼の部屋なので、影は物の真下だけ（段階336b）。2-1 は夕方の伸びる影のまま', () => {
    for (const r of area.rooms) expect(r.shadows).toBe('under');
    for (const r of AREAS.a21.rooms) expect(r.shadows).toBe(true);
  });

  it('小物は人の背丈に合わせた大きさ（段階336b）：机・ベンチ・自販機などは絵の幅 2 マスまで', () => {
    const small = ['a22s_breaker', 'a22s_light', 'a22s_board', 'a22k_bench', 'a22k_vending', 'a22k_stands', 'a22k_shoes', 'a22k_plant', 'a22k_signs', 'a22h_reception', 'a22h_ghost', 'a22h_props', 'a22g_speakers', 'a22g_mats'];
    for (const r of area.rooms) for (const p of r.parts ?? []) if (small.includes(p.part)) expect(p.sw ?? p.w, `${r.id} ${p.part}`).toBeLessThanOrEqual(2);
  });

  it('奥へ向かう暗幕の壁は、天板が奥へ続く形の組み立てた絵（段階336d）。机を上へ積み上げた縦向きの絵は使わない', () => {
    const parts = area.rooms.find((r) => r.id === 'a22h_class')!.parts ?? [];
    expect(parts.some((p) => p.part === 'a22h_curtain_side')).toBe(false);
    for (const p of parts.filter((p) => p.part.startsWith('a22h_curtain_col'))) expect(p.part).toBe(`a22h_curtain_col${p.d}`);
  });

  it('読む絵がすべて台帳にある', () => {
    const ids = new Set(ASSETS.map((a) => a.id));
    for (const id of A22_REWORK_IMAGES) expect(ids.has(id), id).toBe(true);
    expect(A22_DECOR.every((d) => area.rooms.some((r) => r.id === d.room))).toBe(true);
  });

  it('影ごと届いたパイプいすは、足もとの影を重ねない印が付いている（2027-01-02）', () => {
    const gym = A22_REWORK.rooms.find((r) => r.id === 'a22h_gym')!;
    const chairs = (gym.parts ?? []).filter((p) => p.part.startsWith('a22g_row'));
    expect(chairs.length).toBe(10);
    expect(chairs.every((p) => p.ownShadow)).toBe(true);
  });
});
