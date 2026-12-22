# TP 2 · Réponses

Binôme :

## Question 1
Sans makemigrations django crée pas de migration, donc la base change pas et ca plante des qu'on utilise le nouveau champ (no such column). Si on oublie juste migrate c'est pareil, le fichier existe mais il est pas appliqué

## Question 2
Avec CASCADE tout le materiel de la categorie aurait été supprimé avec elle

## Question 3
Juste api_liste et api_detail, a cause de asdict. Les autres passent par les fonctions de catalogue.py qui ont gardé le meme nom et les memes parametres

## Question 4
10 requetes : 1 pour la liste et 1 par materiel pour aller chercher sa categorie (9). C'est le probleme N+1

## Question 5
Quand on parcourt le resultat (la boucle for du template ou de l'api), pas a l'appel de filtrer() car un QuerySet est paresseux

## Question 6
La vue c'est pas le seul moyen d'ecrire dans la base, y'a aussi l'admin, le shell, les commandes... La base elle bloque dans tout les cas

## Question 7
Un CheckConstraint regarde qu'une seule ligne a la fois, la faut comparer avec les autres reservations

## Question 8
Non, c'est fait pour le personnel qui gere le materiel. Un etudiant dans l'admin pourrait modifier les reservations des autres

## Question 9
Un refus c'est un cas prévu, l'appli marche normalement. ERROR c'est quand y'a un vrai bug

## Question 10
Les deux verifient en meme temps, voient que c'est libre et les deux reservations sont créées. Avec le verrou le 2eme attend (par contre sqlite ignore select_for_update, faut une base comme PostgreSQL)

## Question 11
Les mots de passe et les numeros de carte bancaire
