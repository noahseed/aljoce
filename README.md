# Aljoce

[Voir la galerie en ligne](https://aljoce.rondeau-cameira.fr/) · [Site WordPress d’origine](https://aljoce.wordpress.com/)

Aljoce est une galerie d’artiste peintre. Le site présente des huiles au couteau, des pastels et des techniques mixtes, avec une fiche et des photos pour chacune des 18 œuvres du catalogue.

Ce dépôt contient la version statique du site, hébergée sur un VPS. Les pages sont écrites en HTML et CSS, avec un petit script JavaScript pour l’année du copyright. Le formulaire de contact sur l’accueil passe par Formspree.

## Voir le site en local

Il faut Python 3, sans dépendance supplémentaire. Depuis la racine du dépôt :

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory public
```

Ouvrir [http://localhost:8000/](http://localhost:8000/). Le serveur local permet de vérifier l’affichage et les liens. Éviter d’envoyer le formulaire pour un simple test d’affichage : il utilise le service de contact du site.

## Mettre à jour la galerie

- [`works.json`](works.json) contient les textes et la liste des œuvres.
- [`public/images/`](public/images/) contient les photos référencées dans le catalogue.
- [`build.py`](build.py) génère l’accueil, les fiches dans [`public/oeuvres/`](public/oeuvres/), le sitemap et le fichier `robots.txt`.
- [`public/style.css`](public/style.css) et [`public/copyright.js`](public/copyright.js) sont modifiés directement.

Après une modification du catalogue ou des gabarits, lancer `python3 build.py`, puis vérifier les pages générées en local. Pour publier, déployer le contenu de `public/` sur le VPS : un commit sur GitHub ne suffit pas à mettre le site en ligne.

## Crédits

Œuvres © Aljoce. Site © Sébastien Rondeau Cameira.
