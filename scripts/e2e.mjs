// 通しの自動確認（段階20・23）。本物のブラウザで毎回確かめる。
// 使い方: npm run build の後に npm run e2e（dist/ を手元のサーバーで開き、Chromium で自動で遊ぶ）
// 流れ1（段階23・24・28。時間を返す画面では「返す」→「次へ」）: タイトル →「はじめる」→ プロローグの会話 → ページを開き直して「つづきから」で同じ場面から続く →
//   デバッグメニューの「次の出来事へ飛ばす」で、物語の流れを最後（つづく）まで1つずつ開く（仮の画面の「次へ」、日の扉も押す。屋台めぐりの計画表と、昼の日常の地図が出るか）。途中の探索の画面でも開き直して続き、縁日の BGM が流れることを確かめる。 物語の戦闘（段階40。カイの負け戦）は、ラウンドを進めて打ち切りの窓の「次へ」で続ける。
// 流れ2（段階20）: デバッグメニューの「試作の5戦を最初から」→ 戦闘1〜5（敵のHPを1にして「自動で1ラウンド戦う」）→ 結果。最後に縁日の試作で BGM が切り替わるかを見る。
// 初めての人向けの説明（段階30）は最初から全部見たことにして通し、最後に、見た説明を忘れると星図で説明が出ることを確かめる。
// エラーが出る・途中で止まる・思った画面にならない時は失敗（終了コード1）にする。失敗した時の画面は e2e-failure.png に残す
import { readFileSync } from 'node:fs';
import { chromium } from 'playwright';
import { preview } from 'vite';

/** 物語の流れの出来事の数の上限（無限に回らないように） */
const MAX_EVENTS = 280;
const step = (msg) => console.log(`- ${msg}`);

const server = await preview({ preview: { port: 4173, strictPort: false }, logLevel: 'warn' });
const base = server.resolvedUrls.local[0];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
const errors = [];
page.on('pageerror', (e) => errors.push(`pageerror: ${e.message}`));
page.on('console', (m) => {
  if (m.type() === 'error') errors.push(`console.error: ${m.text()}`);
});

/** 条件が合うまで待つ。合わなければ失敗 */
async function until(what, fn, timeout = 15000) {
  const end = Date.now() + timeout;
  for (;;) {
    const v = await fn();
    if (v) return v;
    if (errors.length > 0) throw new Error(`${what} を待つ間にエラー：\n${errors.join('\n')}`);
    if (Date.now() > end) throw new Error(`${what} にならなかった（${timeout / 1000}秒）`);
    await page.waitForTimeout(150);
  }
}

const findText = (pattern) => page.evaluate((p) => window.__restopia.findText(p), pattern);
const scenes = () => page.evaluate(() => window.__restopia?.scenes() ?? []);
// タイトルは、ページを開き直した直後に、台帳の絵をまとめて読み込んでから出る（立ち絵が増えて、遅い環境では15秒を超える。2026-10-19）
// タイトルが出るまでと、最初の「はじめる」の後（絵を全部読み終えるまで「絵を読み込んでいます」で待つ。段階69）は長く待つ。
// 「はじめる」から会話まで、手元でも 9〜18 秒かかり、15 秒では CI で間に合わないことがあった（2026-10-22）
const waitScene = (key, timeout) => until(`画面「${key}」`, async () => (await scenes()).includes(key), timeout ?? (key === 'Title' ? 60000 : undefined));

/** 390×844 の座標を、ページの座標にしてタップする */
async function tapAt(x, y) {
  const box = await page.locator('#game canvas').boundingBox();
  await page.mouse.click(box.x + (x / 390) * box.width, box.y + (y / 844) * box.height);
}

/** 画面に出ている文字（正規表現）をタップする */
async function tap(pattern) {
  const t = await until(`「${pattern}」が出る`, () => findText(pattern));
  await tapAt(t.x, t.y);
  return t.text;
}

/** デバッグメニューを開いて、ボタンを押す（index は同じ文字のボタンが複数ある時の何番目か） */
async function debugButton(label, index = 0) {
  await page.getByText('DBG', { exact: true }).click();
  // あまり使わないボタンは、折りたたんだ見出しの中にある（段階92）
  await page.evaluate(() => document.querySelectorAll('details').forEach((d) => (d.open = true)));
  await page.locator('button', { hasText: label }).nth(index).click();
}
async function closeDebugMenu() {
  const close = page.getByRole('button', { name: '閉じる', exact: true });
  if (await close.isVisible()) await close.click();
}

/** 照らす説明（新しい戦闘の「タップで次へ」）が出ていれば、閉じるまで進める */
async function skipCoach() {
  for (let i = 0; i < 12 && (await findText('タップで次へ')); i++) {
    await tapAt(195, 420);
    await page.waitForTimeout(300);
  }
}

/** 今の戦闘に勝つ（段階192：新しい戦闘）：敵の HP を1にしてから、考える方針で1ラウンドずつ戦う */
async function winBattle() {
  await waitScene('ChainBattle');
  await page.waitForTimeout(800);
  // 1ラウンドの再生には数秒かかる。再生中の頼みは受け付けられないので、勝つまで頼み続ける
  for (let round = 0; round < 120; round++) {
    if (await findText('^CLEAR!$')) return;
    if (await findText('^GAME OVER$')) throw new Error('戦闘に負けた');
    await skipCoach();
    await page.evaluate(() => {
      const sc = window.__restopia.scene('ChainBattle');
      for (const e of sc.s.enemies) if (e.hp > 1) e.hp = 1;
      sc.autoRound();
    });
    await page.waitForTimeout(1000);
  }
  await until('「CLEAR!」', () => findText('^CLEAR!$'), 60000);
}


// 初めての人向けの説明（段階30）は、流れの途中で窓が出て止まらないよう、最初から全部見たことにしておく（最後に1つだけ出ることを確かめる）
const TIP_IDS = [
  ...[...readFileSync(new URL('../src/data/tips.ts', import.meta.url), 'utf8').matchAll(/id: '([a-z_]+)'/g)].map((m) => m[1]),
  // 段階236：画面の照らす案内（説明と同じ記録を使う）
  ...[...readFileSync(new URL('../src/data/screenCoach.ts', import.meta.url), 'utf8').matchAll(/^ {2}([a-z_]+): \[$/gm)].map((m) => m[1]),
];
await page.addInitScript((ids) => {
  if (localStorage.getItem('restopia.tips') === null) localStorage.setItem('restopia.tips', JSON.stringify(ids));
}, TIP_IDS);

let failed = false;
try {
  step('タイトルを開く');
  await page.goto(`${base}?debug=1&seed=1`);
  await waitScene('Title');
  await tap('^はじめる$');
  await waitScene('Dialogue', 60000);
  // BGM は初めて流す時に読むので、少し待つ（2026-10-11）
  await until('タイトルの BGM', async () => (await page.evaluate(() => window.__restopia.bgm())) === 'bgm.title');
  // 「はじめる」で曲を全部ダウンロードして端末にしまう（2026-10-11）
  const BGM_COUNT = [...readFileSync(new URL('../src/data/assets.ts', import.meta.url), 'utf8').matchAll(/Bgm\(\s*'bgm\./g)].length;
  const stored = await page.evaluate(async () => (await (await caches.open('restopia-bgm')).keys()).length);
  if (stored !== BGM_COUNT) throw new Error(`端末にしまった曲が ${stored} 曲（台帳は ${BGM_COUNT} 曲）`);
  step('プロローグの会話が始まった');
  for (let i = 0; i < 3; i++) {
    await tapAt(195, 650);
    await page.waitForTimeout(300);
  }

  step('ページを開き直して「つづきから」で同じ場面から');
  await page.reload();
  await waitScene('Title');
  await until('「つづきから」の下にプロローグの場面', () => findText('プロローグ：参道の入口'));
  await tap('^つづきから$');
  // 開き直すと絵を全部読み直すので、「はじめる」と同じく長く待つ（絵が増えて 15 秒では足りなくなった。2026-10-31）
  await waitScene('Dialogue', 60000);

  step('物語の流れを最後（つづく）まで開く');
  let reloaded = false;
  let sawPlan = false;
  let sawMap = false;
  let sawReturn = false;
  let sawCutoff = false;
  for (let i = 0; ; i++) {
    if (i > MAX_EVENTS) throw new Error('物語の流れが終わらない');
    // 段階148：場面の絵がそろうまで「絵を読み込んでいます」が出る（出来事をどんどん飛ばすと、裏の読み込みが追いつかない）。消えるのを待ってから見る
    await until('絵を読み終える', async () => !(await findText('^絵を読み込んでいます$')), 60000);
    if (await findText('^つづく$')) break;
    if (await findText('^けいかくひょう$')) sawPlan = true;
    if (await findText('^どこへ行く？$')) sawMap = true;
    if (!reloaded && (await scenes()).includes('Explore')) {
      // 探索の途中でも、開き直して続くか（段階25）
      await until('探索の地図の名前', () => findText('^1-1「金魚の名前」$'));
      await page.reload();
      await waitScene('Title');
      await until('「つづきから」の下に探索の出来事', () => findText('縁日の1晩目'));
      await tap('^つづきから$');
      await waitScene('Explore', 60000);
      await until('縁日の BGM', async () => (await page.evaluate(() => window.__restopia.bgm())) === 'bgm.festival');
      reloaded = true;
      await debugButton('次の出来事へ飛ばす');
    } else if ((await scenes()).includes('Return')) {
      // 時間を返す画面（段階28）：「返す」→ 演出 →「次へ」
      await tap('^返す$');
      // 記憶の再生はタップで早送りできる。CI の遅い環境では画面の時間がゆっくり進み、15秒では「次へ」が出ないことがある（2026-10-18）
      await page.waitForTimeout(600);
      await tapAt(195, 400);
      // 2026-12-03：返す画面の後ろで探索の敵に追いつかれて戦闘が出た時（CI の遅い環境で 2026-11-27 に止まった）は、次の出来事へ飛ばす
      const next = await until('「^次へ$」が出る（返す演出の後）', async () => (await findText('^次へ$')) ?? ((await scenes()).includes('ChainBattle') ? 'battle' : null), 45000);
      if (next === 'battle') await debugButton('次の出来事へ飛ばす');
      else await tapAt(next.x, next.y);
      sawReturn = true;
    } else if ((await scenes()).includes('ChainBattle') && (await page.evaluate(() => window.__restopia.scene('ChainBattle').areaBattle?.id)) !== 'a23_kai') {
      // 探索の敵に追いつかれて始まった戦闘（段階59から追ってくる敵がいる。探索を飛ばす前に、遅い環境では追いつかれることがある）：次の出来事へ飛ばす
      await debugButton('次の出来事へ飛ばす');
    } else if ((await scenes()).includes('ChainBattle')) {
      // 物語の戦闘（段階40。カイの負け戦）：ラウンドを進めると打ち切りの窓が出て、「次へ」で話の続きへ（段階192：新しい戦闘）
      // 1ラウンドの再生には数秒かかる。再生中の頼みは受け付けられないので、打ち切りの窓が出るまで頼み続ける
      for (let k = 0; k < 120 && !(await findText('動きが、見えない')); k++) {
        await skipCoach();
        await page.evaluate(() => window.__restopia.scene('ChainBattle').autoRound());
        await page.waitForTimeout(1000);
      }
      await until('打ち切りの窓', () => findText('動きが、見えない'), 60000);
      await tap('^次へ ▶$');
      sawCutoff = true;
    } else if (await findText('^\\d日目$')) {
      await page.waitForTimeout(700);
      await tapAt(195, 422);
    } else {
      await debugButton('次の出来事へ飛ばす');
    }
    await page.waitForTimeout(500);
    await until('流れの画面か会話の画面', async () => {
      const s = await scenes();
      return s.includes('Flow') || s.includes('Dialogue') || s.includes('Daily') || s.includes('Explore') || s.includes('Return') || s.includes('ChainBattle');
    });
  }
  if (!sawCutoff) throw new Error('カイの負け戦の打ち切りが出なかった');
  if (!reloaded) throw new Error('探索の画面が出なかった');
  if (!sawReturn) throw new Error('時間を返す画面が出なかった');
  if (!sawPlan) throw new Error('屋台めぐりの「けいかくひょう」が出なかった');
  if (!sawMap) throw new Error('昼の日常の地図が出なかった');

  step('遊んだ記録の画面（段階32b）');
  await tap('^遊んだ記録を見る$');
  await waitScene('PlayLog');
  await until('一番先が「つづく」', () => findText('一番先：つづく\n'));
  await until('はじめた回数と、つづくまで着いた回数', () => findText('はじめから　1回　　「つづく」まで　1回'));
  await tap('^戻る$');
  await until('「つづく」の画面に戻る', () => findText('^つづく$'));
  await tap('^タイトルへ$');
  await waitScene('Title');
  // タイトルの音量・説明・記録・クレジットは「オプション」にまとめた（段階32b 調整3）
  await tap('^オプション$');
  await until('オプションの窓', () => findText('^BGM$'));
  await tap('^遊んだ記録$');
  await waitScene('PlayLog');
  await tap('^戻る$');
  await waitScene('Title');

  step('縁日の試作で BGM が切り替わる');
  await debugButton('試作：縁日のマップを歩く');
  await waitScene('ProtoExplore');
  await until('縁日の BGM', async () => (await page.evaluate(() => window.__restopia.bgm())) === 'bgm.festival');

  step('見た説明を忘れると、星図を開いた時に説明が出る');
  await page.evaluate(() => localStorage.setItem('restopia.tips', '[]'));
  await page.goto(`${base}?debug=1&seed=1`);
  await waitScene('Title');
  await page.evaluate(() => window.__restopia.start('Growth', {}));
  await waitScene('Growth');
  // 段階236：育成の画面の説明も、戦闘と同じ照らす案内（タップで次へ）
  await until('星図の説明', () => findText('タップで次へ'));
  await skipCoach();
  await until('説明が閉じる', async () => !(await findText('タップで次へ')));

  step('探索で説明が出ても固まらない（窓が見えて、閉じたら歩ける）');
  await page.evaluate(() => window.__restopia.start('Explore', { area: 'a11' }));
  await waitScene('Explore');
  // 説明の窓が見えるまで出てくる（2026-10-13 の直し。窓の出る動きまで止めていて、見えない窓で後ろを押せなくなっていた）
  // 段階236：探索の説明も、戦闘と同じ照らす案内（タップで次へ）
  for (let i = 0; i < 4; i++) {
    await until('探索の説明', () => findText('タップで次へ'));
    // 案内（いちばん手前の入れ物）がすき通ったままでなく、ちゃんと見えるまで出てくる
    await until('探索の説明が見える', () =>
      page.evaluate(() => window.__restopia.scene('Explore').children.list.some((o) => o.depth === 900 && o.active && o.alpha > 0.9)),
    3000);
    await skipCoach();
    await page.waitForTimeout(500);
    if (!(await findText('タップで次へ'))) break;
  }
  await until('説明が閉じる', async () => !(await findText('タップで次へ')));
  const hero = () => page.evaluate(() => { const s = window.__restopia.scene('Explore'); return [s.player.x, s.player.y]; });
  const before = await hero();
  await tapAt(195, 600);
  await until('仲間が歩く', async () => { const now = await hero(); return now[0] !== before[0] || now[1] !== before[1]; }, 5000);
  // 2026-12-03：見た説明を忘れたままだと、この後の拠点などで初めての案内が少し遅れて出て、ボタンを押す前に重なる（CI の遅い環境で、拠点の「星図」が押せずに止まっていた）。
  // 説明が出ることはここまでで確かめたので、全部見たことに戻す
  await page.evaluate((ids) => localStorage.setItem('restopia.tips', JSON.stringify(ids)), TIP_IDS);

  step('探索の戦闘に勝って、すぐ会話になる時も縁日の曲に戻る');
  const back = { key: 'Explore', data: { area: 'a11', won: undefined, lost: true, seen: undefined } };
  await page.evaluate((b) => window.__restopia.start('ChainBattle', { encounter: { battle: 'a11_storm1', win: b, lose: b } }), back);
  await until('戦闘の BGM', async () => (await page.evaluate(() => window.__restopia.bgm())) === 'bgm.battle');
  // 1回目に勝つと「最初のコマ」の会話になる
  await page.evaluate(() => window.__restopia.start('Explore', { area: 'a11', won: 'a11_e_plaza', lost: undefined, seen: undefined }));
  await waitScene('Dialogue');
  await until('会話で縁日の BGM', async () => (await page.evaluate(() => window.__restopia.bgm())) === 'bgm.festival');

  step('戦闘の途中で閉じても、「つづきから」でその戦闘の始めから（段階44）');
  // 段階192：ポーチ（段階51）は古い戦闘だけの物なので、確かめを外した。ポーチを満たすボタンが周回を始めていたので、代わりに出来事へ飛んで周回を始める（保存されるように）
  await page.getByText('DBG', { exact: true }).click();
  await page.locator('#debug-event').selectOption('d6_free');
  await page.locator('#debug-tier').selectOption('keep');
  await page.locator('button', { hasText: 'の出来事へ飛ぶ' }).click();
  await waitScene('Daily');
  await page.evaluate((b) => window.__restopia.start('ChainBattle', { encounter: { battle: 'a11_storm2', win: b, lose: b } }), back);
  await waitScene('ChainBattle');
  await page.waitForTimeout(800);
  await page.reload();
  await waitScene('Title');
  await until('「つづきから」の下に戦闘の途中', () => findText('（砂嵐の途中）'));
  await tap('^つづきから$');
  await waitScene('ChainBattle', 60000);
  if ((await page.evaluate(() => window.__restopia.scene('ChainBattle').areaBattle.id)) !== 'a11_storm2') throw new Error('別の戦闘に戻った');
  await winBattle();

  step('レストピアの拠点（段階50）と砂の底（段階213）・交換所（段階52）・落とし物（段階53・220）：昼の時計屋から拠点に入り、星図・交換所を開いて戻り、落とし物を受け、砂の底で声のかけらをそろえ、砂嵐に勝っても潜り続け、落とし物を届け、拠点から時計屋へ戻っても昼の回数は減らない');
  const skipTips = async () => {
    for (let i = 0; i < 6 && (await findText('^はじめての説明$')); i++) {
      await tap('^わかった$');
      await page.waitForTimeout(400);
    }
    // 段階236：照らす案内（タップで次へ）
    await skipCoach();
  };
  await page.getByText('DBG', { exact: true }).click();
  await page.locator('#debug-event').selectOption('d6_free');
  await page.locator('#debug-tier').selectOption('keep');
  await page.locator('button', { hasText: 'の出来事へ飛ぶ' }).click();
  await waitScene('Daily');
  await skipTips();
  await tap('^時計屋$');
  await until('拠点の印', () => findText('^時計屋の奥へ（レストピア）$'));
  await tapAt(195, 660);
  // 初めて入ると、拠点の会話（自分たちの記憶の棚）を先に見る。デバッグ中は早送りで最後まで進む
  await waitScene('Dialogue');
  await tap('^早送り$');
  // 段階202：会話を進めるタップは左の端で（拠点が出た瞬間に押すと、拠点の「落とし物の棚」に当たることがあった）
  for (let i = 0; i < 40 && !(await scenes()).includes('Hub'); i++) {
    await tapAt(12, 420);
    await page.waitForTimeout(300);
  }
  await waitScene('Hub');
  await skipTips();
  // 拠点から星図を開き、「レストピアへ戻る」で拠点に戻る。案内やタイルの出てくる動きに当たって開かない時は、案内を閉じて押し直す（2026-12-03）
  for (let k = 0; k < 4 && !(await scenes()).includes('Growth'); k++) {
    await page.waitForTimeout(600);
    await skipTips();
    await tap('^星図$').catch(() => {});
    await page.waitForTimeout(1500);
  }
  await waitScene('Growth');
  await skipTips();
  // 段階202：落とし物の棚の出てくる動きの途中で押すと届かないことがあるので、拠点に戻るまで押し直す
  for (let k = 0; k < 3 && !(await scenes()).includes('Hub'); k++) {
    await tap('^レストピアへ戻る$').catch(() => {});
    await page.waitForTimeout(1500);
  }
  await waitScene('Hub');
  // 交換所（段階52）：初めてはペトラの会話。ギアは欠片で1回だけ交換できる
  await tap('^交換所$');
  await waitScene('Dialogue');
  await tap('^早送り$');
  for (let i = 0; i < 40 && !(await scenes()).includes('Exchange'); i++) {
    await tapAt(195, 650);
    await page.waitForTimeout(300);
  }
  await waitScene('Exchange');
  // 段階100c：交換所を初めて開くと、ペトラから時分解を教わり、武器の画面に時分解が出る（セーブの物語の変数に覚える）。
  // ここまでの育ち具合を引き継いでいるので、先に刻印がいっぱいになって出ていることもある。その時は説明の窓は出ない
  await until('時分解が出た印', () => page.evaluate(() => (localStorage.getItem('restopia.save.auto') ?? '').includes('"武器:時分解":"1"')));
  await page.waitForTimeout(800);
  await skipTips();
  await debugButton('記憶の欠片を10個ずつもらう');
  await closeDebugMenu();
  // 段階204：ポーチの札（消費アイテム）はなくした。ギアの札を押して描き直す（もらった欠片の数を、見出しの右に出す。段階231）
  await tap('^ギア$');
  await until('欠片が40', () => findText('^4\\d$'));
  await tap('^MPギア$');
  await tap('^交換する$');
  await until('交換した印', () => findText('^交換しました$'));
  await tap('^MPギア$');
  await until('2回目はできない', () => findText('もう交換しました'));
  // 段階202：落とし物の棚の出てくる動きの途中で押すと届かないことがあるので、拠点に戻るまで押し直す
  for (let k = 0; k < 3 && !(await scenes()).includes('Hub'); k++) {
    await tap('^レストピアへ戻る$').catch(() => {});
    await page.waitForTimeout(1500);
  }
  await waitScene('Hub');
  // 落とし物（段階53）：初めては棚の会話。1-1 の「金魚のヘアピン」を受ける
  await tap('^落とし物$');
  await waitScene('Dialogue');
  await tap('^早送り$');
  for (let i = 0; i < 40 && !(await scenes()).includes('Lost'); i++) {
    await tapAt(195, 650);
    await page.waitForTimeout(300);
  }
  await waitScene('Lost');
  await page.waitForTimeout(800);
  await skipTips();
  await tap('^金魚のヘアピン');
  await tap('^受ける$');
  await until('受けた', () => findText('^声をたどる$'));
  // 段階202：落とし物の棚の出てくる動きの途中で押すと届かないことがあるので、拠点に戻るまで押し直す
  for (let k = 0; k < 3 && !(await scenes()).includes('Hub'); k++) {
    await tap('^レストピアへ戻る$').catch(() => {});
    await page.waitForTimeout(1500);
  }
  await waitScene('Hub');
  // 段階213 で狩り（記憶をたどる）を外したので、砂の底で依頼の声のかけらをたどる（段階220）
  await tap('^砂の底へ$');
  await waitScene('SandBottom');
  await until('誰が掘る？', () => findText('^誰が掘る？$'));
  await page.waitForTimeout(600);
  await skipTips();
  await tap('^ハルト$');
  await page.waitForTimeout(600);
  // 持っている道具があれば、持ち込む道具を選ぶ画面が出る（選ばずに潜る）
  if (await findText('^潜る$')) await tap('^潜る$');
  const digging = () => page.evaluate(() => { const sc = window.__restopia.scene('SandBottom'); return !!sc && !!sc.s && !sc.overlay; });
  await until('潜った', digging);
  await page.waitForTimeout(800);
  await skipTips();
  // 十字のボタンの「下」で1マス掘る
  const steps = () => page.evaluate(() => window.__restopia.scene('SandBottom').s.steps);
  const stepsBefore = await steps();
  await tapAt(272, 804);
  await until('掘って進んだ', async () => (await steps()) > stepsBefore, 5000);
  // 声のかけらを3つ掘り当てる（掘り当てたのと同じ処理）。毎回、写しの声の場面を見てから砂の底へ戻る
  for (let n = 1; n <= 3; n++) {
    await until(`かけら${n}の前`, digging);
    await page.evaluate(() => window.__restopia.scene('SandBottom').takeRelicAt(0, 'lost:a11_hairpin'));
    await waitScene('Dialogue');
    await tap('^早送り$');
    for (let i = 0; i < 40 && !(await scenes()).includes('SandBottom'); i++) {
      await tapAt(195, 650);
      await page.waitForTimeout(300);
    }
    await waitScene('SandBottom');
  }
  await until('声がそろった', () => page.evaluate(() => (localStorage.getItem('restopia.save.auto') ?? '').includes('"落とし物の声:a11_hairpin":"3"')));
  // 砂の底の砂嵐に勝つと、砂の底へ戻って続く（HP・MP は持ち越す）
  await until('かけらの後', digging);
  await page.evaluate(() => {
    const sc = window.__restopia.scene('SandBottom');
    const layer = sc.def.layers.find((l) => l.battles.length > 0);
    sc.fight('roamer', -1, layer.battles[0]);
  });
  await winBattle();
  await page.waitForTimeout(800);
  await skipTips();
  await tap('^砂の底へ戻る ▶$');
  await waitScene('SandBottom');
  await until('戦った後も潜っている', digging);
  // 地上へ戻って、拾った物を受け取る
  await page.evaluate(() => window.__restopia.scene('SandBottom').goBack());
  if (await findText('^それでも戻る$')) await tap('^それでも戻る$');
  await tap('^受け取る$');
  await waitScene('Hub');
  // 声がそろった落とし物を、棚から届ける（ゆうまに会う会話の後、ごほうび）
  await tap('^落とし物$');
  await waitScene('Lost');
  await page.waitForTimeout(800);
  await skipTips();
  await tap('^金魚のヘアピン');
  await tap('^届ける$');
  await waitScene('Dialogue');
  await tap('^早送り$');
  for (let i = 0; i < 40 && !(await scenes()).includes('Lost'); i++) {
    await tapAt(195, 650);
    await page.waitForTimeout(300);
  }
  await waitScene('Lost');
  await until('届けた', () => findText('^届けました'));
  // 段階202：落とし物の棚の出てくる動きの途中で押すと届かないことがあるので、拠点に戻るまで押し直す
  for (let k = 0; k < 3 && !(await scenes()).includes('Hub'); k++) {
    await tap('^レストピアへ戻る$').catch(() => {});
    await page.waitForTimeout(1500);
  }
  await waitScene('Hub');
  await tap('^時計屋へ戻る$');
  await waitScene('Daily');
  await until('昼の回数が減っていない', () => findText('^あと 2$'));

  step('確認を楽にする（段階92）：育ち具合で飛び、メモを書き、飛ぶ前のセーブに戻す');
  page.on('dialog', (d) => void d.accept());
  // 飛ぶ前のセーブは、最初に飛んだ時の1つだけ取っておく（何度飛んでも、本番のセーブに戻れる）。この確認の前にも飛んでいるので、それに戻る
  const dayBefore = await page.evaluate(() => JSON.parse(localStorage.getItem('restopia.save.beforeJump') ?? localStorage.getItem('restopia.save.auto')).run.progress.day);
  await page.getByText('DBG', { exact: true }).click();
  await page.locator('#debug-event').selectOption('a3s_enter');
  await page.locator('#debug-tier').selectOption('normal');
  await page.locator('button', { hasText: 'の出来事へ飛ぶ' }).click();
  await page.getByText(/^育ち具合：ふつう（7区画を通した/).waitFor({ timeout: 60000 });
  const jumped = await page.evaluate(() => JSON.parse(localStorage.getItem('restopia.save.auto')).run);
  if (jumped.event !== 'a3s_enter' || (jumped.armory.weapons.hero.path?.length ?? 0) < 2) throw new Error(`育ち具合で飛べていない（${jumped.event}）`);
  await page.getByText('メモ', { exact: true }).click();
  await page.getByText('手応え', { exact: true }).click();
  await page.locator('#memo-text').fill('通しの自動確認のメモ');
  await page.getByText('書いて閉じる', { exact: true }).click();
  const memos = await page.evaluate(() => JSON.parse(localStorage.getItem('restopia.memos')));
  if (memos.length !== 1 || memos[0].kind !== '手応え' || memos[0].place.event !== 'a3s_enter') throw new Error(`メモが残っていない：${JSON.stringify(memos)}`);
  await page.getByText('DBG', { exact: true }).click();
  await page.locator('button', { hasText: '飛ぶ前のセーブに戻す' }).click();
  await waitScene('Title');
  const restored = await page.evaluate(() => JSON.parse(localStorage.getItem('restopia.save.auto')).run.progress.day);
  if (restored !== dayBefore) throw new Error(`飛ぶ前のセーブに戻っていない（${restored}日目。飛ぶ前は${dayBefore}日目）`);
  if (await page.evaluate(() => localStorage.getItem('restopia.save.beforeJump')) !== null) throw new Error('戻した後も、飛ぶ前のセーブが残っている');

  if (errors.length > 0) throw new Error(errors.join('\n'));
  console.log('通しの自動確認：成功');
} catch (e) {
  failed = true;
  console.error(`通しの自動確認：失敗\n${e instanceof Error ? e.message : e}`);
  if (errors.length > 0) console.error(`ページのエラー：\n${errors.slice(0, 5).join('\n')}`);
  await page.screenshot({ path: 'e2e-failure.png' }).catch(() => {});
} finally {
  await browser.close();
  await server.close();
}
process.exit(failed ? 1 : 0);
