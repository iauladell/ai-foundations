# -*- coding: utf-8 -*-
"""
Created on Sun May 12 09:37:16 2024

@author: Mireia Ferrer i Iria Auladell
"""

#AIXÒ ÉS EL MATEIX CODI QUE EL PRINCIPAL PERÒ EN CONTES DE FER UNA DIVISIÓ BÀSICA
# DE 90-10, HEM IMPLEMENTAT UN K-FOLDS. TOT ESTÀ EXPLICAT AL INFORME TAMBÉ 
# (està explicat pas a pas com hem implementat aquest mètode, el perquè, com funciona...)

import os
import collections
from sklearn.model_selection import train_test_split
import shutil
import math

import numpy as np
from sklearn.model_selection import KFold


path = "data/emailsENRON/"
PHI = 6
K = 1
k_folds = 5
false_positive_total = 0;

path_ham_test = path + "HAM_TEST_PROVA/"
path_spam_test = path + "SPAM_TEST_PROVA/"


# Aqui assigno a unes variables els fitxers amb tota la informació
x_ham = os.listdir(path + "HAM/")
x_spam = os.listdir(path + "SPAM/")

X = np.array(x_ham + x_spam)  # Unim les dades de correus spam i ham
y = np.array(['ham'] * len(x_ham) + ['spam'] * len(x_spam))

kf = KFold(n_splits=k_folds, shuffle=True, random_state=42)

resultats_de_les_metriques = []  # Per guardar resultats de cada fold

for train_index, test_index in kf.split(X):
    X_train, X_test = X[train_index], X[test_index]
    y_train, y_test = y[train_index], y[test_index]
    
    X_train_ham = [f for f in X_train if 'ham' in f]
    X_train_spam = [f for f in X_train if 'spam' in f]
    X_test_ham = [f for f in X_test if 'ham' in f]
    X_test_spam = [f for f in X_test if 'spam' in f]

    #Ara, movem els emails de train als directoris corresponent. Hem creat noves carpetes per separar els de train i els de test i els de spam i ham

    def copiar_fitxers(llista_fitxers, directori_origen, directori_desti):
        for fitxer in llista_fitxers:
            path_origen = os.path.join(path, directori_origen, fitxer)
            path_desti = os.path.join(path, directori_desti, fitxer)
            shutil.copy(path_origen, path_desti)

    # Copiar els fitxers als directoris corresponents
    copiar_fitxers(X_test_ham, "HAM/", "HAM_TEST_PROVA/")
    copiar_fitxers(X_test_spam, "SPAM/", "SPAM_TEST_PROVA/")



    import re
    def preprocessar_text(text):
        """ Elimina números i caràcters no alfabètics del text. """
        # Ja convertim a minúscules en un altre lloc del codi, així que no ho repetim aquí
        text = re.sub(r'\d+', '', text)  # Eliminar números
        text = re.sub(r'[^\w\s]', '', text)  # Eliminar puntuacions excepte espais i subratllats
        return text

    #### TRANSFORMEM A MINUSCULES

    def convertir_a_minuscula(text):
        return text.lower()


    #APLIQUEM CODI DEL PROFESSOR AMB LES DADES DE ENTRENAMENT PER PODER ENTRENAR EL MODEL

    ham_counter = collections.Counter()
    spam_counter = collections.Counter()
    num_ham = num_spam = 0

    for f in X_train_ham:
        num_ham += 1
        with open(os.path.join(path, "HAM/", f), encoding="latin-1") as file:
           text_min = convertir_a_minuscula(file.read())
           text = preprocessar_text (text_min)
        ham_counter.update(text.split())


    for f in X_train_spam:
        num_spam += 1
        with open(os.path.join(path, "SPAM/", f), encoding="latin-1") as file:
            text_min = convertir_a_minuscula(file.read())
            text = preprocessar_text (text_min)
        spam_counter.update(text.split())


    total_paraules_ham = sum(ham_counter.values())
    total_paraules_spam = sum(spam_counter.values())
    vocabulari = set(ham_counter).union(set(spam_counter))
    cardinal_vocabulari = len(vocabulari)
    prob_ham = num_ham / (num_ham + num_spam)
    prob_spam = 1 - prob_ham

    #print(ham_counter["enron"])
    #print(total_paraules_ham)
    #print(total_paraules_spam)
    #print(cardinal_vocabulari)
    #print(prob_ham, prob_spam)



    #CALCULEM LES PROBABILITAS 

    #Primer de tot, amb les dades de entrenament, podem calcular les probabilitats de que surti cada paraula si es HAM, i si és SPAM
    #la Probabilitat de que sigui HAM i SPAM, ja les tenim calculades en el codi anterior


    def calcul_probabilitat_paraula(freq, total_paraules_classe, vocabulari, K):
        """
        Calcula la probabilitat de Laplace Smoothing per a una paraula que no està en el model.

        :param total_paraules_classe: Nombre total de paraules en la classe (HAM o SPAM).
        :param cardinal_vocabulari: Mida del vocabulari, que és el nombre de paraules úniques.
        :param K: Constant de suavitzat.
        :return: Probabilitat suavitzada per a una paraula que no existeix.
        """
        return(freq + K) / (total_paraules_classe + K * vocabulari)



    # La nostre idea ha estat crear una funcio que calcula les probabilitats condicionals amb Laplace Smoothing, tal i com diu a la presentació
    # Retorna un diccionari de Python on cada clau és una paraula del vocabulari i cada valor és la seva probabilitat condicional d'aparèixer en un email d'una classe determinada 
    def calcular_probabilitats_condicionals(counter, total_paraules, cardinal_vocabulari, K):
        # Creem un diccionari buit per guardar les probabilitats condicionals
        probabilitats_condicionals = {}
        # Iterem sobre cada paraula i la seva freqüència en el counter
        for paraula, freq in counter.items():
            # Calculem la probabilitat condicional amb Laplace Smoothing
            probabilitat = calcul_probabilitat_paraula(freq, total_paraules, cardinal_vocabulari, K)
            # Afegim la probabilitat al diccionari utilitzant la paraula com a clau
            probabilitats_condicionals[paraula] = probabilitat
        # Retornem el diccionari de probabilitats condicionals
        return probabilitats_condicionals
        

    prob_paraules_dades_ham = calcular_probabilitats_condicionals(ham_counter, total_paraules_ham, cardinal_vocabulari, K)
    prob_paraules_dades_spam = calcular_probabilitats_condicionals(spam_counter, total_paraules_spam, cardinal_vocabulari, K)

    #Ara be, hi ha una cosa que no es te en conta que és la probabilitat de un paraula
    #que no es troba en el vocabulari, en els mails de HAM o SPAM. Per evitar que
    #el resultat sigui 0, ja que si el total de paraules es 0, la probabilitat és 0
    #Llavors, el que fem es considerar una probabilitat de default que te en conta
    #el valor de K



    # Si la paraula que buesquem no esta en ningun dels emails, llavors, no considerem una prob nula, sino que és una petita probabilitat no nul·la donada per la fórmula de Laplace Smoothing.

    prob_default_ham = calcul_probabilitat_paraula(0,total_paraules_ham, cardinal_vocabulari, K)
    prob_default_spam = calcul_probabilitat_paraula(0,total_paraules_spam, cardinal_vocabulari, K)

    #serveix com a representació del nostre model entrenat. Emagatzema tota la informació necessària per fer prediccions sobre nous exemples  que no formaven part del conjunt d'entrenament. 
    model_inicial_naive_bayes = {
        'prob_ham': prob_ham, # probabilitat de que el correu sigui HAM 
        'prob_spam': prob_spam, # probabilitat de que el correu sigui SPAM
        'prob_paraules_dades_ham': prob_paraules_dades_ham, # diccionari que conté les probabilitats condicionals de cada paraula donada que el correu sigui HAM
        'prob_paraules_dades_spam': prob_paraules_dades_spam, # diccionari que conté les probabilitats condicionals de cada paraula donada que el correu sigui SPAM
        'cardinal_vocabulari': cardinal_vocabulari, # mida total del vocabulari (= nombre de paraules úniques que apareixen en tots els correus de TRAIN)
        'prob_default_ham' : prob_default_ham,
        'prob_default_spam' : prob_default_spam
    }

    #Tambe hem creat una funció per a poder determinar si un correu es SPAM o HAM. Hem tingut en conta la constant PHI
    #tambe tenim en conta els logaritmes per evitar underflow i que podem comparar només els numeradors del
    #calcul de la probabilitat, ja que els denominadors son tots iguals. 


    def classificar_email(email_a_predir, model, PHI):
        prob_ham_log = math.log(model['prob_ham'])
        prob_spam_log = math.log(model['prob_spam'])
        
        # Utilitzem logaritmes per evitar underflow en la multiplicació de probabilitats petites
        for paraula in email_a_predir.split():
            prob_ham_log += math.log(model['prob_paraules_dades_ham'].get(paraula, model['prob_default_ham']))
            prob_spam_log += math.log(model['prob_paraules_dades_spam'].get(paraula, model['prob_default_spam']))

        # Comparar els logaritmes ajustats per PHI
        return 'spam' if prob_spam_log > prob_ham_log + math.log(PHI) else 'ham'

    #ARA, AMB LES DADES DE TEST, per cada email, hem de classificar-lo segons el nostre model. Després,
    #hem de comparar-lo amb la etiqueta real per veure si ens ha sortit un resultat correcte o no i en funcio d'aquest,
    #hem d'anar actualitzant les diferents mètriques.


    # Funció per aplicar la classificació i actualitzar les mètriques
    def fer_classificacio_i_actualitzar_comptadors(emails, etiquetes, model, PHI):
        true_positives = 0
        false_positives = 0
        true_negatives = 0
        false_negatives = 0

        for email, etiqueta_real in zip(emails, etiquetes): #el zip(emails, etiquetes) combina cada correu electrònic amb la seva corresponent etiqueta. Això permet que dins del bucle, per cada iteració, tinguis una variable email que conté el text d'un correu electrònic i una variable etiqueta_real que conté l'etiqueta ('ham' o 'spam') d'aquell correu
            predicció = classificar_email(email, model, PHI)
            if predicció == 'spam' and etiqueta_real == 'spam':
                true_positives += 1
            elif predicció == 'spam' and etiqueta_real == 'ham':
                false_positives += 1
            elif predicció == 'ham' and etiqueta_real == 'ham':
                true_negatives += 1
            elif predicció == 'ham' and etiqueta_real == 'spam':
                false_negatives += 1

        return true_positives, false_positives, true_negatives, false_negatives

    #quan jo tinc X_test, el que tinc és la direccio del fitxer, per la qual cosa, quan passava 
    #X_test i després buscava la paraula, llavors aquesta paraula no era una paraula del text
    #sino que eera la direccio del fitxer. És per aixo que els resultats em donaven malament ja que 
    #tota l'estona calculava la probabilitat per defecte (ja que no trobava la paraula en el diccionari)
    #i com que aquesta era major per HAM que per SPAN, totes les prediccions me les posava a 
    #HAM per la qual cosa, només tenia TRUE_NEGATIVE I FALSE_NEGATIVE (tots els que realment  eren
    #SPAM, em sortien com FASE_NEGATIVE, mentres que els que  realment eren HAM, mels posava com a
    #TRUE_NEGATIVE

    #després de fer aixo, finalment he pogut fer una comada per a poder llegir el fitxer i he pogut obtenir els
    #resultats desitjats. 

    def llegir_i_eliminar_continguts_carpeta(carpeta):
        files = os.listdir(carpeta)
        contents = []
        for file in files:
            path_complet = os.path.join(carpeta, file)
            with open(path_complet, 'r', encoding='latin-1') as f:
                text_min = convertir_a_minuscula(f.read())
                text = preprocessar_text (text_min)
                contents.append(text)
            os.remove(path_complet)
        return contents

    # Llegir els correus de test des de les carpetes específiques
    x_test_ham = llegir_i_eliminar_continguts_carpeta(path_ham_test)
    x_test_spam = llegir_i_eliminar_continguts_carpeta(path_spam_test)



    # Combina els correus en una sola llista i crea les etiquetes corresponents
    X_test = x_test_ham + x_test_spam

    y_test = ['ham'] * len(x_test_ham) + ['spam'] * len(x_test_spam)

    # Suposem que ja tens la llista de correus electrònics de prova i les seves etiquetes
    # Ara apliquem la classificació i actualitzem les mètriques
    resultats_metriques = fer_classificacio_i_actualitzar_comptadors(X_test, y_test, model_inicial_naive_bayes, PHI)
    
    false_positive_total += resultats_metriques[1]
     
   # print(f"Quantitat de True Positives: {resultats_metriques[0]}")
   # print(f"Quantitat de False Positives: {resultats_metriques[1]}")
    #print(f"Quantitat de True Negatives: {resultats_metriques[2]}")
    #print(f"Quantitat de False Negatives: {resultats_metriques[3]}")

    def calcula_metriques(tp, fp, tn, fn, l=50):
        
        tot_ham = tn+fp
        tot_spam = tp+fn
        total = tot_ham + tot_spam
        
        accuracy = (tp + tn) / total if total > 0 else 0
        false_positive_rate = fp / tot_ham if tot_ham > 0 else 0
        false_negative_rate = fn / tot_spam if tot_spam > 0 else 0
        
        werr = (l*fp + fn)/(l*tot_ham+tot_spam);
        if werr == 0:
            werr = 0.00001;
            
        werr_base  = tot_spam/(l*tot_ham+tot_spam);
        total_cost_ratio = werr_base/werr
        

        return accuracy, false_positive_rate, false_negative_rate, total_cost_ratio,tot_ham,tot_spam,total

    # Calcula les mètriques utilitzant la funció definida
    accuracy, false_positive_rate, false_negative_rate, total_cost_ratio, tot_ham, tot_spam, total = calcula_metriques(*resultats_metriques)

    # Mostrar els resultats
   # print (                            )
    #print (f'K_fold : {k_folds}')
    #print (               )
    #print("-------------- RESULTATS ---------------")
    #print(f"Nombre de missatges: {total} ({tot_ham}H, {tot_spam}S)")

    #print(f"Accuracy (%): {accuracy * 100:.2f}")
    #print(f"False Positive Rate (%): {false_positive_rate * 100:.2f} ({resultats_metriques[1]})")
    #print(f"False Negative Rate (%): {false_negative_rate * 100:.2f} ({resultats_metriques[3]})")
    #print(f"Total Cost Ratio (l = {50}): {total_cost_ratio:.4f}")
    #print("---------------------------------------")
    
    
    resultats_de_les_metriques.append((accuracy, false_positive_rate, false_negative_rate,total_cost_ratio))
  
print (                            )
mitjana_accuracy = np.mean([result[0] for result in resultats_de_les_metriques])
print(f'La mitjana del Accuracy en {k_folds} folds: {mitjana_accuracy*100:.2f}')

mitjana_fpr = np.mean([result[1] for result in resultats_de_les_metriques])
print(f'La mitjana del FPR en {k_folds} folds: {mitjana_fpr*100:.2f}')

mitjana_fnr = np.mean([result[2] for result in resultats_de_les_metriques])
print(f'La mitjana del FNR en {k_folds} folds: {mitjana_fnr*100:.2f}')

mitjana_tcr = np.mean([result[3] for result in resultats_de_les_metriques])
print(f'La mitjana del TCR en {k_folds} folds: {mitjana_tcr:.4f}')

false_positive_mitj = false_positive_total/k_folds
print(f'La mitjana del FP en {k_folds} folds: {false_positive_mitj:.4f}')
