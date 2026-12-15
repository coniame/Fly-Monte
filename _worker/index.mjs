const ORIGIN = "https://coniame.github.io";
const PATH = "/v1/assets/2275207/endpoint";
const attempts = new Map();

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const headers = {
      "Cache-Control":"no-store", "Content-Type":"application/json",
      "Access-Control-Allow-Origin":ORIGIN, "Vary":"Origin",
      "Access-Control-Allow-Methods":"GET, OPTIONS",
      "Access-Control-Allow-Headers":"Accept, X-Cesium-Client, X-Cesium-Client-Version",
      "X-Content-Type-Options":"nosniff"
    };
    const reply = (status, data = null) => new Response(data, {status, headers});
    if (url.pathname !== PATH) return reply(404);
    if (req.headers.get("Origin") !== ORIGIN) return reply(403);
    if (req.method === "OPTIONS") return reply(204);
    if (req.method !== "GET") return reply(405);
    const token = env.CESIUM_ION_TOKEN?.trim();
    if (!token) return reply(503);
    const ip = req.headers.get("CF-Connecting-IP") || "unknown";
    const now = Date.now();
    // Best-effort burst control per isolate, plus the binding when configured.
    if (attempts.size > 2000) {
      for (const [k,v] of attempts) if (now >= v.until) attempts.delete(k);
      if (attempts.size > 2000) return reply(429);
    }
    let count = attempts.get(ip);
    if (!count || now >= count.until) {
      count = {n:0, until:now + 60000};
      attempts.set(ip, count);
    }
    if (++count.n > 8) return reply(429);
    try {
      if (env.LIMITER && !(await env.LIMITER.limit({key:ip})).success) return reply(429);
      const res = await fetch("https://api.cesium.com" + PATH, {
        headers:{Authorization:"Bearer " + token, Accept:"application/json"},
        redirect:"error", cache:"no-store", signal:AbortSignal.timeout(10000)
      });
      if (!res.ok) return reply(res.status === 429 ? 429 : 502);
      const data = await res.json();
      const body = JSON.stringify(data);
      if (data.type !== "3DTILES" || body.includes(token) || body.includes(encodeURIComponent(token))) return reply(502);
      return reply(200, body);
    } catch { return reply(502); }
  }
};
