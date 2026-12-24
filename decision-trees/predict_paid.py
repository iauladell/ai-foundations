# -*- coding: utf-8 -*-
"""
Created on Thu Mar 14 16:11:43 2024

@author: Mireia Ferrer i Iria Auladell
"""

import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

data = pd.read_csv("data/insurance.csv")

y = data['paid']
X = data.drop('paid', axis=1)

enc = OrdinalEncoder()
X = enc.fit_transform(X)

from sklearn.preprocessing import LabelEncoder
label_encoder = LabelEncoder()
y = label_encoder.fit_transform(y)

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, accuracy_score

model = DecisionTreeClassifier()  # deixem parametres per defecte
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

matriu_confusio = confusion_matrix(y_test, y_pred)

print(f'La matriu de confusió de les dades de test és: \n {matriu_confusio}')
accuracy = accuracy_score(y_test, y_pred)

print (         )
print(f'La exactitud del nostre model respecte les dades de test es: {accuracy}')

print (    )

from sklearn.metrics import  precision_score, recall_score
precisio = precision_score(y_test, y_pred, average='binary')
print(f'La precisió del model es: {precisio}')
recall = recall_score(y_test, y_pred, average='binary')
print(f'La revocació del model és: {recall}')


# exercici 6

data_mod = data.drop(['patient','charges'], axis=1)


X_mod = data_mod.drop('paid', axis=1)
y_mod = data_mod['paid']

enc_2 = OrdinalEncoder()
X_mod = enc_2.fit_transform(X_mod)

label_encoder_2 = LabelEncoder()
y_mod = label_encoder_2.fit_transform(y_mod)

X_mod_train, X_mod_test, y_mod_train, y_mod_test = train_test_split(X_mod, y_mod, test_size=0.3)


nou_model = DecisionTreeClassifier()  # deixem parametres per defecte
nou_model.fit(X_mod_train, y_mod_train)

y_mod_pred = nou_model.predict(X_mod_test)

matriu_confusio_mod = confusion_matrix(y_mod_test, y_mod_pred)

print (       )
print ('Els resultats de les mètriques eliminant les variables patient i charges son: ')
print (           )
print(f'La matriu de confusió de les dades de test és: \n {matriu_confusio_mod}')

accuracy_mod = accuracy_score(y_mod_test, y_mod_pred)

print (         )
print(f'La exactitud del nostre model respecte les dades de test es: {accuracy_mod}')

print (    )

precisio_mod = precision_score(y_mod_test, y_mod_pred, average='binary')
print(f'La precisió del model es: {precisio_mod}')
recall_mod = recall_score(y_mod_test, y_mod_pred, average='binary')
print(f'La revocació del model és: {recall_mod}')

#exercici 7

data_millorada = data.drop(['patient', 'sex' ], axis=1)

X_mill = data_millorada.drop('paid', axis=1)
y_mill = data_millorada['paid']

enc_3 = OrdinalEncoder()
X_mill = enc_3.fit_transform(X_mill)

label_encoder_3 = LabelEncoder()
y_mill = label_encoder_3.fit_transform(y_mill)

X_mill_train, X_mill_test, y_mill_train, y_mill_test = train_test_split(X_mill, y_mill, test_size=0.3)


model_millorat = DecisionTreeClassifier(
    max_depth=5,
    min_samples_split= 20,
    min_samples_leaf=8,
    random_state=20
    ) 
model_millorat.fit(X_mill_train, y_mill_train)

y_mill_pred = model_millorat.predict(X_mill_test)

matriu_confusio_mill = confusion_matrix(y_mill_test, y_mill_pred)

print (       )
print ('Els resultats de les mètriques eliminant les variables patient i sex son: ')
print (           )
print(f'La matriu de confusió de les dades de test és: \n {matriu_confusio_mill}')

accuracy_mill = accuracy_score(y_mill_test, y_mill_pred)

print (         )
print(f'La exactitud del nostre model respecte les dades de test es: {accuracy_mill}')

print (    )

precisio_mill = precision_score(y_mill_test, y_mill_pred, average='binary')
print(f'La precisió del model es: {precisio_mill}')
recall_mill = recall_score(y_mill_test, y_mill_pred, average='binary')
print(f'La revocació del model és: {recall_mill}')









#mostrem corba ROC


fsize = 2 #crea una variable fsize igual a 2. Necessari per una correcta visualització de la corba ROC
import pylab as pl #importem lliberia pylab
from sklearn.metrics import roc_curve, auc #importem corves ROC.
y_score = model_millorat.predict_proba(X_mill_test)[:,1] #Fa la predicció
fpr, tpr, _ = roc_curve(y_mill_test, y_score) #Calcula fpr i tpr
roc_auc = auc(fpr, tpr) #Calcula la àrea sota la corba ROC (roc_auc)
pl.figure(figsize=(fsize*2, fsize*2)) #crea una figura
pl.plot(fpr, tpr, color='darkorange', #crea una grafica amb (fpr.tpr)
lw=2, label='Corba ROC (area = %0.2f)' % roc_auc) #afegeix una llegenda amb la area calculada anteriorment
pl.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--') # crea una linea amb punts (0.0) i (1.1)
pl.xlim([0.0, 1.0]) #limita els eixos x
pl.ylim([0.0, 1.05]) #i a [0.0. 1.0]
pl.xlabel('Ratio Falsos Positius') #Posem títols
pl.ylabel('Ratio Verdaders Positius') #Posem títols
pl.legend(loc="lower right") #posem llegenda
pl.show() #mostrem la gràfica












