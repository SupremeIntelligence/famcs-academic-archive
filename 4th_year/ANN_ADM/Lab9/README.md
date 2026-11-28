# FAMCS Artificial Neural Networks and Applied Data Mining Lab 9

## English Version

**Topic** — Convolutional Neural Networks and Transfer Learning

**Data** — The built-in scikit-learn Digits dataset of 8×8 grayscale images.

### Assignment

1. Calculate the output shape for an 8×8 input, a 3×3 kernel, stride 1 and no padding. Compare the parameter count for eight convolutional filters, including bias, with that of an eight-neuron dense layer.
2. Train a two-convolution PyTorch classifier with ReLU and max pooling using mini-batches and cross-entropy. Evaluate test accuracy.
3. Test removing max pooling or using a 5×5 kernel with compatible dimensions. Explain the corresponding change in shape and accuracy.
4. Reuse the learned convolutional layers, freeze their weights, replace the classification head, and train the new head. Compare test accuracy and explain when transfer learning is useful.

### Results

The baseline CNN reached 94.4% test accuracy in the verification run. The notebook also evaluates the variant without max pooling and the model trained with a frozen feature extractor.

Open the [notebook](ANN_ADM_lab9.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Свёрточные нейросети и перенос обучения

**Данные** — Встроенный набор Digits из scikit-learn с полутоновыми изображениями 8×8.

### Задание

1. Рассчитать размер выхода при входе 8×8, ядре 3×3, шаге 1 и без дополнения границ. Сравнить число параметров восьми свёрточных фильтров с учётом смещений и полносвязного слоя с восемью нейронами.
2. Обучить классификатор PyTorch с двумя свёртками, ReLU и max pooling, используя мини-пакеты и кросс-энтропию. Рассчитать долю верных ответов на тесте.
3. Проверить удаление max pooling или замену ядра на 5×5 с согласованными размерами. Объяснить изменения размерностей и точности.
4. Переиспользовать обученные свёрточные слои, заморозить их веса, заменить классифицирующую часть и обучить её. Сравнить точность на тесте и объяснить, когда полезен перенос обучения.

### Результаты

При проверочном запуске базовая CNN достигла 94,4% точности на тесте. Ноутбук также оценивает вариант без max pooling и модель с замороженной свёрточной частью.

Открыть [ноутбук](ANN_ADM_lab9.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
