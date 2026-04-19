[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/MbhgDorF)
# Exercice : Analyse de logs d'entraînement IA

## Résumé

Cet exercice propose aux apprenants d'analyser un fichier de logs généré lors d'un entraînement d'un modèle d'intelligence artificielle (IA). Le fichier log contient des entrées horodatées avec différents niveaux de gravité (INFO, WARNING, ERROR, CRITICAL) et relate les différentes étapes du pipeline d'entraînement :

- Initialisation du pipeline IA
- Chargement et prétraitement des données
- Gestion des erreurs (valeurs manquantes, latence réseau, espace disque, surchauffe, etc.)
- Suivi de la progression de l'entraînement (époques, loss)
- Problèmes matériels (surchauffe, mémoire GPU saturée)

L'objectif de l'exercice est d'apprendre à :

- Lire et interpréter des logs techniques
- Identifier les différentes étapes d'un pipeline d'entraînement IA
- Repérer et comprendre les messages d'erreur et d'avertissement
- Proposer des solutions ou des analyses à partir des incidents rencontrés

## Consignes

1. Parcourez le fichier `log.txt` fourni.
2. Repérez les différentes catégories de messages (INFO, WARNING, ERROR, CRITICAL).
3. Identifiez les incidents majeurs survenus lors de l'entraînement.
4. Proposez des explications ou des solutions pour chaque incident critique ou erreur.
5. Rédigez un court rapport synthétique sur le déroulement de l'entraînement et les points d'amélioration possibles.

## Objectifs pédagogiques

- Développer des compétences d'analyse de logs
- Comprendre le déroulement d'un entraînement IA en conditions réelles
- Savoir réagir face à des incidents techniques fréquents dans le domaine du machine learning

---

Fichier à analyser : `log.txt`
