# -*- coding: utf-8 -*-
"""
Created on Thu Mar 28 21:53:57 2024

@author: Mireia Ferrer Ferrer i Iria Auladell

"""

############# CODI EXEMPLE TENDA JOCS DEL EXERCICI 5 ##########################
import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

df = pd.read_csv("data/steam_data/steam.csv")
des_data = pd.read_csv("data/steam_data/steam_description_data.csv")
med_data = pd.read_csv("data/steam_data/steam_media_data.csv")
req_data = pd.read_csv("data/steam_data/steam_requirements_data.csv")
sup_data = pd.read_csv("data/steam_data/steam_support_info.csv")
tag_data = pd.read_csv("data/steam_data/steamspy_tag_data.csv")


atributs_importants = [
    'appid', 'positive_ratings', 'negative_ratings', 'owners', 'average_playtime', 'median_playtime', 'achievements']

# Seleccionem els atributs més importants
df_popu = df[atributs_importants]

# Ajuntem els dos datasets en funció del appid
df_popu_comb = pd.merge(df_popu, tag_data, on='appid', how='left')

# Elimina columnes de steam_appid que no són necessàries per la popularitat
df_popu_comb.drop(columns=['steam_appid'], inplace=True, errors='ignore')

df_popu_comb[['min_owners', 'max_owners']] = df_popu_comb['owners'].str.split('-', expand=True)

# Convertim les noves columnes a enter
df_popu_comb['min_owners'] = df_popu_comb['min_owners'].astype('int64')
df_popu_comb['max_owners'] = df_popu_comb['max_owners'].astype('int64')

# Eliminem la columna 'owners' del dataframe
df_popu_comb = df_popu_comb.drop('owners', axis=1)

#fem el mateix que amb el dataset que teniem originalment en els apartats anteriors, normalitzem i fem k-means

from sklearn.preprocessing import StandardScaler
import pandas as pd

scaler = StandardScaler()
df_popu_comb_escalat = scaler.fit_transform(df_popu_comb)

# Convertim l'array numpy de nou en un DataFrame
df_popu_comb_escalat = pd.DataFrame(df_popu_comb_escalat, columns=df_popu_comb.columns)

from sklearn.cluster import KMeans
import seaborn as sns
import matplotlib.pyplot as plt

# Crearem i entrenem l'objecte k-means amb 5 clústers
obj_kmeans = KMeans(n_clusters=5, random_state=33)
obj_kmeans.fit(df_popu_comb_escalat)

# Recuperar els centroides dels clústers
centroides = obj_kmeans.cluster_centers_
print(centroides)
df_popu_comb_escalat['etiqueta_clusters'] = obj_kmeans.labels_

# Ara, podem examinar els clústers
print(df_popu_comb_escalat.groupby('etiqueta_clusters').mean())
mitj = df_popu_comb_escalat.groupby('etiqueta_clusters').mean() 
