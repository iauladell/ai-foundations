# -*- coding: utf-8 -*-
"""
Created on Thu Mar 14 10:33:28 2024

@author: Mireia Ferrer i Iria Auladell
"""

#exercici 1 i 2

import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

data = pd.read_csv("data/insurance.csv")

y = data['charges']
X = data.drop('charges', axis=1)

# Codi per transformar dades categòriques a numèriques
enc = OrdinalEncoder()
X = enc.fit_transform(X)  # Si el transformem no coneixem totes les categories i no pot funcionar

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)


from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score, mean_absolute_percentage_error


model = DecisionTreeRegressor()  # deixem parametres per defecte
model.fit(X_train, y_train)

y_pred_train = model.predict(X_train)
y_pred_test = model.predict(X_test)

r2_train = r2_score(y_train, y_pred_train)
print(f"El R^2 de les dades d'entrenament és: {r2_train}")
r2_test = r2_score(y_test, y_pred_test)
print(f"El R^2 de les dades de test és: {r2_test}")

print (      )

mape_train = mean_absolute_percentage_error(y_train, y_pred_train)
print(f"El MAPE del conjunt d'entrenament és: {mape_train}")
mape_test = mean_absolute_percentage_error(y_test, y_pred_test)
print(f"El MAPE del conjunt de prova és: {mape_test}")

print (                       )

#exercici 2

data_mod = data.drop('patient', axis=1)

# Separem atributs (X) de l'etiqueta (y)

X_mod = data_mod.drop('charges', axis=1)
y_mod = data_mod['charges']

enc_2 = OrdinalEncoder()
X_mod = enc_2.fit_transform(X_mod)

X_mod_train, X_mod_test, y_mod_train, y_mod_test = train_test_split(X_mod, y_mod, test_size=0.3)

# Ara determinem el paràmetre max_depth a 4
nou_model = DecisionTreeRegressor(max_depth=4)

# Entrenar el model
nou_model.fit(X_mod_train, y_mod_train)

# Fem les prediccions del model tant per les dades d'entrenament com per les de test
y_pred_mod_train = nou_model.predict(X_mod_train)
y_pred_mod_test = nou_model.predict(X_mod_test)


# Calculem les mètriques R^2 i MAPE, i mostrem els seus resultats

r2_mod_train = r2_score(y_mod_train, y_pred_mod_train)
print(f"R^2 del conjunt d'entrenament modificat és: {r2_mod_train}")
r2_mod_test = r2_score(y_mod_test, y_pred_mod_test)
print(f"R^2 del conjunt de test modificat és: {r2_mod_test}")

print (              )

mape_mod_train = mean_absolute_percentage_error(y_mod_train, y_pred_mod_train)
print(f"MAPE del conjunt d'entrenament modificat és: {mape_mod_train}")
mape_mod_test = mean_absolute_percentage_error(y_mod_test, y_pred_mod_test)
print(f"MAPE del conjunt de test modificat és: {mape_mod_test}")

#EXERCICI 4

columna_noms_X = ['age', 'sex', 'bmi', 'children', 'smoker', 'region', 'patient', 'paid']
X_data = pd.DataFrame(X, columns=columna_noms_X) 
data_enc = pd.concat([X_data, y], axis=1)

corr_matrix = data_enc.corr()
print (corr_matrix) 




data_millorada = data.drop(['patient', 'region', 'sex' , 'children' ], axis=1)

X_mill = data_millorada.drop('charges', axis=1)
y_mill = data_millorada['charges']

enc_3 = OrdinalEncoder()
X_mill = enc_3.fit_transform(X_mill)

X_mill_train, X_mill_test, y_mill_train, y_mill_test = train_test_split(X_mill, y_mill, test_size=0.3)

# Ara determinem el paràmetre max_depth a 4
model_millorat = DecisionTreeRegressor(max_depth=4, 
    min_samples_split=20,  
    min_samples_leaf=10, 
    criterion='squared_error', )

# Entrenar el model
model_millorat.fit(X_mill_train, y_mill_train)

# Fem les prediccions del model tant per les dades d'entrenament com per les de test
y_pred_mill_train = model_millorat.predict(X_mill_train)
y_pred_mill_test = model_millorat.predict(X_mill_test)


# Calculem les mètriques R^2 i MAPE, i mostrem els seus resultats

r2_mill_train = r2_score(y_mill_train, y_pred_mill_train)
print(f"R^2 del conjunt d'entrenament millorada és: {r2_mod_train}")
r2_mill_test = r2_score(y_mill_test, y_pred_mill_test)
print(f"R^2 del conjunt de test millorada és: {r2_mod_test}")

print (              )

mape_mill_train = mean_absolute_percentage_error(y_mill_train, y_pred_mill_train)
print(f"MAPE del conjunt d'entrenament millorada és: {mape_mod_train}")
mape_mill_test = mean_absolute_percentage_error(y_mill_test, y_pred_mill_test)
print(f"MAPE del conjunt de test millorada és: {mape_mod_test}")



