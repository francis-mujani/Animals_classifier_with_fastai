import { apiClient } from "./api-client";

export interface LoginResponse {
  mfa_required: boolean;
  challenge_token?: string;
  access_token?: string;
}

export interface MfaVerifyResponse {
  access_token: string;
}

/**
 * Contrat attendu côté backend (12-Admin.md §7) :
 * POST /admin/auth/login -> { mfa_required, challenge_token } si MFA activé,
 * sinon directement { access_token }. Non encore implémenté côté API
 * (prévu Phase 4 - Administration, cf. 19-Roadmap.md) : cet écran est prêt
 * à être branché dès que l'endpoint existera.
 */
export async function loginAdmin(identifier: string, password: string): Promise<LoginResponse> {
  const { data } = await apiClient.post<LoginResponse>("/admin/auth/login", {
    identifier,
    password,
  });
  return data;
}

export async function verifyAdminMfa(challengeToken: string, code: string): Promise<MfaVerifyResponse> {
  const { data } = await apiClient.post<MfaVerifyResponse>("/admin/auth/mfa/verify", {
    challenge_token: challengeToken,
    code,
  });
  return data;
}
