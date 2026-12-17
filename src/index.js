// China Beyond Tours worker: static assets + inquiry API (D1)
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/inquiry" && request.method === "POST") {
      return handleInquiry(request, env);
    }
    if (url.pathname === "/api/admin/inquiries" && request.method === "GET") {
      return handleAdmin(request, env);
    }
    if (url.pathname === "/api/health") {
      return json({ ok: true, service: "chinabeyondtours" });
    }
    return env.ASSETS.fetch(request);
  },
};

function json(obj, status = 200) {
  return new Response(JSON.stringify(obj), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8" },
  });
}

function clean(v, max) {
  return String(v ?? "").trim().slice(0, max);
}

async function handleInquiry(request, env) {
  let data;
  try {
    data = await request.json();
  } catch {
    return json({ ok: false, error: "invalid request" }, 400);
  }
  const name = clean(data.name, 80);
  const email = clean(data.email, 120);
  const dream = clean(data.dream, 2000);
  const timeframe = clean(data.timeframe, 120);
  const travelers = clean(data.travelers, 40);
  const interests = clean(data.interests, 300);
  const route = clean(data.route, 120);
  if (!name || !dream) return json({ ok: false, error: "name and trip description are required" }, 400);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ ok: false, error: "a valid email is required" }, 400);
  if (data.consent !== true) return json({ ok: false, error: "consent is required" }, 400);

  const referralConsent = data.referral_consent === true ? 1 : 0; 
  const ref = "CBT-" + Date.now().toString(36).toUpperCase() + "-" + Math.random().toString(36).slice(2, 6).toUpperCase();
  try {
    await env.DB.prepare(
      `CREATE TABLE IF NOT EXISTS inquiries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ref TEXT UNIQUE, name TEXT, email TEXT, dream TEXT,
        timeframe TEXT, travelers TEXT, interests TEXT, route TEXT,
        created_at TEXT DEFAULT (datetime('now')), status TEXT DEFAULT 'new'
      )`
    ).run();
    try { await env.DB.prepare("ALTER TABLE inquiries ADD COLUMN referral_consent INTEGER DEFAULT 0").run(); } catch (_) {}
    await env.DB.prepare(
      "INSERT INTO inquiries (ref,name,email,dream,timeframe,travelers,interests,route,referral_consent) VALUES (?,?,?,?,?,?,?,?,?)"
    ).bind(ref, name, email, dream, timeframe, travelers, interests, route, referralConsent).run();
  } catch (e) {
    return json({ ok: false, error: "storage unavailable, please try again later" }, 503);
  }
  return json({ ok: true, ref });
}

async function handleAdmin(request, env) {
  const auth = request.headers.get("Authorization") || "";
  const token = auth.startsWith("Bearer ") ? auth.slice(7) : "";
  if (!env.ADMIN_TOKEN || !timingSafeEqual(token, env.ADMIN_TOKEN)) {
    return json({ ok: false, error: "unauthorized" }, 401);
  }
  try {
    const { results } = await env.DB.prepare(
      "SELECT ref,name,email,dream,timeframe,travelers,interests,route,referral_consent,created_at,status FROM inquiries ORDER BY id DESC LIMIT 100"
    ).all();
    return json({ ok: true, inquiries: results });
  } catch {
    return json({ ok: true, inquiries: [] });
  }
}

function timingSafeEqual(a, b) {
  if (a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}
