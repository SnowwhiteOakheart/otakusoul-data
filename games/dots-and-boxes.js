// OtakuSoul mini-game: Dots and Boxes ("Käsekästchen"). CC0 1.0, written for the OtakuSoul hub.
// Draw a line between two dots; whoever closes a box owns it and draws again. Most boxes win.
// The board is a 7 × 7 grid: dots on even rows and columns, lines between them, boxes in the middle.

var SIZE = 7; // 3 × 3 boxes

function isDot(r, c) { return r % 2 === 0 && c % 2 === 0; }
function isBox(r, c) { return r % 2 === 1 && c % 2 === 1; }
function isLine(r, c) { return (r + c) % 2 === 1; }

/** The boxes next to a line (one or two), as cell indices. */
function boxesAt(cell) {
  var r = Math.floor(cell / SIZE), c = cell % SIZE, out = [];
  if (r % 2 === 0) { // horizontal line: boxes above and below
    if (r > 0) out.push((r - 1) * SIZE + c);
    if (r < SIZE - 1) out.push((r + 1) * SIZE + c);
  } else { // vertical line: boxes left and right
    if (c > 0) out.push(r * SIZE + c - 1);
    if (c < SIZE - 1) out.push(r * SIZE + c + 1);
  }
  return out;
}

function sides(lines, box) {
  return [box - SIZE, box + SIZE, box - 1, box + 1].filter(function (l) { return lines[l]; }).length;
}

function score(owners, player) {
  var n = 0;
  for (var k in owners) if (owners[k] === player) n++;
  return n;
}

// oxlint-disable-next-line no-unused-vars -- the app reads the global `game`
var game = {
  id: 'dots-and-boxes',
  name: { de: 'Käsekästchen', en: 'Dots and Boxes', ru: 'Точки и квадраты', ja: 'ドット・アンド・ボックス' },
  hint: {
    de: 'Striche ziehen, Kästchen schließen – wer eins zumacht, ist noch mal dran.',
    en: 'Draw lines, close boxes – closing one gives you another turn.',
    ru: 'Проводи линии и замыкай квадраты – кто замкнул, ходит ещё раз.',
    ja: '線を引いて箱を閉じよう。閉じたらもう一度引ける。',
  },
  players: 2,
  depth: 4,
  unit: 10,

  init: function () {
    return { lines: {}, owners: {}, turn: 0, last: null };
  },
  current: function (s) { return s.turn; },
  legalMoves: function (s) {
    var moves = [];
    for (var cell = 0; cell < SIZE * SIZE; cell++) {
      var r = Math.floor(cell / SIZE), c = cell % SIZE;
      if (isLine(r, c) && !s.lines[cell]) moves.push(cell);
    }
    return moves;
  },
  apply: function (s, move) {
    var lines = Object.assign({}, s.lines);
    var owners = Object.assign({}, s.owners);
    lines[move] = true;
    var closed = 0;
    boxesAt(move).forEach(function (box) {
      if (sides(lines, box) === 4) { owners[box] = s.turn; closed++; }
    });
    return { lines: lines, owners: owners, turn: closed ? s.turn : 1 - s.turn, last: move, closed: closed };
  },
  result: function (s) {
    if (Object.keys(s.owners).length < 9) return null;
    var a = score(s.owners, 0), b = score(s.owners, 1);
    return { winner: a === b ? null : a > b ? 0 : 1 };
  },
  describe: function (before, move, after) {
    if (after.closed >= 2) return 'strong';
    if (after.closed === 1) return 'hit';
    // A box with three sides is a gift: the other side may close it next.
    var gift = boxesAt(move).some(function (box) { return sides(after.lines, box) === 3; });
    return gift ? 'threat' : 'move';
  },
  evaluate: function (s, player) {
    return (score(s.owners, player) - score(s.owners, 1 - player)) * 10;
  },
  view: function (s) {
    var cells = [];
    var running = Object.keys(s.owners).length < 9;
    for (var cell = 0; cell < SIZE * SIZE; cell++) {
      var r = Math.floor(cell / SIZE), c = cell % SIZE;
      if (isDot(r, c)) cells.push({ label: '•', tone: 'dark' });
      else if (isBox(r, c)) cells.push(s.owners[cell] === undefined ? { tone: 'dark' } : { piece: s.owners[cell], tone: 'dark' });
      else if (s.lines[cell]) cells.push({ label: r % 2 === 0 ? '━' : '┃', mark: cell === s.last ? 'last' : undefined });
      else cells.push({ mark: 'hint', move: running ? cell : undefined });
    }
    return {
      cols: SIZE, rows: SIZE, tone: 'wood', cells: cells,
      text: score(s.owners, 0) + ' : ' + score(s.owners, 1),
    };
  },
};
