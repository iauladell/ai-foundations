# My first steps in artificial intelligence

**Artificial Intelligence, and Image Analysis and Processing (AIPI), University of Girona, 2024 · with Mireia Ferrer, and with Carla Carré in AIPI**

Python · scikit-learn · pygame · MATLAB

These are the assignments of my second year, when I was learning what a model is. I keep them because here I learned to doubt a good number. The code is ours and the comments are in Catalan. For this repository only the paths of the data were changed.

**The one I am most proud of is the [final project of AIPI](#object-recognition-the-final-project-of-aipi)**: ten kinds of objects, five networks and two classifiers. It is the biggest one, and we started that course without knowing any MATLAB.

| Folder | What it does | What came out |
|---|---|---|
| [`decision-trees`](decision-trees) | Predicts the cost of a medical insurance, and if it will be paid | R² on test from 0.72 to 0.83 |
| [`clustering`](clustering) | Looks for groups of games in the Steam shop with k-means | No clear groups, and we said so |
| [`spam-filter`](spam-filter) | Naive Bayes written by us, without a library | 98.15% accuracy, 4 good e-mails lost out of about 1,000 |
| [`othello`](othello) | Plays Othello with minimax and alpha-beta | Beat the 3-star robot of an online game |
| [`image-processing`](image-processing) | Filters, edges, region growing and textures, in MATLAB | Textures: from 82% to 98.68% |
| [`object-recognition`](object-recognition) | **Final project.** Finds 10 kinds of objects in photographs with pretrained networks | Mean AUC of 0.95, and over 0.99 in the best classes |

## Decision trees

With the default settings, the tree had a perfect R² of 1.0 in training and 0.72 in test. It had memorised the patients. We removed the column with the number of the patient, which says nothing about the cost, and limited the depth to 4. Training went down to 0.88, test went up to 0.83. That is the result we wanted.

For the second question (paid or not), removing the patient number and the sex took the accuracy from 96% to 97%.

## Spam filter

We count the words of each kind of e-mail, apply Laplace smoothing so that a new word does not make the probability zero, and compare. The data is the Enron collection, 20,000 e-mails.

Losing a good e-mail is much worse than seeing one advertisement, so we did not look only at the accuracy:

| | First version | Without numbers and symbols |
|---|---|---|
| Accuracy | 98.20% | 98.15% |
| Good e-mails marked as spam | 11 | **4** |
| Spam that gets in | 25 | 33 |
| Total cost ratio (λ = 50) | 1.70 | **4.20** |

The second one has less accuracy and it is better. We also tried to remove the most common words, and it got worse, so we took it out. With 50 folds the average accuracy was 97.91%.

## Othello

The board and the rules come from [Flippy, by Al Sweigart](http://inventwithpython.com/pygame) (Simplified BSD licence, kept in the file). Our part, done in a team of three, is how the computer thinks: `h`, `estabilitat`, `es_frontissa`, `minimax`, `orderMoves` and `getComputerMove`.

The evaluation looks at corners, edges, dangerous squares next to an empty corner, stable pieces, and how many moves each player has, with a different weight at the beginning and at the end of the game. The search goes deeper little by little until 6 levels or 28 seconds.

It lost against the 3-star robot, we changed the way of measuring stability, and then it won.

**Known issues:** the stability of the opponent's pieces is always counted as zero, the sign of the "frontier" term is inverted, and the moves of the opponent are explored from worst to best, so the pruning cuts less than it could.

## Image processing

Three practical sessions in MATLAB, before the final project. Each one has a complete report, in Catalan.

**1. Noise, filters and edges** · [report, 35 pages](image-processing/reports/1_noise_filters_edges_ca.pdf). We dirty an image and try to clean it with the mean, the median and a Gaussian filter, and we compare Sobel, Prewitt, Canny and Laplacian of Gaussian. There is not one best method: for the tower of Pisa we chose Canny, and for some cherries, Prewitt.

**2. Region growing** · [code](image-processing/region-growing) · [report, 34 pages](image-processing/reports/2_region_growing_ca.pdf). An algorithm that starts in one pixel and invites the neighbours that look like the average of the region. We wrote it ourselves, first on paper, then thinking in C++, and finally in MATLAB, for grey and colour images and with 4 or 8 neighbours. We expected 8 neighbours to be slower, and in most of the images it was faster, probably because there were fewer regions to process.

![Coins segmented with region growing, with and without a median filter](figures/region_growing_coins.png)

**3. Textures** · [code](image-processing/textures/texture_knn.m) · [report, 23 pages](image-processing/reports/3_textures_ca.pdf). 28 kinds of texture, with co-occurrence matrices and k-NN. The objective we wrote on the first page was 96%:

| Change | Accuracy |
|---|---|
| First version | 82.05% |
| Comparing pixels at distances of 1, 2 and 3, and not only 1 | 92.32% |
| Looking farther away, at distances of 5 and 10 | 94.29% |
| Adding the mean of the image | 97.49% |
| Adding asymmetry and kurtosis, without the range | **98.68%** |

With all the statistics together it went down to 80%. We took them out one by one until we found the guilty one, the range. We adjusted everything with the same test images, so with new ones I would expect a bit less.

## Object recognition: the final project of AIPI

[Report, 50 pages](object-recognition/final_project_report_ca.pdf) · [code](object-recognition/example_classifier.m)

The question is from the Pascal VOC 2006 challenge: is there a bicycle in this photograph? And a bus, a cat, a person? Ten classes, with different angles, light and backgrounds.

We did not train a network from zero. We took networks that already know how to look at photographs, cut them before the last layer, and used what comes out as the description of the image. Then a simple classifier for each object says yes or no.

```mermaid
flowchart LR
    A[Photograph] --> B[Resize to the<br>size of the network] --> C[Pretrained network,<br>cut before the end] --> D[List of<br>numbers] --> E[SVM or KNN,<br>one for each object] --> F([Yes or no])
```

These are all the results of the report together, 80 ROC curves. The classifier is an SVM if I don't say KNN:

![AUC of eight combinations of network and classifier for ten classes](figures/object_recognition_auc.png)

- **The objective was an AUC of 0.99 in at least one class.** We got it in two: bicycle (0.992 with VGG16) and bus (0.990 with ResNet50).
- **ResNet50 is the best in general.** Its big advantage is the dog: 0.962, when all the others are below 0.90.
- **Deeper is not always better.** VGG19 has three more layers than VGG16 and it is worse in six of the ten classes.
- **The classifier matters too.** With the same network, changing SVM for KNN goes from 0.950 to 0.878 on average.
- **People are the most difficult** in almost all of them, probably because there is no typical photograph of a person. Each one is in a different position, with different clothes.

What gave us most work was not the network. The program saves the features on the disk to go faster, and we did not know it. Each time we changed the network, it was reading the old ones and giving an error. We only understood it after asking the teacher.

The file here is the AlexNet version. The structure comes from the example of the VOC development kit, which is needed to run it.

## Run it

```bash
pip install -r requirements.txt
python othello/othello.py
```

The MATLAB files need the Image Processing, Statistics and Deep Learning toolboxes. `coins.png` and `cameraman.tif` come with MATLAB.

The data sets are not included. Put them in a `data/` folder: `insurance.csv`, `steam.csv` and `steam_data/`, and `emailsENRON/` with the folders `HAM`, `SPAM`, `HAM_TEST_PROVA` and `SPAM_TEST_PROVA` (the last two, empty).

The results in this page are the ones in our reports. The splits in the decision trees are random, so the numbers change a little each time.
