// tgcloud/lib/backendClient.js
// HTTP client for communicating with CyberShield FastAPI backend

import { fetch } from 'sdk';

const BACKEND_BASE_URL = 'https://events-img-stakeholders-interim.trycloudflare.com/api/v1';

export async function getSecuritySummary() {
  try {
    const res = await fetch(`${BACKEND_BASE_URL}/bot/summary`);
    if (!res.ok) return null;
    return await res.json();
  } catch (err) {
    console.warn('getSecuritySummary failed:', err?.message || err);
    return null;
  }
}

export async function updateIncidentStatus(incidentId, status, reviewer = 'TelegramBot') {
  try {
    const res = await fetch(`${BACKEND_BASE_URL}/bot/incidents/${incidentId}/status`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        status,
        reviewer,
        notes: 'Telegram inline action',
      }),
    });
    if (!res.ok) return null;
    return await res.json();
  } catch (err) {
    console.warn('updateIncidentStatus failed:', err?.message || err);
    return null;
  }
}

export async function linkTelegramAccount(chatId, linkCode) {
  try {
    const res = await fetch(`${BACKEND_BASE_URL}/bot/link`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        chat_id: chatId,
        link_code: linkCode,
      }),
    });
    if (!res.ok) return null;
    return await res.json();
  } catch (err) {
    console.warn('linkTelegramAccount failed:', err?.message || err);
    return null;
  }
}

