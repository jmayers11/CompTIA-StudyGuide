"""One-time, idempotent wiring of the SecurityX (CAS-005) track into the build base.
SecurityX is pass/fail with no scaled score, so the app shows a practice percentage against a practice target (75%)
instead of a 100-900 estimate. Internally passingScore 700 is the same 75% line on the shared scale."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
h = open(BASE, encoding='utf-8').read()

def rep(a, b, cnt=1):
    global h
    if b in h: return
    assert h.count(a) == cnt, (a[:80], h.count(a)); h = h.replace(a, b)

reg = json.load(open(os.path.join(ROOT, 'SECURITYX_OBJECTIVES.json')))
objs = [{"obj": o['id'], "title": o['title'].rstrip('.')} for o in reg['objectives']]

# Certificate pickers (exam and notes/readiness selects)
rep('              <option value="cloud_plus">Cloud+ (CV0-004)</option>\n            </select>',
    '              <option value="cloud_plus">Cloud+ (CV0-004)</option>\n              <option value="securityx">SecurityX (CAS-005)</option>\n            </select>')
rep('            <option value="cloud_plus">Cloud+ (CV0-004)</option>\n          </select>',
    '            <option value="cloud_plus">Cloud+ (CV0-004)</option>\n            <option value="securityx">SecurityX (CAS-005)</option>\n          </select>')
# Track, menu, domains, certification
rep("    cloud_plus: { label: 'Cloud+', icon: '☁️', cert: 'cloud_plus',",
    "    securityx: { label: 'SecurityX', icon: '🏛️', cert: 'securityx', desc: 'CompTIA SecurityX (CAS-005) — governance, risk and compliance, security architecture, security engineering, and security operations. Pass/fail exam.' },\n    cloud_plus: { label: 'Cloud+', icon: '☁️', cert: 'cloud_plus',")
rep("    cloud_plus: [['Learn', ['notes', 'flashcards', 'acronyms']],",
    "    securityx: [['Learn', ['notes', 'flashcards']], ['Practice', ['quizzes']], ['Exams', ['exam']], ['Progress', ['readiness', 'dashboard', 'planner']]],\n    cloud_plus: [['Learn', ['notes', 'flashcards', 'acronyms']],")
rep("  const CLOUDPLUS_DOMAINS = [",
    "  const SECURITYX_DOMAINS = [\n    { key: 'grc',          label: '1.0 Governance, Risk, and Compliance', weight: 0.20 },\n    { key: 'architecture', label: '2.0 Security Architecture',            weight: 0.27 },\n    { key: 'engineering',  label: '3.0 Security Engineering',             weight: 0.31 },\n    { key: 'operations',   label: '4.0 Security Operations',              weight: 0.22 }\n  ];\n  const CLOUDPLUS_DOMAINS = [")
rep("    cloud_plus: { label: 'Cloud+ (CV0-004)', passingScore: 750, domains: CLOUDPLUS_DOMAINS, examQuestions: 90, examMinutes: 90 }\n  };",
    "    cloud_plus: { label: 'Cloud+ (CV0-004)', passingScore: 750, domains: CLOUDPLUS_DOMAINS, examQuestions: 90, examMinutes: 90 },\n    /* SecurityX is pass/fail with no scaled score: passingScore 700 is only the internal 75% practice target. */\n    securityx: { label: 'SecurityX (CAS-005)', passingScore: 700, passFail: true, practiceTarget: 75, domains: SECURITYX_DOMAINS, examQuestions: 90, examMinutes: 165 }\n  };")
rep("    cloud_plus: transformBank(RAW_CLOUDPLUS_BANK).map((q, i) => Object.assign(q, { obj: RAW_CLOUDPLUS_BANK[i].obj }))\n  };",
    "    cloud_plus: transformBank(RAW_CLOUDPLUS_BANK).map((q, i) => Object.assign(q, { obj: RAW_CLOUDPLUS_BANK[i].obj })),\n    securityx: transformBank(RAW_SECURITYX_BANK).map((q, i) => Object.assign(q, { obj: RAW_SECURITYX_BANK[i].obj }))\n  };")
# Objective readiness
rep("  const CLOUDPLUS_OBJS = [", "  const SECURITYX_OBJS = " + json.dumps(objs, ensure_ascii=False) + ";\n  const CLOUDPLUS_OBJS = [")
rep("    cloud_plus: { code: 'CV0-004', objs: () => CLOUDPLUS_OBJS,",
    "    securityx: { code: 'CAS-005', objs: () => SECURITYX_OBJS, w: { '1': 0.20, '2': 0.27, '3': 0.31, '4': 0.22 }, bank: () => (typeof RAW_SECURITYX_BANK !== 'undefined' ? RAW_SECURITYX_BANK : []) },\n    cloud_plus: { code: 'CV0-004', objs: () => CLOUDPLUS_OBJS,")
rep("ck === 'linux_plus' || ck === 'cloud_plus') && q.obj)", "ck === 'linux_plus' || ck === 'cloud_plus' || ck === 'securityx') && q.obj)")
rep("activeTrack === 'cloud_plus' && typeof CLOUDPLUS_OBJS !== 'undefined' ? CLOUDPLUS_OBJS.find(z => z.obj === o) : null);",
    "activeTrack === 'cloud_plus' && typeof CLOUDPLUS_OBJS !== 'undefined' ? CLOUDPLUS_OBJS.find(z => z.obj === o) : activeTrack === 'securityx' && typeof SECURITYX_OBJS !== 'undefined' ? SECURITYX_OBJS.find(z => z.obj === o) : null);")

# ---- Pass/fail display: no 100-900 estimate for SecurityX ----
rep("  function readinessCertKey(){",
    "  /* Pass/fail certifications (SecurityX) have no scaled score; show a practice percentage against a practice target. */\n"
    "  function certIsPassFail(ck){ return !!(CERTIFICATIONS[ck] && CERTIFICATIONS[ck].passFail); }\n"
    "  function scaledToPct(s){ return Math.max(0, Math.round((s - 100) / 8)); }\n"
    "  function readinessCertKey(){")
rep("        : `${cert.examQuestions} questions · ${cert.examMinutes} minutes · scored 100–900 · passing ${cert.passingScore}`;",
    "        : cert.passFail ? `${cert.examQuestions} questions · ${cert.examMinutes} minutes · pass/fail exam, no published score · practice target ${cert.practiceTarget}%`\n"
    "        : `${cert.examQuestions} questions · ${cert.examMinutes} minutes · scored 100–900 · passing ${cert.passingScore}`;")
rep("    logActivity(`🎓 Exam completed — ${certLbl} · unofficial est. ${scaledScore}/900 · ${passed ? 'at/above passing line' : 'below passing line'}`);",
    "    logActivity(certIsPassFail(ckEarly) ? `🎓 Exam completed — ${certLbl} · practice score ${scaledToPct(scaledScore)}% · ${passed ? 'at/above practice target' : 'below practice target'}`\n"
    "      : `🎓 Exam completed — ${certLbl} · unofficial est. ${scaledScore}/900 · ${passed ? 'at/above passing line' : 'below passing line'}`);")
rep("  function renderExamResults(data){\n    const summaryEl = document.getElementById('exam-summary');\n    summaryEl.style.display = 'block';\n    if(data.passed){",
    "  function renderExamResults(data){\n    const summaryEl = document.getElementById('exam-summary');\n    summaryEl.style.display = 'block';\n"
    "    const pf = certIsPassFail(examState && examState.certKey), pfPct = scaledToPct(data.scaledScore), pfT = pf ? CERTIFICATIONS[examState.certKey].practiceTarget : 0;\n"
    "    if(pf){\n      if(data.passed){ fireConfetti(100); showToast('🎉 At or above the practice target: ' + pfPct + '%.'); botSay(`Practice score ${pfPct}%, at or above the ${pfT}% practice target. SecurityX is pass/fail with no published score, so treat this as a study signal.`, 7000); }\n"
    "      else botSay(`Practice score ${pfPct}%, below the ${pfT}% practice target. Check the domain breakdown below and drill the weak spots.`, 8000);\n    }else if(data.passed){")
rep("    const scorePct = Math.round(data.scaledScore / 900 * 100);",
    "    const scorePct = pf ? pfPct : Math.round(data.scaledScore / 900 * 100);")
rep("      ${statusBanner(data.passed ? 'good' : 'bad', `UNOFFICIAL ESTIMATE ${data.scaledScore} / 900 · OFFICIAL PASSING ${data.passingScore} · ${data.passed ? 'AT OR ABOVE PASSING LINE' : 'BELOW PASSING LINE'}`)}",
    "      ${statusBanner(data.passed ? 'good' : 'bad', pf ? `PRACTICE SCORE ${pfPct}% · PRACTICE TARGET ${pfT}% · PASS/FAIL EXAM, NO PUBLISHED SCORE · ${data.passed ? 'AT OR ABOVE TARGET' : 'BELOW TARGET'}` : `UNOFFICIAL ESTIMATE ${data.scaledScore} / 900 · OFFICIAL PASSING ${data.passingScore} · ${data.passed ? 'AT OR ABOVE PASSING LINE' : 'BELOW PASSING LINE'}`)}")
rep("valueText: data.scaledScore, fontSize: 20, label: 'Unofficial estimate' })}",
    "valueText: pf ? pfPct + '%' : data.scaledScore, fontSize: 20, label: pf ? 'Practice score' : 'Unofficial estimate' })}")
rep("font-weight:700;\">${data.passed ? 'At or above the passing line' : 'Below the passing line'} · ${data.correctCount} of ${data.total} fully right</div>",
    "font-weight:700;\">${pf ? (data.passed ? 'At or above the practice target' : 'Below the practice target') : (data.passed ? 'At or above the passing line' : 'Below the passing line')} · ${data.correctCount} of ${data.total} fully right</div>")
rep("        ${exposureStat(L && L.estimate !== null ? L.estimate : '—', 'unofficial 100–900 estimate')}\n        ${exposureStat(r.passing, 'official passing score (CompTIA)')}",
    "        ${certIsPassFail(ck) ? exposureStat(L && L.estimate !== null ? scaledToPct(L.estimate) + '%' : '—', 'practice score (no published SecurityX score)') : exposureStat(L && L.estimate !== null ? L.estimate : '—', 'unofficial 100–900 estimate')}\n"
    "        ${certIsPassFail(ck) ? exposureStat(CERTIFICATIONS[ck].practiceTarget + '%', 'practice target (exam is pass/fail)') : exposureStat(r.passing, 'official passing score (CompTIA)')}")
rep("      <div class=\"readiness-disclaimer\"><strong>Unofficial practice estimate.</strong> CompTIA does not publish how raw answers",
    "      ${certIsPassFail(ck) ? `<div class=\"readiness-disclaimer\"><strong>Practice score only.</strong> SecurityX is a pass/fail exam and CompTIA publishes no score or passing mark. This app scores in points (multiple choice 1 point; PBQs 3–6 points with partial credit) and shows the points percentage against a ${CERTIFICATIONS[ck].practiceTarget}% practice target chosen for study purposes. Treat every number here as a study signal, not a prediction of passing.</div>` : ''}\n"
    "      <div class=\"readiness-disclaimer\"${certIsPassFail(ck) ? ' style=\"display:none\"' : ''}><strong>Unofficial practice estimate.</strong> CompTIA does not publish how raw answers")
rep("      domains: cert.domains || [], passingScore: cert.passingScore, cli, lab });", "      domains: cert.domains || [], passingScore: cert.passingScore, passFail: !!cert.passFail, cli, lab });")
rep("      domains, weakest, level, label, advice,", "      domains, weakest, level, label, advice: input.passFail ? advice.replace(/estimated passing line/g, 'practice target') : advice,")
open(BASE, 'w', encoding='utf-8').write(h)
print('SecurityX wired:', len(objs), 'objectives')
