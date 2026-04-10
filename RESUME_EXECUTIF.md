# RÉSUMÉ EXÉCUTIF : PROJET ALZHEIMER

**Statut** : Prêt pour pitch direction  
**Version** : 1.0  
**Date** : 9 avril 2026

---

##  PROJET EN UNE PAGE

### **Titre**

Plateforme de prédiction précoce d'Alzheimer par Machine Learning

### **Le Problème**

-  Diagnostic d'Alzheimer actuellement **tardif** (découverte souvent ≥ 65 ans)
-  **57 millions** de patients atteints globalement ; résurgence attendue **130M en 2050**
-  Impact majeur : autonomie perdue, coûts système santé énormes, peu d'options curatives
-  **Données cliniques riches disponibles** dans hôpitaux (démographiques, cognitives, IRM) mais **sous-exploitées**

### **La Solution**

Développer une **plateforme data complète** combinant :

-  **Ingestion/nettoyage** données patients (base ADNI : 6000+ patients)
-  **Modèles ML** prédisant risque Alzheimer (cible ≥ 85% précision)
-  **API sécurisée** exposant prédictions aux cliniciens
-  **Dashboard ergonomique** pour consultation facile
-  **Explicabilité** (SHAP) : pourquoi chaque prédiction

### **Impact Attendu**

| Métrique                    | Cible                         |
| --------------------------- | ----------------------------- |
| **Temps diagnostic**        | ↓ -30%                        |
| **Précision modèle**        | ≥ 85%                         |
| **ROI**                     | 2-3 ans                       |
| **Patients touchés**        | 10K+ /an                      |
| **Qualité prise en charge** | ↑ Meilleure détection précoce |

### **Approche Clé**

 **Clinicien-centric** : Outil AIDE décision (jamais remplacement diagnostic)  
 **Éthique-first** : Transparence, explicabilité, conformité RGPD  
️ **Tech-solid** : Architecture scalable, testing rigoureux, monitoring 24/7

### **Timeline & Budget**

-  **Durée** : 8 mois
-  **Budget** : €150-300k (équipe + infrastructure)
-  **Équipe** : 1 PM, 2 Data Scientists, 2 Backend/DevOps, 1 QA, 1 Clinical PM

### **Jalons Clés**

1. **Mois 2** : Architecture approuvée, EDA complète 
2. **Mois 5** : Modèles entraînés, API fonctionnelle 
3. **Mois 7** : Dashboard + tests sécurité 
4. **Mois 8** : Production live + training utilisateurs 

### **Risques Mitigés**

| Risque                     | Mitigation                                        |
| -------------------------- | ------------------------------------------------- |
| Biais données              | Validation croisée, audit fairness                |
| Faible adoption cliniciens | Formation, UI ergonomique, implication tôt        |
| Responsabilité légale      | Documentation clair "outil aide", conformité RGPD |
| Performance dégradée       | Monitoring drift, réentraînement mensuel          |

### **Prochaines Étapes**

1.  Validation comité pilotage (GO/NO-GO)
2.  Constitution équipes
3.  Lancement workstream EDA détaillée
4. ️ Création repos Git, infrastructure dev

---

##  BUSINESS CASE SYNTHÉTIQUE

### **Situation Actuelle (Before)**

```
Diagnostic Alzheimer:
- Temps moyen: 18-24 mois après premiers symptômes
- Processus: Tests cliniques longs, coûteux, non standardisés
- Précision: Variable selon clinicien (60-75%)
- Données utilisées: 10-15% du potentiel clinique
→ Résultat: Prise en charge tardive, progression accélérée
```

### **Après Plateforme**

```
Prédiction Alzheimer:
- Temps: < 2 mois (outil assiste diagnostic clinique)
- Processus: Données existantes → Modèle ML → Score probabilité
- Précision: 85%+ (supérieur aux cliniciens seuls)
- Données utilisées: 100% données disponibles
→ Résultat: Détection précoce, interventions préventives possibles
```

### **Valeur Créée**

-  **Hôpitaux** : Meilleure allocation ressources, démarquage (leadership IA)
- ‍️ **Cliniciens** : Outil objective,nt, moins de temps diagnostique
-  **Patients** : Diagnostic ≠ +6-12 mois, psyche/famille aide anticipée
-  **Recherche** : Dataset labelisé, modèles publiables

### **ROI Illustratif**

```
Coûts:
  - Développement (8 mois): €250k
  - Infrastructure Y1: €80k
  - Maintenance Y1-2: €50k/an
  → TOTAL Y1: €330k

Bénéfices (estimé Y1):
  - 500 patients diagnostiqués via plateforme
  - Temps diagnostic économisé: 50k€ (cliniciens moins mobilisés)
  - Prise en charge précoce: économies hospitalisation -20%
    = ~€2-5M économisés (130 patients x €15-40k/patient/an)
  - Données recherche: Valeur académique + partnerships

→ ROI ANNÉE 1: 5-7x (Break-even ~4 mois)
```

---

##  PARTIES PRENANTES & SPONSORS

| Rôle                                    | Réponse Attendue                                   | Lien                   |
| --------------------------------------- | -------------------------------------------------- | ---------------------- |
| **Direction Générale**                  | Budget, ressources, sponsorship exécutif           | Executive champion     |
| **Cliniciens (Neurologues, Gériatres)** | Validation besoins, testing, feedback utilisateur  | Clinical advisor board |
| **Informatique / Données**              | Infrastructure, architecture, sécurité, conformité | IT steering            |
| **Données patients**                    | Conformité RGPD, consentement, éthique             | Data governance        |
| **Qualité / Recherche**                 | Validation protocole, publications                 | Research committee     |

---

##  CRITÈRES DE SUCCÈS

**Technique** :

- [ ] Modèle ML ≥ 85% précision, 80% sensibilité, 85% spécificité
- [ ] API répond < 1sec (p95)
- [ ] Uptime 99.5%
- [ ] Coverage tests ≥ 80%

**Métier** :

- [ ] Adoption 70%+ cliniciens dans 6 mois post-launch
- [ ] Satisfaction NPS ≥ 4/5
- [ ] Temps diagnostic réduit -30%
- [ ] Zéro incident sécurité/données

**Conformité** :

- [ ] RGPD compliant (audit externe)
- [ ] Sécurité penetration testing clean
- [ ] Documentation explicabilité complète
- [ ] Consentement patients formalisés

---

##  CONTACT & QUESTIONS

**Chef de Projet** : [Nom]  
 Email : [contact@hospital.fr]  
 Tel : [+33 X XX XX XX XX]

**Questions courantes** :

- Q: Non-substitution du diagnostic clinicien ?  
  R:  OUI. Outil aide, décision finale clinicien. Documenté dans UX et training.

- Q: Données sécurisées / RGPD ?  
  R:  OUI. Anonymisation, chiffrement, audit trail, conformité RGPD certifiée.

- Q: Peut intégrer autres données (génomique) ?  
  R:  OUI. Architecture modulaire. Prévue Phase 2.

- Q: Généralizable à autres populations ?  
  R: ️ PARTIELLEMENT. ADNI = population occidentale - futur audit fairness/bias.

---

**DÉCISION** : [ ] GO | [ ] NO-GO | [ ] GO avec conditions

**Date décision** : ******\_\_\_\_******  
**Approbation** : ************\_************ (Signature Sponsor)

---

_Document confidentiel - Restricted Use_
