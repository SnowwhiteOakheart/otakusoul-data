// OtakuSoul mini-game: Matchsticks (Nim, misère). CC0 1.0, written for the OtakuSoul hub.
// Four rows with 1, 3, 5 and 7 matches. On your turn take as many as you like from one row: click a
// match and it goes together with all matches right of it. Whoever takes the last match loses.

var ROWS = [1, 3, 5, 7];
var COLS = 7;

function left(s) { return s.rows.reduce(function (a, b) { return a + b; }, 0); }

// oxlint-disable-next-line no-unused-vars -- the app reads the global `game`
var game = {
  id: 'nim',
  name: { de: 'Streichhölzer', en: 'Matchsticks', ru: 'Спички', ja: 'マッチ棒取り' },
  hint: {
    de: 'Nimm aus einer Reihe so viele Hölzer, wie Du willst – wer das letzte nimmt, verliert.',
    en: 'Take as many matches as you like from one row – whoever takes the last one loses.',
    ru: 'Бери сколько угодно спичек из одного ряда – кто возьмёт последнюю, проиграл.',
    ja: '一つの列から好きなだけ取ろう。最後の一本を取った人の負け。',
  },
  players: 2,

  init: function () { return { rows: ROWS.slice(), turn: 0, last: null, taken: 0 }; },
  current: function (s) { return s.turn; },
  // A move is { row, take }.
  legalMoves: function (s) {
    var moves = [];
    s.rows.forEach(function (n, row) { for (var take = 1; take <= n; take++) moves.push({ row: row, take: take }); });
    return moves;
  },
  apply: function (s, m) {
    var rows = s.rows.slice();
    rows[m.row] -= m.take;
    return { rows: rows, turn: 1 - s.turn, last: m.row, taken: m.take, loser: rows.every(function (n) { return n === 0; }) ? s.turn : null };
  },
  result: function (s) {
    return left(s) === 0 ? { winner: 1 - s.loser } : null;
  },
  describe: function (before, m, after) {
    var rest = left(after);
    if (rest === 1) return 'threat';
    return m.take >= 3 ? 'strong' : 'move';
  },
  // Perfect play is known (misère Nim); weaker characters sometimes just grab something.
  chooseMove: function (s, style) {
    var moves = game.legalMoves(s);
    if (host.random() > 0.35 + style.skill * 0.65) return moves[Math.floor(host.random() * moves.length)];
    var big = s.rows.filter(function (n) { return n > 1; }).length;
    for (var i = 0; i < moves.length; i++) {
      var after = game.apply(s, moves[i]).rows;
      var x = after.reduce(function (a, b) { return a ^ b; }, 0);
      var bigAfter = after.filter(function (n) { return n > 1; }).length;
      // Endgame (no row above one left): leave an odd number of single matches.
      if (bigAfter === 0 && big <= 1) {
        if (after.filter(function (n) { return n === 1; }).length % 2 === 1) return moves[i];
      } else if (x === 0) return moves[i];
    }
    return moves[Math.floor(host.random() * moves.length)];
  },
  view: function (s) {
    var cells = [];
    var running = left(s) > 0;
    s.rows.forEach(function (n, row) {
      for (var col = 0; col < COLS; col++) {
        if (col < n) cells.push({ label: '|', mark: undefined, move: running ? { row: row, take: n - col } : undefined });
        else if (col < ROWS[row]) cells.push({ tone: 'dark', mark: row === s.last && col < n + s.taken ? 'last' : undefined });
        else cells.push({ tone: 'dark' });
      }
    });
    return { cols: COLS, rows: ROWS.length, tone: 'wood', cells: cells, text: String(left(s)) };
  },
};
