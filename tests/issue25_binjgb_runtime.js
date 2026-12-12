/* Deterministic DMG runtime verification for the approved fixed-puzzle deck.
 * Input is exclusively through binjgb's joypad API; no ROM/RAM state is written.
 */
const fs = require('fs');
const vm = require('vm');

const root = process.cwd();
const romPath = process.argv[2] || 'build/pocket-sweeper.gb';
const puzzles = JSON.parse(fs.readFileSync('assets/puzzles.json', 'utf8')).puzzles;
const sym = {};
for (const line of fs.readFileSync(process.env.POCKET_SWEEPER_SYM || 'obj/pocket-sweeper.sym', 'utf8').split(/\r?\n/)) {
  const m = line.match(/^[0-9a-fA-F]{2}:([0-9a-fA-F]{4}) (\w+)$/);
  if (m) sym[m[2]] = parseInt(m[1], 16);
}
const need = ['wBoard', 'wBoardWidth', 'wBoardHeight', 'wMineCount', 'wMinesPlaced',
  'wPuzzleSelect', 'wPuzzleNumber', 'wPuzzleLastStarted', 'wPuzzleSelectStageRow',
  'wGameOver', 'wGameClear', 'wGameTitle', 'wGameTitleStageRow',
  'wGamePaused', 'wGamePauseStageRow',
  'wGamePlayfieldStageRow', 'wGameDrawHead', 'wGameDrawTail',
  'wBoardBgX', 'wBoardBgY', 'wCursorX', 'wCursorY'];
for (const name of need) if (!(name in sym)) throw new Error(`missing symbol ${name}`);

const source = fs.readFileSync('web/vendor/binjgb.js', 'utf8') + '\nmodule.exports = Binjgb;';
const sandbox = { module: { exports: {} }, exports: {}, console, WebAssembly, Uint8Array,
  ArrayBuffer, TextDecoder, setTimeout };
vm.runInNewContext(source, sandbox, { filename: 'binjgb.js' });
const Binjgb = sandbox.module.exports;

function expected(puzzle) {
  const mines = new Set(puzzle.mines.map(([x, y]) => `${x},${y}`));
  const opened = new Set(puzzle.initially_open.map(([x, y]) => `${x},${y}`));
  const cells = [];
  for (let y = 0; y < puzzle.height; y++) for (let x = 0; x < puzzle.width; x++) {
    const key = `${x},${y}`;
    let value = mines.has(key) ? 16 : 0;
    if (!mines.has(key)) for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) {
      if ((dx || dy) && mines.has(`${x + dx},${y + dy}`)) value++;
    }
    if (opened.has(key)) value |= 32;
    cells.push(value);
  }
  return cells;
}

(async () => {
  const wasm = fs.readFileSync('web/vendor/binjgb.wasm');
  const module = await Binjgb({ instantiateWasm(imports, done) {
    const mod = new WebAssembly.Module(wasm);
    const instance = new WebAssembly.Instance(mod, imports);
    done(instance, mod);
    return instance.exports;
  }});
  const rom = fs.readFileSync(romPath);
  const size = (rom.length + 0x7fff) & ~0x7fff;
  const romPtr = module._malloc(size);
  module.HEAPU8.fill(0, romPtr, romPtr + size);
  module.HEAPU8.set(rom, romPtr);
  const e = module._emulator_new_simple(romPtr, size, 48000, 1024, 0);
  if (!e) throw new Error('binjgb rejected ROM');
  const joy = module._joypad_new();
  module._emulator_set_default_joypad_callback(e, joy);
  const read = name => module._emulator_read_mem(e, sym[name]) & 255;
  const runUntil = (target) => {
    let previous = module._emulator_get_ticks_f64(e);
    for (let i = 0; i < 1000 && previous < target; i++) {
      module._emulator_run_until_f64(e, target);
      const current = module._emulator_get_ticks_f64(e);
      if (current <= previous) {
        // NEW_FRAME may return at the same boundary; advance by one tick and
        // continue toward the original absolute target.
        module._emulator_run_until_f64(e, previous + 1);
        const nudged = module._emulator_get_ticks_f64(e);
        if (nudged <= previous) throw new Error(`binjgb tick did not advance (${nudged} <= ${previous})`);
        previous = nudged;
      } else previous = current;
    }
    if (previous < target) throw new Error(`binjgb did not reach target tick ${target} (at ${previous})`);
  };
  const frame = () => {
    const target = module._emulator_get_ticks_f64(e) + 70224;
    runUntil(target);
  };
  const wait = (predicate, label, limit = 600) => {
    for (let i = 0; i < limit; i++) { if (predicate()) return i; frame(); }
    throw new Error(`timeout waiting for ${label}`);
  };
  const press = (name) => {
    module[name](e, true); for (let i = 0; i < 2; i++) frame();
    module[name](e, false); for (let i = 0; i < 4; i++) frame();
  };
  const menuPress = (name) => {
    module[name](e, true); for (let i = 0; i < 5; i++) frame();
    module[name](e, false); for (let i = 0; i < 2; i++) frame();
  };
  const moveTo = (cursor, x, y) => {
    for (let i = 0; i < 32 && (read('wCursorX') !== x || read('wCursorY') !== y); i++) {
      if (read('wCursorX') < x) press('_set_joyp_right');
      else if (read('wCursorX') > x) press('_set_joyp_left');
      else if (read('wCursorY') < y) press('_set_joyp_down');
      else press('_set_joyp_up');
    }
    cursor.x = read('wCursorX'); cursor.y = read('wCursorY');
    if (cursor.x !== x || cursor.y !== y) throw new Error(`cursor failed to reach ${x},${y}; got ${cursor.x},${cursor.y}`);
  };
  const board = (puzzle) => Array.from({length: puzzle.width * puzzle.height}, (_, i) =>
    module._emulator_read_mem(e, sym.wBoard + i) & 255);
  const display = (puzzle) => {
    const result = module._emulator_read_mem;
    // Sample in HBlank or VBlank only. At a mode 2/3 boundary binjgb can
    // report STAT mode 2 while CPU reads of VRAM already return 0xff.
    const mode = result(e, 0xff41) & 3;
    if (mode !== 0 && mode !== 1) return null;
    const lcdc = result(e, 0xff40) & 255;
    const base = (lcdc & 8) ? 0x9c00 : 0x9800;
    const x = result(e, sym.wBoardBgX) & 255;
    const y = result(e, sym.wBoardBgY) & 255;
    const tiles = [];
    for (let row = 0; row < puzzle.height; row++) for (let col = 0; col < puzzle.width; col++)
      tiles.push(result(e, base + (y + row) * 32 + x + col) & 255);
    return {base, lcdc, tiles,
      mine: [6, 7, 8].map(i => result(e, base + i) & 255),
      time: [15, 16, 17].map(i => result(e, base + i) & 255)};
  };
  const same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);
  const waitDisplay = (puzzle) => {
    for (let i = 0; i < 1200; i++) {
      if (read('wGamePlayfieldStageRow') === 255 && read('wGameDrawHead') === read('wGameDrawTail')) {
        // The queue head is advanced before the final VRAM store in the
        // display routine. Let two complete absolute-target frames pass so
        // this observation cannot race that last store.
        frame();
        frame();
        if (read('wGamePlayfieldStageRow') !== 255 || read('wGameDrawHead') !== read('wGameDrawTail'))
          continue;
        // Whole-frame steps can keep landing on the same LCD phase. Probe
        // timing, not tile values, to get the first accessible sample.
        for (let probe = 0; probe < 8; probe++) {
          if (read('wGamePlayfieldStageRow') !== 255 || read('wGameDrawHead') !== read('wGameDrawTail'))
            break;
          const sampled = display(puzzle);
          if (sampled && sampled.base === 0x9800) return sampled;
          runUntil(module._emulator_get_ticks_f64(e) + 64);
        }
      }
      frame();
    }
    throw new Error(`timeout waiting for visible display for puzzle ${puzzle.id} stat=${module._emulator_read_mem(e, 0xff41) & 255} lcdc=${module._emulator_read_mem(e, 0xff40) & 255} stage=${read('wGamePlayfieldStageRow')} queue=${read('wGameDrawHead')}/${read('wGameDrawTail')}`);
  };

  for (let i = 0; i < 30; i++) frame();
  wait(() => read('wPuzzleSelect') === 0 && read('wGameTitle') === 1 && read('wGameTitleStageRow') === 255,
    'title initialization', 1200);
  menuPress('_set_joyp_down');
  menuPress('_set_joyp_A');
  wait(() => read('wPuzzleSelect') === 1 && read('wPuzzleSelectStageRow') === 255,
    'puzzle selector', 1200);
  const results = [];
  let cursor = {x: 0, y: 0};

  for (let id = 1; id <= puzzles.length; id++) {
    const puzzle = puzzles[id - 1];
    if (id > 1) {
      // A after a clear advances sequentially; last puzzle returns to the
      // selector only after its own clear, checked below.
      wait(() => read('wPuzzleNumber') === id - 1 && read('wPuzzleSelect') === 0,
        `puzzle ${id - 1} result`, 300);
      menuPress('_set_joyp_A');
    } else {
      press('_set_joyp_A');
    }
    wait(() => read('wPuzzleSelect') === 0 && read('wGamePlayfieldStageRow') === 255 &&
      read('wPuzzleNumber') === id, `puzzle ${id} start`, 1200);
    cursor = {x: 0, y: 0};
    if (read('wBoardWidth') !== puzzle.width || read('wBoardHeight') !== puzzle.height ||
        read('wMineCount') !== puzzle.mines.length || read('wMinesPlaced') !== 1)
      throw new Error(`puzzle ${id} metadata mismatch`);
    if (!same(board(puzzle), expected(puzzle))) throw new Error(`puzzle ${id} initial board mismatch`);
    const shown = waitDisplay(puzzle);
    const expectedTiles = expected(puzzle).map(value => (value & 32) ? 1 + (value & 15) : 0);
    if (!same(shown.tiles, expectedTiles)) {
      const differences = shown.tiles.map((value, i) => value === expectedTiles[i] ? null : [i, value, expectedTiles[i]]).filter(Boolean).slice(0, 8);
      throw new Error(`puzzle ${id} initial VRAM board mismatch ${JSON.stringify(differences)} wram=${JSON.stringify(board(puzzle).slice(60, 64))}`);
    }
    const expectedMine = [21 + Math.floor(puzzle.mines.length / 100),
      21 + Math.floor(puzzle.mines.length / 10) % 10, 21 + puzzle.mines.length % 10];
    if (!same(shown.mine, expectedMine) || !same(shown.time, [21, 21, 21]))
      throw new Error(`puzzle ${id} initial HUD mismatch`);
    if (read('wCursorX') !== 0 || read('wCursorY') !== 0) throw new Error(`puzzle ${id} cursor not reset`);
    if (id === 1) {
      press('_set_joyp_start');
      wait(() => read('wGamePaused') === 1 && read('wGamePauseStageRow') === 255,
        'puzzle 1 pause', 600);
      press('_set_joyp_down'); press('_set_joyp_A');
      wait(() => read('wGamePaused') === 0 && read('wGamePlayfieldStageRow') === 255,
        'puzzle 1 restart', 1200);
      if (!same(board(puzzle), expected(puzzle))) throw new Error('puzzle 1 restart board mismatch');
      const restarted = waitDisplay(puzzle);
      const restartTiles = expected(puzzle).map(value => (value & 32) ? 1 + (value & 15) : 0);
      if (!same(restarted.tiles, restartTiles)) throw new Error('puzzle 1 restart display mismatch');
      cursor = {x: 0, y: 0};
      const [mx, my] = puzzle.mines[0];
      moveTo(cursor, mx, my); press('_set_joyp_A');
      wait(() => read('wGameOver') === 1, `puzzle 1 game over at ${read('wCursorX')},${read('wCursorY')}`, 300);
      press('_set_joyp_A');
      wait(() => read('wGameOver') === 0 && read('wPuzzleNumber') === 1 && read('wGamePlayfieldStageRow') === 255,
        'puzzle 1 retry', 1200);
    }
    const mines = new Set(puzzle.mines.map(([x, y]) => `${x},${y}`));
    const opened = new Set(puzzle.initially_open.map(([x, y]) => `${x},${y}`));
    for (let y = 0; y < puzzle.height && !read('wGameClear'); y++) for (let x = 0; x < puzzle.width && !read('wGameClear'); x++) {
      if (mines.has(`${x},${y}`) || opened.has(`${x},${y}`)) continue;
      moveTo(cursor, x, y);
      for (let attempt = 0; attempt < 3 && !(read('wGameClear') || (module._emulator_read_mem(e, sym.wBoard + y * puzzle.width + x) & 32)); attempt++)
        press('_set_joyp_A');
    }
    try {
      wait(() => read('wGameClear') === 1, `puzzle ${id} clear`, 600);
    } catch (error) {
      const remaining = [];
      const actual = board(puzzle);
      for (let i = 0; i < actual.length; i++) if (!(actual[i] & 16) && !(actual[i] & 32))
        remaining.push([i % puzzle.width, Math.floor(i / puzzle.width)]);
      error.message += ` state over=${read('wGameOver')} clear=${read('wGameClear')} cursor=${read('wCursorX')},${read('wCursorY')} remaining=${JSON.stringify(remaining)}`;
      throw error;
    }
    results.push({id, width: puzzle.width, height: puzzle.height, mines: puzzle.mines.length,
      display: true, clear: true});
    if (id === puzzles.length) {
      menuPress('_set_joyp_A');
      wait(() => read('wPuzzleSelect') === 1 && read('wPuzzleSelectStageRow') === 255,
        'last puzzle result selector', 1200);
    }
  }
  if (read('wPuzzleSelect') !== 1 || read('wPuzzleNumber') !== puzzles.length)
    throw new Error('last puzzle did not return to selector');
  console.log(`ISSUE25_RESULT ${JSON.stringify({rom: romPath, count: results.length, results})}`);
})().catch(error => { console.error(error.stack || error); process.exitCode = 1; });
