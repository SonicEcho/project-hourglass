import { describe, expect, it } from 'vitest';
import { stokeCount, stokeSeq, startExplore, useGadget, type AreaGadget } from '../../src/core';
import { A21_REWORK } from '../../src/data';

// 2026-12-09（開発者：順番だけでは試せば解ける）：薪をくべる所（stoke）と、火を入れる所（fire）
describe('薪をくべて火を入れる仕掛け', () => {
  const area = { ...A21_REWORK, gadgets: [] as AreaGadget[] };
  const s0 = startExplore(area);
  const pot = (index: number, max?: number): AreaGadget => ({ id: `t_${index}`, cell: [0, 0], kind: 'stoke', group: 't', index, mark: '薪', label: `焚き口${index}`, done: '', ...(max ? { max } : {}) });
  const fire: AreaGadget = { id: 't_fire', cell: [0, 0], kind: 'fire', group: 't', answer: '010', mark: '火', label: '空気戸', need: 'ちがう', done: 'ついた' };

  it('くべた順を覚え、焚き口ごとの本数を数える。入る本数を超えるとくべられない', () => {
    let st = useGadget(area, s0, pot(0), [], [0, 0]).state;
    st = useGadget(area, st, pot(1), [], [0, 0]).state;
    expect(stokeSeq(st, 't')).toBe('01');
    expect(stokeCount(st, 't', 0)).toBe(1);
    const one = useGadget(area, st, pot(1, 1), [], [0, 0]);
    expect(one.text).toContain('もう薪が入らない');
    expect(stokeSeq(one.state, 't')).toBe('01');
  });

  it('火を入れると、答えと同じなら解け、ちがえば薪は燃え尽きる。解けた後はくべられない', () => {
    expect(useGadget(area, s0, fire, [], [0, 0]).text).toContain('まだ薪');
    const wrong = useGadget(area, useGadget(area, s0, pot(0), [], [0, 0]).state, fire, [], [0, 0]);
    expect(wrong.solved).toEqual([]);
    expect(wrong.text).toBe('ちがう');
    expect(stokeSeq(wrong.state, 't')).toBe('');
    const st = [0, 1, 0].reduce((x, i) => useGadget(area, x, pot(i), [], [0, 0]).state, s0);
    const ok = useGadget(area, st, fire, [], [0, 0]);
    expect(ok.solved).toEqual(['t']);
    expect(ok.state.flags).toContain('t');
    expect(stokeSeq(ok.state, 't')).toBe('');
    expect(useGadget(area, ok.state, pot(0), [], [0, 0]).text).toContain('もう火が回っている');
  });
});
