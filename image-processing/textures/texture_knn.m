%Implementem la funció que ens retorna el vector de característiques
function v = computeFeatureVector(A)

if size(A,3) > 1,
	A = rgb2gray(A);
end

angles = [0 1; -1 1; -1 0; -1 -1]; % Definim els diferents angles (aixo es per distància de 1), seria per fer [0,45,90,135] graus
distances = [1,3,5,10]; 
offsets = [];

 for d = distances
        for k = 1:size(angles, 1)
            offsets = [offsets; angles(k, :) * d];
        end
 end

 matriu_coocurrencia = graycomatrix(A, 'Offset', offsets, 'Symmetric', true);
 estadistics = {'Contrast', 'Homogeneity', 'Energy', 'Correlation'};
 caracteristiques = graycoprops( matriu_coocurrencia, estadistics);
 
 mitjana = mean(A(:));
 skewness_val = skewness(double(A(:)));
 kurtosis_val = kurtosis(double(A(:)));
 range_val = max(A(:)) - min(A(:));
 cv_val = std(double(A(:))) / mean(A(:));
 
 stats = [mitjana,skewness_val,kurtosis_val];

 v = [caracteristiques.Contrast, caracteristiques.Homogeneity, caracteristiques.Energy, caracteristiques.Correlation,stats];

end

%Implementem el model (l'entrenem, fem prediccions i finalment, l'avaluem)

close all;
clear all;
dataDir = 'P3_class/';
d = dir([dataDir 't*']);

nTrain = 53; %number of training images
nTest = 27; %number of testing images

%computing features from training and testing sets
for i=1:length(d)
	namedir = d(i).name;
	d1 = dir([dataDir namedir '/*.jpg']);
	for j=1:nTrain
		name = [dataDir namedir '/' d1(j).name];
		A = imread(name);
		vecTrain((i-1)*nTrain+j,:) = computeFeatureVector(A); %training vector
		labTrain((i-1)*nTrain+j) = i; %training labels
	end
	for j=nTrain+1:nTrain+nTest
		name = [dataDir namedir '/' d1(j).name];
		A = imread(name);
		vecTest((i-1)*nTest+j-nTrain,:) = computeFeatureVector(A); %testing vector
		labTest((i-1)*nTest+j-nTrain) = i; %testing labels
	end
end

k = 1; % He d'anar ajustant aquest valor segons els resultats obtinguts
model_knn = fitcknn(vecTrain, labTrain, 'NumNeighbors', k);

vec_prediccions = predict(model_knn, vecTest);

matriu_confusio = confusionmat(labTest, vec_prediccions);
accuracy = sum(diag(matriu_confusio)) / sum(matriu_confusio, 'all');
fprintf('L''accuracy del nostre classificador de textures és: %.2f%%\n', accuracy * 100);