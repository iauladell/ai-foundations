# My first steps in artificial intelligence

**Artificial Intelligence and image processing courses, University of Girona, 2024 · with Mireia Ferrer**

Python · scikit-learn · pygame · MATLAB

These are the assignments of my second year, when I was learning what a model is. I keep them because here I learned to doubt a good number. The code is ours and the comments are in Catalan. For this repository only the paths of the data were changed.

| Folder | What it does | What came out |
|---|---|---|
| [`decision-trees`](decision-trees) | Predicts the cost of a medical insurance, and if it will be paid | R² on test from 0.72 to 0.83 |
| [`clustering`](clustering) | Looks for groups of games in the Steam shop with k-means | No clear groups, and we said so |
| [`spam-filter`](spam-filter) | Naive Bayes written by us, without a library | 98.15% accuracy, 4 good e-mails lost out of about 1,000 |
| [`othello`](othello) | Plays Othello with minimax and alpha-beta | Beat the 3-star robot of an online game |
| [`object-recognition`](object-recognition) | Finds 10 kinds of objects in photographs with pretrained networks | AUC over 0.99 in the best classes |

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

## Object recognition

A network that is already trained turns each photograph into a list of numbers, and a simple classifier decides from there. We compared AlexNet, VGG and ResNet with SVM and KNN on the Pascal VOC 2006 images. ResNet50 and VGG16 with SVM were the best. Bicycles and buses were easy. People and dogs were the hardest.

The file here is the AlexNet version. The structure comes from the example of the VOC development kit, which is needed to run it.

## Run it

```bash
pip install -r requirements.txt
python othello/othello.py
```

The data sets are not included. Put them in a `data/` folder: `insurance.csv`, `steam.csv` and `steam_data/`, and `emailsENRON/` with the folders `HAM`, `SPAM`, `HAM_TEST_PROVA` and `SPAM_TEST_PROVA` (the last two, empty).

The results in this page are the ones in our reports. The splits in the decision trees are random, so the numbers change a little each time.
