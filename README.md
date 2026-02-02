# Veille institutionnelle & analyse des politiques publiques

Ce dépôt fournit un socle d'automatisation pour la veille législative et réglementaire ciblant les collectivités urbaines. Il collecte des sources institutionnelles (JO, Assemblée nationale, Sénat, ministères), détecte les textes pertinents, extrait des éléments clés (articles, mots-clés, amendements) et génère des notes de synthèse comparatives avant/après.

## Objectifs
- Scruter **JO**, **Assemblée nationale**, **Sénat**, **sites ministériels**.
- Détecter automatiquement les textes impactant les collectivités urbaines.
- Extraire : **articles clés**, **mots-clés**, **amendements**.
- Produire des **notes de synthèse comparatives** (avant / après amendements).

## Démarrage rapide

```bash
python -m veille.run --config config/sources.json --output docs/dernier_rapport.md
```

## Envoi quotidien par email

1. Renseignez la configuration SMTP dans `config/email.json` (exemple préconfiguré pour Gmail).
2. Exportez le mot de passe SMTP dans une variable d'environnement :

```bash
export VEILLE_SMTP_PASSWORD="votre-mot-de-passe"
```

3. Lancez l'envoi manuel (génération + email) :

```bash
scripts/daily_digest.sh
```

4. Planifiez l'exécution quotidienne avec `cron` :

```bash
crontab -e
```

Ajoutez la ligne suivante pour un envoi chaque jour à 7h :

```cron
0 7 * * * /workspace/betatest/scripts/daily_digest.sh >> /workspace/betatest/docs/cron.log 2>&1
```

## Structure
- `veille/` : pipeline de collecte, normalisation, analyse.
- `config/sources.json` : sources et filtres.
- `config/email.json` : paramètres SMTP (email quotidien).
- `docs/` : rapports générés.
- `scripts/` : scripts d'orchestration.

## Remarques
- Pour Gmail, utilisez un **mot de passe d'application** et activez l'authentification SMTP (les mots de passe classiques peuvent être refusés).
- Les connecteurs sont basés sur des flux RSS/Atom et pages HTML publiques.
- Les règles de détection sont configurables et peuvent être remplacées par un classifieur.
