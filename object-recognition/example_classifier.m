function example_classifier


% change this path if you install the VOC code elsewhere
addpath([cd '/VOCcode']);

% initialize VOC options
VOCinit;

%Inicialitzem la classe preentrendada i després la passem com a paràmetre a
%la resta de funcions

xarxa_preentrenada = alexnet;
analyzeNetwork(xarxa_preentrenada)

tic;

% train and test classifier for each class
for i=1:VOCopts.nclasses
    cls=VOCopts.classes{i};
    classifier=train(VOCopts,cls,xarxa_preentrenada);                  % train classifier
    test(VOCopts,cls,classifier,xarxa_preentrenada);                   % test classifier
    [fp,tp,auc]=VOCroc(VOCopts,'comp1',cls,true);   % compute and display ROC
    
    if i<VOCopts.nclasses
        fprintf('press any key to continue with next class...\n');
        pause;
    end
end

temps_de_execucio = toc;
fprintf('Temps de execucio total: %.2f segons\n', temps_de_execucio);



%---------------------------------------------------------------------------------------

% train classifier
function classifier = train(VOCopts,cls,xarxa)

% load 'train' image set for class
[ids,classifier.gt]=textread(sprintf(VOCopts.clsimgsetpath,cls,'train'),'%s %d');

classifier.FD = zeros(length(ids), 9216); %pq 4096 es la mida


for i=1:length(ids)
  

    try
        % try to load features
        load(sprintf(VOCopts.exfdpath,ids{i}),'fd');
    catch
        % Carrego la imatge corresponent per a poder passar-li a la funcio i
 % extreure el seu vector de característiques
        I = imread(sprintf(VOCopts.imgpath, ids{i})); %aquesta comanda ja esta implementada per el codi proporcionat i hem cregut que era util aqui

        % Extreiem les característiques de la imatge amb la funcio que hem
        % fet abans ( `extractfd` )
        fd = extractfd(VOCopts,I,xarxa);

        %Fem que el vector sempre sigui una fila i no una columna al
        %posar-ho a la matriu
        save(sprintf(VOCopts.exfdpath,ids{i}),'fd');
    end

        if size(fd, 1) == 1
            classifier.FD(i, :) = fd;
        else
            classifier.FD(i, :) = fd'; %aqui transposem primer el vector
        end
end

%classifier.model = fitcknn(classifier.FD, classifier.gt, 'NumNeighbors',5);
classifier.model = fitcsvm(classifier.FD, classifier.gt);


%-----------------------------------------------------------------------------------------------------------


% run classifier on test images
function test(VOCopts,cls,classifier,xarxa)

% load test set ('val' for development kit)
[ids,gt]=textread(sprintf(VOCopts.clsimgsetpath,cls,VOCopts.testset),'%s %d');

% create results file
fid=fopen(sprintf(VOCopts.clsrespath,'comp1',cls),'w');

% classify each image

for i=1:length(ids)
    
    try
        % try to load features
        load(sprintf(VOCopts.exfdpath,ids{i}),'fd');
    catch
        % compute and save features
        I=imread(sprintf(VOCopts.imgpath,ids{i}));
        fd=extractfd(VOCopts,I,xarxa);
        save(sprintf(VOCopts.exfdpath,ids{i}),'fd');
    end
   
        
    % compute confidence of positive classification
    prob_es_classe=classify(VOCopts,classifier,fd);       
    
    % write to results file
    fprintf(fid, '%s %f\n', ids{i}, prob_es_classe);
end

% close results file
fclose(fid);

%-----------------------------------------------------------------------------------------------------


% trivial feature extractor: extreiem caracteristiques a partir d'una xarxa
% preentrenada de deep learning. Li passem una imatge, la passem per la
% xarxa preentrenada i agafem el vector resultant d'una capa de les fully
% connectet o la última convolucional
function vec_caracteristiques = extractfd(VOCopts,I, xarxa_preentrenada)

inputSize = xarxa_preentrenada.Layers(1).InputSize;
imatge_redimencionada = augmentedImageDatastore(inputSize(1:2),I); %transforma imatge d'entrada amb la mateixa mida amb la que la xarxa ha estat entrenada
tall_capa= 'pool5';
vec_caracteristiques = activations(xarxa_preentrenada,imatge_redimencionada,tall_capa,'OutputAs','rows'); %al posar-ho com a ultima linia, el que li estem dient és que m'ho retorni


%-------------------------------------------------------------------------------------------------------


% trivial classifier: fer servir la funció predict per a que ens retorni la
% probabilitat de que la imatge de la qual hem extret fd, sigui de la
% classe corresponent

function c = classify(VOCopts,classifier,fd)

[~, score] = predict(classifier.model, fd);

% Desem l'score corresponent a la probabilitat que la imatge sigui
        % de la classe
        % 
c = score(2);  % Aqui hem assumit que score(2) és la probabilitat que sigui de la classe 'cls'. 

