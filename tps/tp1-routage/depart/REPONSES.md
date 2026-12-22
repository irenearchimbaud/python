# TP 1 · Réponses

Binôme :

## Question 1
config c'est le projet, donc les reglages et les urls du site. reservations c'est une appli dedans avec le code metier (vues, catalogue, templates), un projet peut en avoir plusieurs

## Question 2
/etat/ marche encore car la route importe direct la vue. Par contre les templates sont plus trouvé, on a une erreur TemplateDoesNotExist (500)

## Question 3
On peut pas oublier le cas d'erreur, avec None ca planterai plus loin et on saurait pas trop pourquoi. La on fait juste un try/except

## Question 4
Ca oblige a nommer les arguments, filtrer(texte="mac") et pas filtrer("mac"), comme ca on inverse pas les deux

## Question 5
Si on change l'adresse dans urls.py les liens suivent tout seul, sinon faut modifier tous les templates

## Question 6
Le chemin c'est pour identifier une ressource precise, ?q= c'est pour les trucs optionnels genre filtre, recherche ou tri

## Question 7
catalogue.py c'est du python pur il connait pas le web. C'est la vue qui choisi quoi repondre, d'ailleurs l'api renvoie du json et pas la page 404

## Question 8
ord-0001 : c'est le routeur de django, aucune route correspond a cause du convertisseur. ZZZ-9999 : la route est bonne mais c'est la vue fiche qui leve Http404

## Question 9
/etat/ va sur la nouvelle route car django prend la premiere qui correspond et "etat" est un slug valide. Donc notre vue etat est plus jamais appelée

## Question 10
L'appli mobile attend du json, elle saurait pas lire une page html
