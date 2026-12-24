% Color, 8 veïns
tic;

matriu_prova = imread('color.tif');
matriu_prova(:, :, 1) = medfilt2(matriu_prova(:, :, 1), [4 4]);
matriu_prova(:, :, 2) = medfilt2(matriu_prova(:, :, 2), [4 4]);
matriu_prova(:, :, 3) = medfilt2(matriu_prova(:, :, 3), [4 4]);
matriu_prova = double(matriu_prova);

[num_fila, num_col, ~] = size(matriu_prova);
matriu_sortida = zeros(num_fila,num_col);
matriu_pixels_processats = zeros(num_fila,num_col);

threshold = 80;
etiqueta = 1;

MAX_CUA = num_fila * num_col;
cua_x = zeros (1, MAX_CUA);
cua_y = zeros (1, MAX_CUA);
i = 1;
pos = 1;


veins = [0, -1; 1, -1; 1, 0; 1, 1; 0, 1; -1, 1; -1, 0; -1, -1];

while any(matriu_sortida(:) == 0)
    [y_llavor, x_llavor] = (find(matriu_sortida == 0,1,"first"));
    matriu_sortida(y_llavor, x_llavor) = etiqueta;
    sumaR = matriu_prova(y_llavor, x_llavor, 1);
    sumaG = matriu_prova(y_llavor, x_llavor, 2);
    sumaB = matriu_prova(y_llavor, x_llavor, 3);
    cont = 1;
    cua_x(i) = x_llavor;
    cua_y(i) = y_llavor;
    i = i+1;
    while pos < i
        x = cua_x(pos);
        y = cua_y(pos);
        pos = pos + 1;
        
        for n = 1:size(veins, 1)
            y_vei = y + veins(n, 2);
            x_vei = x + veins(n, 1);

            if (x_vei > 0 && y_vei > 0 && x_vei <= num_col && y_vei <= num_fila)
                 if matriu_sortida(y_vei, x_vei) == 0 && matriu_pixels_processats(y_vei, x_vei) == 0
                     color_vei = squeeze(matriu_prova(y_vei, x_vei, :));
                     mitjR = sumaR / cont;
                     mitjG = sumaG / cont;
                     mitjB = sumaB / cont;
                     dis_eucl = sqrt((color_vei(1) - mitjR)^2 + (color_vei(2) - mitjG)^2 + (color_vei(3) - mitjB)^2);
                     if dis_eucl <= threshold
                         matriu_sortida(y_vei, x_vei) = etiqueta;
                         sumaR = sumaR + color_vei(1);
                         sumaG = sumaG + color_vei(2);
                         sumaB = sumaB + color_vei(3);
                         
                         cont = cont + 1;

                         cua_x(i) = x_vei;
                         cua_y(i) = y_vei;
                         i = i + 1;

                     else
                         matriu_pixels_processats(y_vei, x_vei) = 1;

                     end
                 end
            end
        end
    end
    etiqueta = etiqueta + 1;
    matriu_pixels_processats = zeros(num_fila,num_col);
    cua_x(:) = 0;
    cua_y(:) = 0;
    i = 1;
    pos = 1;
end

matriu_sortida;

num_etiquetes = max(matriu_sortida(:));
color_map = jet(num_etiquetes); % Crea un mapa de colors

etiquetes_amb_color = label2rgb(matriu_sortida, color_map, 'k', 'shuffle'); % 'k' fa que el fons sigui negre
imshow(etiquetes_amb_color);
title('Preprocessat A8 i threshold = 80');

figure
subplot(2,1,1),imshow(etiquetes_amb_color), title('Region Growing de la imatge amb color on cada etiqueta és un color')
IM= imread('color.tif');
subplot(2,1,2),imshow(IM),title('Imatge original en color')

temps_execucio = toc; 

fprintf('El temps de execució del programa és de %f segons.\n', temps_execucio);
