"use client";

import { useMutation } from "@tanstack/react-query";
import { useState } from "react";

import { extractApiErrorMessage } from "@/lib/api-client";
import { loginAdmin, verifyAdminMfa } from "@/lib/admin-auth-api";

type Step = "credentials" | "mfa";

export default function LoginPage() {
  const [step, setStep] = useState<Step>("credentials");
  const [identifier, setIdentifier] = useState("");
  const [password, setPassword] = useState("");
  const [mfaCode, setMfaCode] = useState("");
  const [challengeToken, setChallengeToken] = useState<string | null>(null);

  const loginMutation = useMutation({
    mutationFn: () => loginAdmin(identifier, password),
    onSuccess: (data) => {
      if (data.mfa_required && data.challenge_token) {
        setChallengeToken(data.challenge_token);
        setStep("mfa");
      } else if (data.access_token) {
        window.location.href = "/";
      }
    },
  });

  const mfaMutation = useMutation({
    mutationFn: () => verifyAdminMfa(challengeToken as string, mfaCode),
    onSuccess: () => {
      window.location.href = "/";
    },
  });

  return (
    <main className="flex min-h-screen items-center justify-center bg-slate-50 px-4">
      <div className="w-full max-w-sm rounded-lg border border-slate-200 bg-white p-8 shadow-sm">
        <h1 className="mb-1 text-xl font-semibold text-slate-900">SOLISA FATSHI</h1>
        <p className="mb-6 text-sm text-slate-500">Portail d&apos;administration</p>

        {step === "credentials" && (
          <form
            className="space-y-4"
            onSubmit={(e) => {
              e.preventDefault();
              loginMutation.mutate();
            }}
          >
            <div>
              <label htmlFor="identifier" className="mb-1 block text-sm font-medium text-slate-700">
                Identifiant ou e-mail
              </label>
              <input
                id="identifier"
                type="text"
                required
                value={identifier}
                onChange={(e) => setIdentifier(e.target.value)}
                className="w-full rounded border border-slate-300 px-3 py-2 text-sm focus:border-slate-500 focus:outline-none"
              />
            </div>
            <div>
              <label htmlFor="password" className="mb-1 block text-sm font-medium text-slate-700">
                Mot de passe
              </label>
              <input
                id="password"
                type="password"
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="w-full rounded border border-slate-300 px-3 py-2 text-sm focus:border-slate-500 focus:outline-none"
              />
            </div>
            {loginMutation.isError && (
              <p className="text-sm text-red-600">{extractApiErrorMessage(loginMutation.error)}</p>
            )}
            <button
              type="submit"
              disabled={loginMutation.isPending}
              className="w-full rounded bg-slate-900 py-2 text-sm font-medium text-white hover:bg-slate-800 disabled:opacity-50"
            >
              {loginMutation.isPending ? "Connexion..." : "Se connecter"}
            </button>
            <a href="#" className="block text-center text-xs text-slate-500 hover:underline">
              Récupérer l&apos;accès
            </a>
          </form>
        )}

        {step === "mfa" && (
          <form
            className="space-y-4"
            onSubmit={(e) => {
              e.preventDefault();
              mfaMutation.mutate();
            }}
          >
            <div>
              <label htmlFor="mfa" className="mb-1 block text-sm font-medium text-slate-700">
                Code de vérification (second facteur)
              </label>
              <input
                id="mfa"
                type="text"
                inputMode="numeric"
                maxLength={6}
                required
                value={mfaCode}
                onChange={(e) => setMfaCode(e.target.value)}
                className="w-full rounded border border-slate-300 px-3 py-2 text-sm tracking-widest focus:border-slate-500 focus:outline-none"
              />
            </div>
            {mfaMutation.isError && (
              <p className="text-sm text-red-600">{extractApiErrorMessage(mfaMutation.error)}</p>
            )}
            <button
              type="submit"
              disabled={mfaMutation.isPending}
              className="w-full rounded bg-slate-900 py-2 text-sm font-medium text-white hover:bg-slate-800 disabled:opacity-50"
            >
              {mfaMutation.isPending ? "Vérification..." : "Valider"}
            </button>
          </form>
        )}
      </div>
    </main>
  );
}
