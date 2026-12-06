/* Deterministic DMG runtime verification for the approved fixed-puzzle deck.
 * Input is exclusively through binjgb's joypad API; no ROM/RAM state is written.
 */
const fs = require('fs');
const vm = require('vm');

const root = process.cwd();
const romPath = process.argv[2] || 'build/pocket-sweeper.gb';
const puzzles = JSON.parse(fs.readFileSync('assets/puzzles.json', 'utf8')).puzzles;
const sym = {};
for (const line of fs.readFileSync('obj/pocket-sweeper.sym', 'utf8').split(/\r?\n/)) {
  const m = line.match(/^[0-9a-fA-F]{2}:([0-9a-fA-F]{4}) (\w+)$/);
  if (m) sym[m[2]] = parseInt(m[1], 16);
}
const need = ['wBoard', 'wBoardWidth', 'wBoardHeight', 'wMineCount', 'wMinesPlaced',
  'wPuzzleSelect', 'wPuzzleNumber', 'wPuzzleLastStarted', 'wPuzzleSelectStageRow',
  'wGameOver', 'wGameClear', 'wGameTitle', 'wGameTitleStageRow',
  'wGamePlayfieldStageRow', 'wCursorX', 'wCursorY'];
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
  const frame = () => module._emulator_run_until_f64(e, module._emulator_get_ticks_f64(e) + 70224);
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
  const same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);

  for (let i = 0; i < 30; i++) frame();
  wait(() => read('wPuzzleSelect') === 0 && read('wGameTitle') === 1 && read('wGameTitleStageRow') === 255,
    'title initialization', 1200);
  menuPress('_set_joyp_down');
  menuPress('_set_joyp_A');
  wait(() => read('wPuzzleSelect') === 1 && read('wPuzzleSelectStageRow') === 255,
    'puzzle selector', 1200);
  const results = [];
  let cursor = {x: 0, y: 0};

  for (let id = 1; id <= 100; id++) {
    const puzzle = puzzles[id - 1];
    if (id > 1) {
      // A after a clear advances sequentially; puzzle 100 returns to the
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
    if (read('wCursorX') !== 0 || read('wCursorY') !== 0) throw new Error(`puzzle ${id} cursor not reset`);
    if (id === 1) {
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
    results.push({id, width: puzzle.width, height: puzzle.height, mines: puzzle.mines.length, clear: true});
    if (id === 100) {
      menuPress('_set_joyp_A');
      wait(() => read('wPuzzleSelect') === 1 && read('wPuzzleSelectStageRow') === 255,
        'puzzle 100 result selector', 1200);
    }
  }
  if (read('wPuzzleSelect') !== 1 || read('wPuzzleNumber') !== 100)
    throw new Error('puzzle 100 did not return to selector');
  console.log(`ISSUE25_RESULT ${JSON.stringify({rom: romPath, count: results.length, results})}`);
})().catch(error => { console.error(error.stack || error); process.exitCode = 1; });
