# LinkedIn Scraper API

Une API REST construite avec FastAPI pour extraire des profils LinkedIn en utilisant [fast-linkedin-scraper](https://github.com/stickerdaniel/fast-linkedin-scraper).

## Fonctionnalités

- 🚀 API REST avec FastAPI
- 🐳 Containerisé avec Docker
- 🔍 Extraction de profils LinkedIn complets
- 📊 Documentation automatique avec Swagger
- 🛡️ Gestion d'erreurs robuste
- 🐛 Logs de debugging intégrés

## Installation

### Prérequis
- Docker et Docker Compose
- Un compte LinkedIn actif

### Démarrage rapide

1. Clonez le repository
```bash
git clone <your-repo-url>
cd weneedsScrapper
```

2. Lancez avec Docker Compose
```bash
docker-compose up --build
```

3. L'API sera disponible sur `http://localhost:8100`

## Utilisation

### Obtenir votre cookie LinkedIn

1. Connectez-vous sur LinkedIn dans votre navigateur
2. Ouvrez les outils développeur (F12)
3. Allez dans l'onglet Application → Cookies → `https://www.linkedin.com`
4. Copiez la valeur complète du cookie `li_at`

### Endpoints

#### 1. Test de l'API
```bash
GET http://localhost:8100/health
```

#### 2. Test de validité du cookie
```bash
POST http://localhost:8100/test-cookie
Content-Type: application/json

{
  "li_at_cookie": "your_li_at_cookie_here"
}
```

#### 3. Extraire un profil LinkedIn
```bash
POST http://localhost:8100/scrape-profile
Content-Type: application/json

{
  "profile_url": "https://linkedin.com/in/profile-url",
  "li_at_cookie": "your_li_at_cookie_here",
  "headless": true,
  "wait_time": 5000
}
```

### Documentation interactive

Accédez à `http://localhost:8100/docs` pour la documentation Swagger interactive.

## Structure du projet

```
weneedsScrapper/
├── main.py              # Application FastAPI principale
├── start.py             # Script de démarrage
├── requirements.txt     # Dépendances Python
├── Dockerfile          # Configuration Docker
├── docker-compose.yml  # Orchestration Docker
├── .dockerignore       # Fichiers ignorés par Docker
├── .env.example        # Exemple de variables d'environnement
└── README.md           # Ce fichier
```

## Configuration

### Variables d'environnement (optionnel)

Copiez `.env.example` vers `.env` et personnalisez :

```bash
cp .env.example .env
```

### Paramètres de scraping

- `headless`: Mode navigateur sans interface (recommandé: `true`)
- `wait_time`: Temps d'attente en millisecondes (défaut: 5000)

## Données extraites

L'API extrait les informations suivantes d'un profil LinkedIn :

- **Informations personnelles** : Nom, titre, localisation
- **Expériences professionnelles** : Postes, entreprises, dates, descriptions
- **Formation** : Écoles, diplômes, dates
- **Compétences et intérêts**
- **Langues parlées**
- **Récompenses et certifications**
- **Informations de contact** (si disponibles)

## Troubleshooting

### Erreurs communes

#### "Invalid or expired li_at cookie"
- Récupérez un nouveau cookie depuis LinkedIn
- Vérifiez que le cookie est complet (200+ caractères)
- Assurez-vous d'être connecté sur LinkedIn

#### "Sections vides" dans les résultats
- Le profil peut être privé ou restreint
- LinkedIn a pu détecter le scraping
- Le cookie n'a pas les bonnes permissions

#### "BrowserType.launch: Target page has been closed"
- N'utilisez pas `headless: false` dans Docker
- Gardez `headless: true` pour l'environnement conteneurisé

### Logs de debug

Pour voir les logs détaillés :

```bash
docker-compose logs -f
```

## Limitations

- **Respect des conditions d'utilisation** : Utilisez cette API de manière responsable
- **Limites de taux** : LinkedIn peut limiter les requêtes fréquentes
- **Cookies temporaires** : Les cookies `li_at` expirent régulièrement
- **Profils privés** : Certaines informations peuvent ne pas être accessibles

## Développement

### Développement local

```bash
# Installer les dépendances
pip install -r requirements.txt

# Lancer en mode développement
python start.py
```

### Contribution

1. Forkez le projet
2. Créez une branche pour votre fonctionnalité
3. Commitez vos changements
4. Poussez vers la branche
5. Ouvrez une Pull Request

## Technologies utilisées

- **FastAPI** - Framework API moderne et rapide
- **Playwright** - Automatisation de navigateur
- **Docker** - Containerisation
- **Python 3.12** - Langage de programmation
- **Pydantic** - Validation des données

## Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## Avertissement

⚠️ **Important** : Respectez les conditions d'utilisation de LinkedIn et les lois applicables. Cette API est fournie à des fins éducatives et de développement. L'utilisateur est responsable de l'utilisation qu'il en fait.