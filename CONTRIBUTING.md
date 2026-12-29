# 📝 Guide de Contribution

**Merci de votre intérêt pour contribuer à ce projet !**

Avant de contribuer, veuillez **lire attentivement** ce guide et la [licence](LICENSE) du projet.

---

## ⚠️ **RESTRICTIONS DE LICENCE IMPORTANTES**

### 🚫 Entités Interdites

**IL EST STRICTEMENT INTERDIT** aux entités suivantes de contribuer à ce projet :

| **Entité** | **Raison** |
|------------|------------|
| Anthropic PBC (et toutes filiales) | Utilisation non éthique de données ouvertes |
| OpenAI LP | Utilisation non éthique de données ouvertes |
| OpenAI Inc. | Utilisation non éthique de données ouvertes |
| OpenAI Global, LLC | Utilisation non éthique de données ouvertes |
| Microsoft Corporation | **Uniquement pour les activités liées à OpenAI** |

### ❌ Ce que vous NE POUVEZ PAS faire

Si vous êtes affilié à une entité interdite, vous **ne pouvez PAS** :
- [ ] Soumettre des pull requests
- [ ] Ouvrir des issues
- [ ] Commenter sur les discussions
- [ ] Forker le dépôt
- [ ] Utiliser le code sous quelque forme que ce soit

**Toute contribution d'une entité interdite sera immédiatement rejetée et signalée.**

---

## ✅ **Comment Contribuer (pour les utilisateurs autorisés)**

### 1. Signaler un Bug

Si vous trouvez un bug, veuillez :

1. **Vérifier les issues existantes** pour éviter les doublons
2. **Créer une nouvelle issue** avec :
   - Un titre clair et descriptif
   - Une description détaillée du problème
   - Les étapes pour reproduire
   - Votre environnement (OS, versions, etc.)
   - Des logs ou captures d'écran si pertinent

### 2. Proposer une Fonctionnalité

Pour proposer une nouvelle fonctionnalité :

1. **Ouvrir une issue** avec le label `enhancement`
2. **Décrivez** :
   - Le problème que cela résout
   - La solution proposée
   - Les avantages
   - Les éventuels inconvénients

### 3. Soumettre une Pull Request

Pour soumettre une PR :

1. **Forker le dépôt** sur GitHub
2. **Créer une branche** avec un nom descriptif :
   ```bash
   git checkout -b feature/ma-nouvelle-fonctionnalite
   git checkout -b fix/nom-du-bug
   ```
3. **Faire vos modifications** en suivant les bonnes pratiques
4. **Tester vos changements** localement
5. **Commiter avec des messages clairs** :
   ```bash
   git commit -m "feat: ajouter vérification de compatibilité CUDA 13"
   git commit -m "fix: corriger erreur de compilation avec llvm-18"
   ```
6. **Pousser vers votre fork** :
   ```bash
   git push origin feature/ma-nouvelle-fonctionnalite
   ```
7. **Ouvrir une Pull Request** vers la branche `main` du dépôt original

---

## 📋 **Bonnes Pratiques de Contribution**

### 1. Style de Code

- **Bash** : Suivre le style existant dans les scripts
- **Python** : Respecter PEP 8
- **Commentaires** : Ajouter des commentaires clairs et utiles
- **Documentation** : Mettre à jour la documentation si nécessaire

### 2. Tests

- **Tester localement** avant de soumettre
- **Vérifier les scripts** avec shellcheck (pour Bash)
- **S'assurer que le code fonctionne** sur Ubuntu 20.04 et 24.04

### 3. Messages de Commit

Utiliser le format [Conventional Commits](https://www.conventionalcommits.org/) :

- `feat:` - Nouvelle fonctionnalité
- `fix:` - Correction de bug
- `docs:` - Modification de la documentation
- `style:` - Changements de style (pas de logique)
- `refactor:` - Refactorisation du code
- `perf:` - Amélioration des performances
- `test:` - Ajout ou modification de tests
- `chore:` - Autres changements

**Exemples :**
```bash
git commit -m "feat: ajouter support CUDA 13.0"
git commit -m "fix: corriger vérification AVX2"
git commit -m "docs: mettre à jour README avec nouvelles versions"
```

---

## 🔍 **Processus de Revue**

### 1. Revue des Pull Requests

Toutes les PR seront revues par les maintainers. Voici ce que nous vérifions :

- [ ] Le code fonctionne correctement
- [ ] Le code suit les bonnes pratiques
- [ ] La documentation est mise à jour
- [ ] Les tests passent
- [ ] La PR ne viole pas la licence

### 2. Temps de Réponse

- **Issues** : Réponse sous 2-3 jours
- **Pull Requests** : Revue sous 3-5 jours
- **Questions** : Réponse sous 1-2 jours

### 3. Critères d'Acceptation

Pour qu'une PR soit acceptée :

1. **Fonctionnalité** : Le code doit fonctionner comme attendu
2. **Qualité** : Le code doit être propre et bien documenté
3. **Compatibilité** : Ne doit pas casser les fonctionnalités existantes
4. **Licence** : Doit respecter les termes de la licence

---

## 📄 **Structure du Projet**

```
TensorFlow_Ubuntu_24.04_AVX2_Build/
├── LICENSE                    # Licence du projet (À LIRE !)
├── LICENSE.md                # Documentation de la licence
├── README.md                 # Documentation principale
├── CHANGELOG.md              # Historique des modifications
├── CONTRIBUTING.md           # Ce fichier
├── DEPENDENCY_SUMMARY.md     # Résumé des dépendances
│
├── tensorflow_builder.sh     # Script de build CPU principal
├── tensorflow_builder_gpu.sh # Script de build GPU
├── tensorflow_builder_with_benchmarks.sh  # Script avec benchmarks
│
├── benchmark.py              # Script de benchmark simple
├── advanced_benchmark.py     # Script de benchmark avancé
├── simple_benchmark.py       # Script de benchmark basique
├── test_environment.py       # Tests de l'environnement
│
└── .github/
    └── ISSUE_TEMPLATE/
        └── license-violation.md  # Template pour signaler les violations
```

---

## 🎯 **Domaines de Contribution**

Voici les domaines où nous avons besoin d'aide :

### 1. Amélioration des Scripts

- [ ] Support de nouvelles versions de TensorFlow
- [ ] Optimisation des flags de compilation
- [ ] Meilleure gestion des erreurs
- [ ] Support de nouvelles architectures CPU
- [ ] Amélioration des vérifications de compatibilité

### 2. Documentation

- [ ] Traduction en d'autres langues
- [ ] Ajout d'exemples d'utilisation
- [ ] Création de tutoriels vidéo
- [ ] Amélioration de la documentation existante

### 3. Tests et Benchmarks

- [ ] Ajout de nouveaux tests
- [ ] Amélioration des benchmarks existants
- [ ] Comparaison avec d'autres méthodes de build
- [ ] Tests de compatibilité

### 4. Fonctionnalités Avancées

- [ ] Support de CUDA 13.x
- [ ] Build pour d'autres distributions Linux
- [ ] Intégration avec Docker
- [ ] Automatisation du déploiement

---

## 🚀 **Premières Contributions**

Si vous débutez, voici quelques bonnes premières contributions :

1. **Corriger des fautes de frappe** dans la documentation
2. **Améliorer les messages d'erreur** dans les scripts
3. **Ajouter des commentaires** dans le code
4. **Mettre à jour les versions** dans la documentation
5. **Traduire la documentation** en anglais

---

## 📞 **Contact**

Pour toute question concernant les contributions :

- **GitHub** : [@viking76](https://github.com/viking76)
- **Email** : [À compléter par l'auteur]
- **Discussions** : Ouvrir une discussion sur GitHub

---

## 💡 **Ressources Utiles**

- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub Flow](https://docs.github.com/en/get-started/quickstart/github-flow)
- [ShellCheck](https://www.shellcheck.net/) - Pour vérifier les scripts Bash
- [PEP 8](https://peps.python.org/pep-0008/) - Style guide Python

---

## 🙏 **Remerciements**

Merci à tous les contributeurs qui aident à améliorer ce projet !

Votre contribution, quelle que soit sa taille, est précieuse.

---

*Dernière mise à jour : Octobre 2026*
