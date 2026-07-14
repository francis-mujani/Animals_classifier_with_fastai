# 22 - Testing.md

# Stratégie de tests — SOLISA FATSHI

## 1. Objectif

Garantir la qualité fonctionnelle, technique et sécuritaire du MVP.

---

# 2. Pyramide de tests

```text
        E2E
      Intégration
    Tests unitaires
```

La majorité des tests doit rester au niveau unitaire et intégration.

---

# 3. Tests backend

## Unitaires

Couvrir :

- validation OTP ;
- transition de statuts ;
- unicité des soutiens ;
- permissions ;
- publication de réponse ;
- règles de modération.

## Intégration

Couvrir :

- routes API ;
- base PostgreSQL de test ;
- transactions ;
- erreurs HTTP ;
- authentification ;
- pagination.

## Outils

- Pytest
- HTTPX
- pytest-asyncio
- factory-boy ou équivalent
- testcontainers optionnel

---

# 4. Tests mobile

## Unitaires

- repositories ;
- formatters ;
- validators ;
- state notifiers.

## Widget tests

- écran connexion ;
- création de question ;
- liste ;
- détail ;
- historique.

## Intégration

- parcours OTP mock ;
- création question ;
- soutien ;
- consultation réponse.

---

# 5. Tests portail admin

- authentification ;
- filtres ;
- modération ;
- publication de réponse ;
- gestion des rôles ;
- audit.

---

# 6. Cas de test critiques

## TC-AUTH-001

Étant donné un numéro valide, lorsque l’utilisateur saisit un OTP valide, alors une session est créée.

## TC-AUTH-002

Un OTP expiré doit être rejeté.

## TC-QUESTION-001

Une question valide doit être créée en `PENDING_REVIEW`.

## TC-QUESTION-002

Une question sans catégorie doit être rejetée.

## TC-SUPPORT-001

Un utilisateur peut soutenir une question publiée.

## TC-SUPPORT-002

Un second soutien du même utilisateur doit retourner un conflit.

## TC-MOD-001

Un modérateur peut approuver une question.

## TC-RESPONSE-001

Un administrateur habilité peut publier une réponse.

## TC-SEC-001

Un citoyen ne peut pas accéder aux endpoints admin.

---

# 7. Tests de sécurité

- contrôle d’accès ;
- expiration JWT ;
- rotation refresh token ;
- rate limiting ;
- injections ;
- CORS ;
- exposition de secrets ;
- brute force OTP ;
- IDOR ;
- validation des payloads.

---

# 8. Tests de performance

Scénarios minimum :

- consultation questions populaires ;
- création de question ;
- ajout soutien ;
- liste admin ;
- publication réponse.

Objectifs MVP :

- latence p95 raisonnable ;
- aucun échec sous charge pilote ;
- base sans saturation.

---

# 9. Données de test

- générées automatiquement ;
- aucune donnée réelle ;
- numéros fictifs ;
- comptes administratifs dédiés ;
- reset possible.

---

# 10. Environnements de test

- local ;
- CI ;
- recette.

La production ne doit jamais servir de terrain de test fonctionnel.

---

# 11. Couverture

Objectif indicatif :

- services métier critiques : 80 % ou plus ;
- couverture globale : seuil adapté ;
- priorité à la pertinence des tests.

---

# 12. Tests de migration

Chaque migration doit être testée :

- montée ;
- démarrage application ;
- cohérence données ;
- rollback si disponible.

---

# 13. Tests E2E

Parcours minimum :

1. connexion citoyen ;
2. création question ;
3. approbation admin ;
4. soutien autre utilisateur ;
5. publication réponse ;
6. réception notification ;
7. consultation historique.

---

# 14. Gestion des anomalies

Chaque bug doit inclure :

- environnement ;
- version ;
- étapes ;
- résultat attendu ;
- résultat obtenu ;
- captures ou logs ;
- sévérité.

Sévérités :

- bloquante ;
- critique ;
- majeure ;
- mineure.

---

# 15. Critères de sortie recette

- zéro bug bloquant ;
- zéro faille critique connue ;
- tests critiques passés ;
- sauvegarde testée ;
- rollback vérifié ;
- critères d’acceptation validés.
