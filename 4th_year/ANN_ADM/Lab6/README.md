# FAMCS Artificial Neural Networks and Applied Data Mining Lab 6

## English Version

**Topic** — Clustering and Principal Component Analysis

**Data** — The scikit-learn Wine dataset for the example and `../datasets/players.csv` for the practical work.

### Assignment

1. Choose numerical features, handle missing values and standardize. Fit k-means for several values of $k$ and select a cluster count using inertia and silhouette score.
2. Compare k-means, agglomerative clustering, and DBSCAN using silhouette scores. For Wine, also compare cluster labels with the known classes using adjusted Rand index (ARI). Report which points DBSCAN labels as noise.
3. Show that the first principal component maximizes projection variance at unit norm and corresponds to the largest eigenvalue of the covariance matrix.
4. For the player data, report cluster sizes and mean feature values. Determine how many principal components explain 80–90% of the variance and plot the first two, colored by cluster.
5. Compare the practical clustering results and explain which groups are interpretable.

### Results

For the player features, k-means had its highest silhouette score at $k=3$ among the tested values. The first two principal components explained 72.63% of the variance.

Open the [notebook](ANN_ADM_lab6.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Кластеризация и метод главных компонент

**Данные** — Встроенный набор Wine из scikit-learn для примера и `../datasets/players.csv` для практикума.

### Задание

1. Выбрать числовые признаки, обработать пропуски и стандартизовать данные. Обучить k-means для нескольких $k$ и выбрать число кластеров по инерции и силуэтному коэффициенту.
2. Сравнить k-means, агломеративную кластеризацию и DBSCAN по силуэтному коэффициенту. Для Wine также сопоставить кластеры с известными классами по скорректированному индексу Рэнда (ARI). Указать, какие точки DBSCAN относит к шуму.
3. Показать, что первая главная компонента максимизирует дисперсию проекции при единичной норме и соответствует наибольшему собственному значению ковариационной матрицы.
4. Для данных об игроках описать размеры кластеров и средние значения признаков. Найти число компонент для объяснения 80–90% дисперсии и построить график по первым двум компонентам с цветами кластеров.
5. Сравнить результаты практикума и объяснить, какие группы допускают содержательную интерпретацию.

### Результаты

Среди проверенных значений $k$ на признаках игроков максимальный силуэтный коэффициент для k-means получен при $k=3$. Первые две главные компоненты объяснили 72,63% дисперсии.

Открыть [ноутбук](ANN_ADM_lab6.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
