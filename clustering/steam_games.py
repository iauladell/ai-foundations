# -*- coding: utf-8 -*-
"""
Spyder Editor

DE: Mireia Ferrer i Iria Auladell
"""

#################### EXERCICI 1 ###############################

import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

#aquí estem llegint l'excel i l'estem guardant a la variable data

data = pd.read_csv("data/steam.csv")

data_sense_conv = pd.read_csv("data/steam.csv")

#A continuació, passem tots els atributs catagòrics a numèrics

data['release_date']=pd.to_datetime(data['release_date']).astype('int64')

columnes_transformar = ['name','developer','publisher','categories','genres','english']

enc = OrdinalEncoder()

data[columnes_transformar] = enc.fit_transform(data[columnes_transformar])

# Aquí estem separant la columna 'owners' en dues columnes noves
data[['min_owners', 'max_owners']] = data['owners'].str.split('-', expand=True)

# Convertim les noves columnes a enter
data['min_owners'] = data['min_owners'].astype('int64')
data['max_owners'] = data['max_owners'].astype('int64')

# Eliminem la columna 'owners' del dataframe
data = data.drop('owners', axis=1)


#################### EXERCICI 2 ###############################################

#Omplim nan amb mètode KNN

from sklearn.impute import KNNImputer
obj_knn = KNNImputer(n_neighbors=5)
data_mod_knn = obj_knn.fit_transform(data)
data_mod_knn = pd.DataFrame(data_mod_knn, columns=data.columns)

#omplim nan per la mitjana dels valors 

data_mod_valor_fix = data.fillna(data.mean())

#Eliminem instàncies que tinguin algun nan

data_mod_elim = data.dropna()

########### Apliquem model i mirem com de bé a predit #########################

random_state = 42

#1.amb knn

y_knn = data_mod_knn['appid']
X_knn = data_mod_knn.drop('appid', axis=1)

enc_k = OrdinalEncoder()
X_knn = enc_k.fit_transform(X_knn)  # Si el transformem no coneixem totes les categories i no pot funcionar

from sklearn.model_selection import train_test_split
X_train_knn, X_test_knn, y_train_knn, y_test_knn = train_test_split(X_knn, y_knn, test_size=0.3, random_state=random_state)

from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score, mean_absolute_percentage_error

model_knn = DecisionTreeRegressor(random_state=random_state)  # deixem parametres per defecte
model_knn.fit(X_train_knn, y_train_knn)

y_pred_train_knn = model_knn.predict(X_train_knn)
y_pred_test_knn = model_knn.predict(X_test_knn)

print ('NAN = MÈTODE KNN')
print ( )

r2_train_knn = r2_score(y_train_knn, y_pred_train_knn)
print(f"El R^2 de les dades d'entrenament substituint nan per mètode knn és: {r2_train_knn}")
r2_test_knn = r2_score(y_test_knn, y_pred_test_knn)
print(f"El R^2 de les dades de test substituint nan per mètode knn és: {r2_test_knn}")

print (      )

mape_train_knn = mean_absolute_percentage_error(y_train_knn, y_pred_train_knn)
print(f"El MAPE del conjunt d'entrenament substituint nan per mètode knn és: {mape_train_knn}")
mape_test_knn = mean_absolute_percentage_error(y_test_knn, y_pred_test_knn)
print(f"El MAPE del conjunt de prova substituint nan per mètode knn és: {mape_test_knn}")

print (                       )

#2. amb valor_mitj

y_fix = data_mod_valor_fix['appid']
X_fix = data_mod_valor_fix.drop('appid', axis=1)

enc_fix = OrdinalEncoder()
X_fix = enc_fix.fit_transform(X_fix)  # Si el transformem no coneixem totes les categories i no pot funcionar

from sklearn.model_selection import train_test_split
X_train_fix, X_test_fix, y_train_fix, y_test_fix = train_test_split(X_fix, y_fix, test_size=0.3,random_state=random_state)
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score, mean_absolute_percentage_error

model_fix = DecisionTreeRegressor(random_state=random_state)  # deixem parametres per defecte
model_fix.fit(X_train_fix, y_train_fix)

y_pred_train_fix = model_fix.predict(X_train_fix)
y_pred_test_fix = model_fix.predict(X_test_fix)

print ('NAN = MITJANA')
print ( )

r2_train_fix = r2_score(y_train_fix, y_pred_train_fix)
print(f"El R^2 de les dades d'entrenament amb nan = mitjana és: {r2_train_fix}")
r2_test_fix = r2_score(y_test_fix, y_pred_test_fix)
print(f"El R^2 de les dades de test amb nan = mitjana és: {r2_test_fix}")

print (      )

mape_train_fix = mean_absolute_percentage_error(y_train_fix, y_pred_train_fix)
print(f"El MAPE del conjunt d'entrenament amb nan = mitjana és: {mape_train_fix}")
mape_test_fix = mean_absolute_percentage_error(y_test_fix, y_pred_test_fix)
print(f"El MAPE del conjunt de prova amb nan = mitjana és: {mape_test_fix}")

print (                       )

#3. esborrant instancies amb nan

y = data_mod_elim['appid']
X = data_mod_elim.drop('appid', axis=1)

enc = OrdinalEncoder()
X = enc.fit_transform(X)  

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3,random_state=random_state)

from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score, mean_absolute_percentage_error

model = DecisionTreeRegressor(random_state=random_state)  
model.fit(X_train, y_train)

y_pred_train = model.predict(X_train)
y_pred_test = model.predict(X_test)

print ('NAN = ELIMINACIÓ')
print ( )

r2_train = r2_score(y_train, y_pred_train)
print(f"El R^2 de les dades d'entrenament esborrant instancies amb nan és: {r2_train}")
r2_test = r2_score(y_test, y_pred_test)
print(f"El R^2 de les dades de test esborrant instancies amb nan és: {r2_test}")

print (      )

mape_train = mean_absolute_percentage_error(y_train, y_pred_train)
print(f"El MAPE del conjunt d'entrenament esborrant instancies amb nan és: {mape_train}")
mape_test = mean_absolute_percentage_error(y_test, y_pred_test)
print(f"El MAPE del conjunt de prova esborrant instancies amb nan és: {mape_test}")

print (                       )


#analisis descriptiva de les dades:
    
corr_dropna = data_mod_elim.corr()
corr_fill_mean = data_mod_valor_fix.corr()
corr_fill_knn = data_mod_knn.corr()

import seaborn as sns
import matplotlib.pyplot as plt

def plot_correlation_matrices(corr1, corr2, corr3, title1, title2, title3):
    fig, axs = plt.subplots(ncols=3, figsize=(18, 5))

    sns.heatmap(corr1, ax=axs[0], cmap='coolwarm', vmin=-1, vmax=1, cbar=False)
    axs[0].set_title(title1)

    sns.heatmap(corr2, ax=axs[1], cmap='coolwarm', vmin=-1, vmax=1, cbar=False)
    axs[1].set_title(title2)

    sns.heatmap(corr3, ax=axs[2], cmap='coolwarm', vmin=-1, vmax=1)
    axs[2].set_title(title3)

    plt.show()

# Mostra les matrius de correlació
plot_correlation_matrices(corr_dropna, corr_fill_mean, corr_fill_knn, 'Correlació sense NaNs', 
                          'Correlació amb NaNs imputats amb Mitjana', 'Correlació amb NaNs imputats amb KNN')



############################ EXERCICI 3 #######################################

from sklearn.preprocessing import StandardScaler
import pandas as pd

scaler = StandardScaler()
data_elim_escalada = scaler.fit_transform(data_mod_elim)

# Convertim l'array numpy de nou en un DataFrame
data_elim_escalada = pd.DataFrame(data_elim_escalada, columns=data_mod_elim.columns)


