# 13 - Security.md

# Sécurité — SOLISA FATSHI

## 1. Objectif

Protéger les utilisateurs, les données, les réponses officielles et les interfaces administratives contre les accès non autorisés, les abus et les attaques courantes.

---

# 2. Principes

- moindre privilège ;
- défense en profondeur ;
- chiffrement en transit ;
- chiffrement des secrets ;
- journalisation des actions sensibles ;
- séparation des environnements ;
- aucune confiance implicite ;
- sécurité côté serveur prioritaire.

---

# 3. Authentification citoyenne

- Connexion par OTP.
- OTP à usage unique.
- Durée de validité configurable.
- Nombre de tentatives limité.
- Rate limiting par numéro, IP et appareil.
- Refresh token révocable.
- Access token à durée courte.
- Stockage sécurisé côté mobile.

---

# 4. Authentification administrative

- Identifiant + mot de passe fort.
- MFA obligatoire.
- Session courte.
- Réauthentification pour les actions critiques.
- Blocage temporaire après plusieurs échecs.
- Possibilité de révocation immédiate.

---

# 5. Autorisation

Modèle recommandé :

- RBAC pour les rôles ;
- contrôles contextuels complémentaires côté backend.

Rôles :

- CITIZEN
- MODERATOR
- ADMIN
- SUPER_ADMIN

Les permissions doivent être vérifiées dans les services métier, pas seulement dans l’interface.

---

# 6. Protection API

- HTTPS obligatoire.
- CORS limité aux domaines autorisés.
- Validation Pydantic stricte.
- Requêtes paginées.
- Taille maximale des payloads.
- Protection contre les injections.
- Requêtes SQL paramétrées.
- Rate limiting.
- Request ID pour traçabilité.
- Masquage des erreurs internes.

---

# 7. Gestion des tokens

- JWT signé avec clé forte.
- Rotation des refresh tokens.
- Révocation après déconnexion.
- Détection de réutilisation d’un refresh token.
- Audience et issuer vérifiés.
- Algorithmes explicitement autorisés.

---

# 8. Gestion des secrets

Ne jamais stocker dans Git :

- clés JWT ;
- mots de passe ;
- identifiants PostgreSQL ;
- clés Firebase ;
- secrets OTP ;
- clés d’API.

Utiliser :

- variables d’environnement ;
- secret manager ;
- fichiers `.env` exclus du dépôt ;
- rotation périodique.

---

# 9. Journal d’audit

Actions à auditer :

- connexion administrateur ;
- échec de connexion ;
- changement de rôle ;
- suspension d’un compte ;
- approbation ou rejet d’une question ;
- publication d’une réponse ;
- modification d’une réponse ;
- consultation d’un journal sensible ;
- changement de configuration.

Chaque log contient :

- acteur ;
- action ;
- entité ;
- date ;
- adresse IP ;
- request ID ;
- ancienne valeur ;
- nouvelle valeur ;
- résultat.

---

# 10. Protection des données

- collecte minimale ;
- pseudonymisation publique ;
- numéro de téléphone masqué ;
- accès interne limité ;
- suppression logique ;
- politique de conservation ;
- sauvegardes chiffrées ;
- export de données contrôlé.

---

# 11. Menaces principales

## Spam

Mesures :

- rate limiting ;
- CAPTCHA adaptatif ;
- seuils par utilisateur ;
- modération.

## Faux comptes

Mesures :

- OTP ;
- détection comportementale future ;
- limitation par appareil.

## Usurpation de réponse officielle

Mesures :

- contrôle strict des rôles ;
- MFA ;
- audit ;
- historique ;
- validation interne.

## Fuite de données

Mesures :

- chiffrement ;
- contrôle d’accès ;
- segmentation ;
- sauvegardes sécurisées ;
- alertes.

## DDoS

Mesures :

- reverse proxy ;
- CDN/WAF futur ;
- quotas ;
- limitation d’IP ;
- monitoring.

---

# 12. OWASP

Le projet doit couvrir au minimum :

- Broken Access Control ;
- Cryptographic Failures ;
- Injection ;
- Insecure Design ;
- Security Misconfiguration ;
- Vulnerable Components ;
- Authentication Failures ;
- Logging Failures ;
- SSRF.

---

# 13. Sécurité mobile

- tokens dans `flutter_secure_storage` ;
- aucun secret embarqué ;
- validation TLS ;
- détection de session expirée ;
- effacement des données de session à la déconnexion ;
- pas de données sensibles dans les logs.

---

# 14. Sauvegarde et reprise

- sauvegarde PostgreSQL automatique ;
- chiffrement ;
- test de restauration ;
- conservation multi-génération ;
- accès restreint ;
- journalisation des restaurations.

---

# 15. Gestion des incidents

Processus :

1. détection ;
2. qualification ;
3. confinement ;
4. correction ;
5. restauration ;
6. communication ;
7. retour d’expérience.

---

# 16. Critères d’acceptation sécurité

- aucun endpoint sensible accessible sans authentification ;
- un citoyen ne peut pas exécuter une action d’administration ;
- un modérateur ne peut pas gérer les rôles ;
- les secrets ne sont pas présents dans Git ;
- les tokens expirent correctement ;
- les logs sensibles sont disponibles ;
- les tests de contrôle d’accès passent.
