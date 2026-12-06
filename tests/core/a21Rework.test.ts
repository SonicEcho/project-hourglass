import { describe, expect, it } from 'vitest';
import { areaGrid, checkArea, isWalkable, partCells, reachableCells } from '../../src/core';
import { A21_DECOR, A21_REWORK, A21_REWORK_IMAGES, AREAS, ASSETS, ROOM_NAMES } from '../../src/data';

// 段階329（docs/milestones/M3_explore_feel.md の 18-3）：新しい2-1 の6部屋（形と見た目だけ）
const area = A21_REWORK;
const reach = reachableCells(area);
const walk = (room: string, c: number, r: number) => isWalkable(areaGrid(area, room), [c, r]);

describe('新しい2-1 の6部屋（段階329）', () => {
  it('書き間違いがない。6部屋で、どれにも名前がある。今の 2-1（AREAS.a21）は変えない', () => {
    expect(checkArea(area)).toEqual([]);
    expect(area.id).toBe('a21');
    expect(area.rooms.map((r) => r.id)).toEqual(['a21h_alley', 'a21h_sento', 'a21h_bath', 'a21h_yard', 'a21h_gate', 'a21h_factory']);
    for (const r of area.rooms) expect(ROOM_NAMES[r.id]).toBeTruthy();
    expect(AREAS.a21.rooms[0].id).toBe('factory_alley');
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
