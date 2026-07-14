# SOLISA FATSHI — Portail d'administration

Next.js + TypeScript + Tailwind + TanStack Query.

## Démarrage

```bash
cp .env.local.example .env.local
npm install
npm run dev
```

Ouvrir [http://localhost:3000](http://localhost:3000) : redirige vers `/login`.

## État (Phase 1)

- Scaffold vérifié : `npm run lint` et `npm run build` passent.
- Écran de connexion (`/login`) : identifiant + mot de passe, puis second
  facteur (MFA) si requis, conforme à 12-Admin.md §3.1 et 13-Security.md §4.
- Les endpoints `POST /admin/auth/login` et `POST /admin/auth/mfa/verify`
  ne sont **pas encore implémentés côté backend** (prévu Phase 4 -
  Administration, cf. 19-Roadmap.md). L'écran est prêt à être branché dès
  qu'ils existeront ; en attendant, la soumission du formulaire affichera
  une erreur réseau/404.

## Structure

```
src/
├── app/
│   ├── layout.tsx      # RootLayout + Providers (TanStack Query)
│   ├── page.tsx         # redirige vers /login
│   └── login/page.tsx   # écran de connexion + MFA
└── lib/
    ├── api-client.ts       # instance axios + parsing des erreurs API
    ├── admin-auth-api.ts   # appels login/MFA
    └── providers.tsx       # QueryClientProvider
```

## À venir (Phase 4)

Tableau de bord, file de modération, éditeur de réponses, gestion des
catégories et des comptes administratifs, journaux d'audit — cf. 12-Admin.md.
