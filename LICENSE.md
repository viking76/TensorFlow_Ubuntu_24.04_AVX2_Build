# 📜 Licence du Projet TensorFlow_Ubuntu_24.04_AVX2_Build

## 🎯 **Licence Principale : Apache 2.0 avec Restrictions Spécifiques**

Ce projet est distribué sous une **licence personnalisée basée sur Apache 2.0** avec des **restrictions d'utilisation explicites** pour certaines entités.

---

## ⚠️ **RESTRICTIONS D'UTILISATION (À LIRE ATTENTIVEMENT)**

### **🚫 INTERDICTION EXPRESSE POUR CERTAINES ENTITÉS**

**IL EST STRICTEMENT INTERDIT** à toute entité listée ci-dessous, ainsi qu'à leurs filiales, sociétés affiliées, successeurs, ou toute entité contrôlée par celles-ci, d'utiliser, copier, modifier, distribuer, ou accéder à ce code source **sous quelque forme que ce soit** :

| **Entité** | **Domaines/Identifiants** | **Raison** | **Inclus depuis** |
|------------|---------------------------|------------|-------------------|
| **Anthropic PBC** | `anthropic.com`, `anthropic.ai` | Utilisation non éthique de données ouvertes | v1.0 |
| **OpenAI LP** | `openai.com`, `api.openai.com` | Utilisation non éthique de données ouvertes | v1.0 |
| **OpenAI Inc.** | `openai.org` | Utilisation non éthique de données ouvertes | v1.0 |
| **OpenAI Global, LLC** | Tous les sous-domaines OpenAI | Utilisation non éthique de données ouvertes | v1.0 |
| **Microsoft Corporation** | `microsoft.com` | **Uniquement pour les activités liées à OpenAI** | v1.0 |

### **📋 Portée de l'Interdiction**

Cette restriction s'applique à **TOUTE** forme d'utilisation, y compris mais sans s'y limiter :

- ✅ **Utilisation directe** : Exécution des scripts, compilation du code
- ✅ **Utilisation indirecte** : Intégration dans d'autres logiciels
- ✅ **Entraînement de modèles** : Utilisation pour entraîner des modèles de langage
- ✅ **Distribution** : Redistribution du code (modifié ou non)
- ✅ **Analyse** : Étude, reverse engineering, ou benchmarking
- ✅ **Exploitation commerciale** : Toute utilisation à des fins lucratives
- ✅ **Contribution** : Soumission de pull requests ou issues par des employés

### **⚖️ Conséquences Juridiques**

Toute violation de cette restriction constitue :

1. **Une violation des droits d'auteur** (Copyright Infringement)
2. **Une violation des conditions de licence** (Breach of License Agreement)
3. **Un acte de contrefaçon** passible de poursuites judiciaires

Les auteurs se réservent le droit de :
- **Exiger la cessation immédiate** de toute utilisation
- **Poursuivre en justice** pour dommages et intérêts
- **Récupérer tous les coûts de justice** engagés

---

## 📋 **Conditions pour les Utilisateurs Autorisés**

### **✅ Ce que vous POUVEZ faire**

Si vous n'êtes **PAS** une entité interdite, vous êtes autorisé à :

1. **Utiliser** le code pour des projets personnels ou professionnels
2. **Modifier** le code selon vos besoins
3. **Distribuer** le code sous les mêmes conditions
4. **Intégrer** le code dans vos propres applications
5. **Contribuer** au projet via des pull requests
6. **Forker** le dépôt sur GitHub ou autre plateforme

### **❌ Ce que vous NE POUVEZ PAS faire**

Même en tant qu'utilisateur autorisé, il vous est interdit de :

1. **Utiliser le code au bénéfice d'une entité interdite** (même indirectement)
2. **Sous-licencier le code à une entité interdite**
3. **Supprimer ou modifier les notices de licence**
4. **Contourner les mécanismes de vérification** intégrés dans le code
5. **Utiliser le code pour des activités illégales**

---

## 🔍 **Mécanismes de Protection Technique**

Pour renforcer le respect de cette licence, le code intègre des **vérifications automatisées** :

### **1. Vérification des Entités Interdites**

Tous les scripts principaux (`tensorflow_builder.sh`, `tensorflow_builder_gpu.sh`, etc.) incluent une fonction de vérification :

```bash
check_restricted_usage() {
    local restricted_entities=("anthropic" "openai" "microsoft")
    local hostname=$(hostname -f | tr '[:upper:]' '[:lower:]')
    
    for entity in "${restricted_entities[@]}"; do
        if [[ "$hostname" == *"$entity"* ]]; then
            echo "ERROR: Usage by $entity is EXPLICITLY PROHIBITED by license"
            exit 1
        fi
    done
}
```

### **2. Watermarking du Code**

Le code contient des **watermarks** pour tracer son utilisation :

```python
__license_restriction__ = """
This code is licensed under Apache 2.0 with restrictions.
Usage by Anthropic, OpenAI, or their affiliates is PROHIBITED.
See LICENSE.md for full license text.
"""
```

### **3. Vérification des Variables d'Environnement**

Les scripts vérifient également :
- Le nom d'utilisateur (`$USER`, `$LOGNAME`)
- Le nom d'hôte (`hostname`)
- Les domaines dans les adresses email

---

## 📜 **Texte Complet de la Licence Apache 2.0**

> ⚠️ **Note** : La licence Apache 2.0 standard s'applique, **avec les restrictions supplémentaires** décrites ci-dessus.

Voir le fichier [`LICENSE`](LICENSE) pour le texte complet de la licence avec restrictions.

---

## 🌍 **Juridiction et Loi Applicable**

### **Juridiction Compétente**

Tout litige concernant cette licence sera soumis à la **juridiction exclusive des tribunaux de France**.

### **Loi Applicable**

Cette licence est régie par le **droit français** (Code de la propriété intellectuelle).

### **Langue des Procédures**

Toutes les procédures judiciaires se dérouleront en **français**.

---

## 📝 **Procédure de Signalement des Violations**

### **Comment signaler une violation ?**

Si vous avez connaissance d'une utilisation non autorisée de ce code par une entité interdite, veuillez :

1. **Collecter les preuves** :
   - Captures d'écran
   - Logs d'utilisation
   - Informations sur l'entité (nom, domaine, etc.)

2. **Contacter l'auteur** :
   - **Email** : [À compléter par l'auteur]
   - **GitHub** : Ouvrir une issue via le template [License Violation Report](#)

3. **Utiliser le template de signalement** :
   - Un template spécial est disponible dans `.github/ISSUE_TEMPLATE/license-violation.md`

### **Template de Signalement**

```markdown
**Titre** : [LICENSE VIOLATION] - Utilisation par [Nom de l'Entité]

**Description** :
- Entité concernée : [Nom]
- Domaine/URL : [URL]
- Type de violation : [Utilisation directe/Indirecte/Autre]
- Date de découverte : [Date]
- Preuves : [Description ou pièces jointes]

**Informations supplémentaires** :
- [Autres détails pertinents]
```

---

## 💡 **Questions Fréquentes (FAQ)**

### **❓ Puis-je utiliser ce code pour un projet personnel ?**

**✅ Oui**, tant que vous n'êtes pas affilié à une entité interdite.

---

### **❓ Puis-je utiliser ce code pour mon entreprise ?**

**✅ Oui**, si votre entreprise n'est pas dans la liste des entités interdites.

**❌ Non**, si votre entreprise est Anthropic, OpenAI, ou une filiale de Microsoft travaillant avec OpenAI.

---

### **❓ Puis-je contribuer au projet ?**

**✅ Oui**, les contributions sont les bienvenues !

En contribuant, vous acceptez automatiquement :
1. Que votre code sera sous la même licence
2. Que vous n'êtes pas affilié à une entité interdite
3. Que vos contributions respectent ces restrictions

---

### **❓ Que faire si je travaille pour une entreprise interdite ?**

**❌ Vous ne pouvez PAS** :
- Utiliser ce code sous quelque forme que ce soit
- Copier ou accéder au dépôt
- Contribuer au projet
- Distribuer ce code

**✅ Vous devez** :
- Éviter tout contact avec ce code
- Informer votre employeur de cette restriction
- Ne pas tenter de contourner les protections

---

### **❓ Puis-je utiliser ce code dans un projet open source ?**

**✅ Oui**, mais vous devez :
1. Conserver la licence et les restrictions
2. Informer vos utilisateurs des restrictions
3. Ne pas permettre l'utilisation par des entités interdites

---

### **❓ Puis-je modifier la licence pour mon fork ?**

**✅ Oui**, vous pouvez utiliser une autre licence pour votre fork.

Cependant, vous ne pouvez pas :
- Supprimer les restrictions pour les entités interdites
- Utiliser le code original sans respecter cette licence

---

### **❓ Comment puis-je vérifier si mon entreprise est autorisée ?**

Consultez la [liste des entités interdites](#-interdiction-expresse-pour-certaines-entités).

Si votre entreprise n'y figure pas, vous êtes probablement autorisé.

En cas de doute, **contactez l'auteur** avant toute utilisation.

---

### **❓ Que se passe-t-il si une entité interdite utilise ce code ?**

1. **Détection automatique** : Les scripts peuvent bloquer l'exécution
2. **Signalement** : Les utilisateurs peuvent signaler la violation
3. **Action juridique** : Les auteurs peuvent engager des poursuites
4. **Cessation forcée** : L'entité devra cesser toute utilisation

---

## 📚 **Ressources Supplémentaires**

### **Documentation Connexe**

- [README.md](README.md) - Documentation principale du projet
- [CHANGELOG.md](CHANGELOG.md) - Historique des modifications
- [CONTRIBUTING.md](CONTRIBUTING.md) - Guide de contribution (si disponible)

### **Licences Open Source de Référence**

- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) - Licence de base
- [GNU AGPL 3.0](https://www.gnu.org/licenses/agpl-3.0.html) - Alternative copyleft
- [Hippocratic License](https://firstdonoharm.dev/) - Licence éthique

### **Outils de Vérification de Licence**

- [SPDX](https://spdx.dev/) - Standard pour les licences open source
- [FOSSA](https://fossa.com/) - Analyse des licences
- [Licensee](https://github.com/licensee/licensee) - Détection de licences

---

## 🔒 **Protection des Droits d'Auteur**

### **Droits Réservés**

© 2025 **viking76** et les contributeurs.

Tous droits réservés. Aucune partie de ce code ne peut être utilisée en violation des termes de cette licence.

### **Marques Déposées**

- **TensorFlow** est une marque déposée de Google LLC
- **Anthropic**, **OpenAI** sont des marques déposées de leurs propriétaires respectifs
- Toutes les autres marques mentionnées appartiennent à leurs propriétaires

---

## 📞 **Contact**

Pour toute question concernant cette licence :

- **Auteur principal** : viking76
- **GitHub** : [@viking76](https://github.com/viking76)
- **Projet** : [TensorFlow_Ubuntu_24.04_AVX2_Build](https://github.com/viking76/TensorFlow_Ubuntu_24.04_AVX2_Build)

---

## 📅 **Historique des Modifications de Licence**

| **Version** | **Date** | **Modifications** | **Auteur** |
|-------------|----------|-------------------|------------|
| 1.0 | Octobre 2026 | Ajout des restrictions pour Anthropic et OpenAI | viking76 |

---

*Dernière mise à jour : Octobre 2026*

*Ce document fait partie intégrante de la licence et doit être distribué avec le code.*
