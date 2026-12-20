const nodemailer = require('nodemailer');
const dns = require('dns').promises;
const crypto = require('crypto');

// One Quick Vote per article per IP address per day (Dec 20, 2026). Only a
// one-way hash of (address + article) is stored, in Upstash Redis via its REST
// API, and it expires after 24 hours; the address itself is never stored.
// Fails open: no store, a slow store or any error lets the vote through.
const VOTE_WINDOW_SECONDS = 24 * 60 * 60;

async function isRepeatVote(req, body) {
  const url = process.env.KV_REST_API_URL;
  const token = process.env.KV_REST_API_TOKEN;
  if (!url || !token || typeof body.vote !== 'string') return false;
  const ip = String(req.headers['x-real-ip'] || req.headers['x-forwarded-for'] || '').split(',')[0].trim();
  const page = String(body.Page || '').split(' | ')[0].trim();
  if (!ip || !page) return false;
  const key = 'vote:' + crypto.createHash('sha256').update(ip + '\n' + page).digest('hex');
  try {
    const r = await fetch(`${url}/set/${key}/1/NX/EX/${VOTE_WINDOW_SECONDS}`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${token}` },
      signal: AbortSignal.timeout(1500),
    });
    if (!r.ok) return false;
    const data = await r.json();
    return data.result === null; // NX refused: this address already voted on this article
  } catch (err) {
    return false;
  }
}

const MIN_COMMENT_LENGTH = 4;

function fakeSuccess(req, res, next) {
  // Always look like a normal success to a bot — no signal that it was rejected.
  const wantsJson = (req.headers['accept'] || '').includes('application/json');
  if (wantsJson) return res.status(200).json({ success: true });
  if (next) return res.redirect(302, next);
  return res.status(200).send('OK');
}

async function isDeliverableDomain(email) {
  const at = email.lastIndexOf('@');
  if (at === -1) return false;
  const domain = email.slice(at + 1).trim();
  if (!domain) return false;
  try {
    const mx = await dns.resolveMx(domain);
    return Array.isArray(mx) && mx.length > 0;
  } catch (err) {
    return false;
  }
}

module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Accept');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const body = req.body || {};
  const subject = body._subject || 'Classic Chicago Form Submission';
  const next = body._next || null;

  // Honeypot: real visitors never see or fill this field. Anything in it means a bot.
  if (body._gotcha) {
    return fakeSuccess(req, res, next);
  }

  const fields = Object.entries(body)
    .filter(([k]) => !k.startsWith('_'))
    .map(([k, v]) => `${k}: ${v}`)
    .join('\n');

  // Reject empty submissions (bots, crawlers, health checks)
  if (!fields.trim()) {
    return fakeSuccess(req, res, next);
  }

  if (await isRepeatVote(req, body)) {
    return fakeSuccess(req, res, next);
  }

  // Reject junk/too-short comments (defense in depth — the form's own
  // minlength already blocks this client-side, but bots can post to this
  // endpoint directly, bypassing the HTML entirely). `comment` is the
  // current field name; `message` is used by older article pages.
  for (const field of ['comment', 'message']) {
    const val = body[field];
    if (typeof val === 'string' && val.trim() && val.trim().length < MIN_COMMENT_LENGTH) {
      return fakeSuccess(req, res, next);
    }
  }

  // Comment spam: bots post straight to this endpoint without loading a page,
  // so `Page` (filled by page script on current articles) and `article`
  // (June 2026 forms) are both blank. March 2026 forms use `message` and are
  // unaffected. Nov 5, 2026: 21 such posts in one burst.
  const hasText = (v) => typeof v === 'string' && v.trim() !== '';
  if (hasText(body.comment) && !hasText(body.Page) && !hasText(body.article)) {
    return fakeSuccess(req, res, next);
  }

  // Link spam: an HTML/BBCode link, or two or more URLs, in a comment.
  for (const field of ['comment', 'message']) {
    const val = body[field];
    if (typeof val !== 'string') continue;
    const urlCount = (val.match(/(?:https?:\/\/|\bwww\.)\S+/gi) || []).length;
    if (/<a\s|\[url[=\]]/i.test(val) || urlCount >= 2) {
      return fakeSuccess(req, res, next);
    }
  }

  // If an email address was given, flag (don't reject) ones that are
  // malformed or whose domain has no mail servers — catches typos and
  // obviously fake addresses without blocking a genuine reader over a
  // DNS hiccup.
  const EMAIL_FORMAT = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  let emailNote = '';
  if (typeof body.email === 'string' && body.email.trim()) {
    const emailValue = body.email.trim();
    if (!EMAIL_FORMAT.test(emailValue)) {
      emailNote = '\n\n[Note: the email address above is not shaped like a valid email address.]';
    } else {
      const deliverable = await isDeliverableDomain(emailValue);
      if (!deliverable) {
        emailNote = '\n\n[Note: the email address above has no valid mail server on its domain — may be a typo or fake address.]';
      }
    }
  }

  const transporter = nodemailer.createTransport({
    service: 'gmail',
    auth: {
      user: 'john.bartlett@gmail.com',
      pass: process.env.GMAIL_APP_PASSWORD,
    },
  });

  const isWriterApplication = subject === 'Classic Chicago Writer Application';

  try {
    await transporter.sendMail({
      from: 'Classic Chicago Forms <john.bartlett@gmail.com>',
      to: 'john.bartlett@gmail.com',
      cc: isWriterApplication ? 'judycbross@aol.com' : undefined,
      subject,
      text: fields + emailNote,
    });

    const wantsJson = (req.headers['accept'] || '').includes('application/json');
    if (wantsJson) {
      return res.status(200).json({ success: true });
    }
    if (next) {
      return res.redirect(302, next);
    }
    return res.status(200).send('Message sent.');
  } catch (err) {
    console.error('Mail error:', err);
    const wantsJson = (req.headers['accept'] || '').includes('application/json');
    if (wantsJson) {
      return res.status(500).json({ error: 'Failed to send' });
    }
    return res.status(500).send('Failed to send message.');
  }
};
