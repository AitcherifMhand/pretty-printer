(_English below_)

# Exemples

Ce dépôt contient de petits exemples de code source sur lesquels
tester votre code. Ces petits exemples de « programmes » en syntaxe
JavaScript sont dans le répertoire `src`. Les numéros des exemples
proposent un ordre dans lequel ajouter les constructions du langage
dans vos outils.

`src` contient également un `Makefile` utilisant les outils `babylon`
et `jq` :

-   pour chaque source `*.js`, le `Makefile` permet de générer son AST
    `*.json` en utilisant `babylon`,
-   pour chaque AST `*.json`, le `Makefile` permet aussi de générer
    une version « compacte » `*-compact.json` en supprimant plein
    d’informations qui ne seront pas utiles pour nos projets.

`parser` contient une page web simple qui permet d’utiliser le parser
de babel directement dans un navigateur si vous ne voulez pas ou ne
pouvez pas installer simplement babylon / babel-parser. Il contient un
`Makefile` pour charger la dernière version de `babel.js`.

# Examples

This repository contains small source code examples to test your code. These
small "program" examples in JavaScript syntax are located in the `src` directory.
The numbers of the examples suggest an order in which to add language
constructions to your tools.

`src` also contains a `Makefile` that uses the `babylon` and `jq` tools:

-   For each `*.js` source, the `Makefile` generates its AST `*.json` using
    `babylon`,
-   For each AST `*.json`, the `Makefile` also generates a "compact" version
    `*-compact.json` by removing a lot of information that will not be useful
    for our projects. 

`parser` contains a simple web page that allows you to use the babel parser
directly in a browser if you do not want to or cannot easily install babylon /
babel-parser. It contains a Makefile to load the latest version of `babel.js`.

