/* ShiftKit - personalise + assemble the full night-shift prompt. No network, no dependencies.
   window.ShiftKit.assemble(values, leadsOn) -> { text, remaining }
   values keys: name, does, channel, audience, services, competitors, end   (all optional strings) */
(function (root) {
  var B = (root.SHIFT_BLOCKS) || (typeof module !== 'undefined' && module.exports && module.exports._blocks) || {};
  var FIELDS = [
    { id: 'name', label: 'השם שלי', hint: 'למשל: השם שלך' },
    { id: 'does', label: 'מה אני עושה', hint: 'בשורה אחת' },
    { id: 'channel', label: 'הערוץ שלי', hint: 'הפלטפורמה והשם' },
    { id: 'audience', label: 'הקהל שלי', hint: 'מי העוקבים ומה מעניין אותם' },
    { id: 'services', label: 'השירותים שאני מוכר', hint: 'מופרדים בפסיק (נדרש לצייד הלידים)', leadsOnly: true },
    { id: 'competitors', label: 'המתחרים שלי', hint: 'עד ארבעה, מופרדים בפסיק' },
    { id: 'end', label: 'שעת סיום המשמרת', hint: 'השעה שבה הדוח מוכן' }
  ];
  function rep(s, from, to) { return s.split(from).join(to); }
  function assemble(v, leadsOn) {
    v = v || {};
    var val = function (k) { return (v[k] || '').trim(); };
    var p = B['prompt'];
    var tasks = B['tasks-content'] + (leadsOn ? '\n\n' + B['tasks-leads'] : '');
    var report = leadsOn ? B['report'] : B['report-noleads'];
    var SVC_LINE = 'השירותים שאני מוכר: [שירות 1], [שירות 2]. (אין לי שירותים? מוחקים את השורה הזאת ואת משימה 4.)\n';
    if (!leadsOn) {
      p = rep(p, SVC_LINE, '');
    } else if (val('services')) {
      p = rep(p, '[שירות 1], [שירות 2]. (אין לי שירותים? מוחקים את השורה הזאת ואת משימה 4.)', val('services') + '.');
    }
    p = rep(p, '[מחליפים את השורה הזאת בהגדרת המשימות]', tasks);
    p = rep(p, '[מחליפים את השורה הזאת בפורמט דוח הבוקר]', report);
    var map = [
      ['name', ['[השם שלי]']],
      ['does', ['[מה אני עושה, בשורה אחת]']],
      ['channel', ['[הפלטפורמה ושם הערוץ]']],
      ['audience', ['[מי העוקבים שלי ומה מעניין אותם]']],
      ['competitors', ['[מתחרה 1], [מתחרה 2], [מתחרה 3] ו-[מתחרה 4]']],
      ['end', ['[שעת סיום]', '[שעת סיום המשמרת, למשל 06:30]']]
    ];
    map.forEach(function (m) { if (val(m[0])) m[1].forEach(function (from) { p = rep(p, from, val(m[0])); }); });
    // tunable numbers and the runtime date get sensible defaults (the raw blocks keep the editable brackets)
    [['[7]', '7'], ['[90]', '90'], ['[3]', '3'], ['[10]', '10'], ['[התאריך, לפי שעון ישראל]', 'התאריך של היום, לפי שעון ישראל']]
      .forEach(function (d) { p = rep(p, d[0], d[1]); });
    var left = (p.match(/\[[^\]]*\]/g) || []).length;
    return { text: p, remaining: left };
  }
  var api = { fields: FIELDS, assemble: assemble };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; module.exports._setBlocks = function (b) { B = b; }; }
  root.ShiftKit = api;
})(typeof window !== 'undefined' ? window : globalThis);
