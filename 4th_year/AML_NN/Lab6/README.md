# FAMCS Applied Machine Learning and Neural Networks Lab 6

## English Version

**Topic** — Clustering, stability, and dimensionality reduction.

**Data** — The built-in Wine dataset contains 178 samples, 13 chemical measurements, and three known cultivars. Keep the cultivar labels hidden until external validation in Task 10. The completed notebook also includes the bonus experiment on geometric measurements of wheat kernels. [UCI Wine](https://archive.ics.uci.edu/dataset/109/wine) · [UCI Seeds](https://archive.ics.uci.edu/dataset/236/seeds)

### Assignment

1. **Audit.** Report shape, types, missing values, descriptive statistics, and duplicates. Write five to eight sentences on the observation unit, features, known collection period, intended use of clusters, and risks.
2. **Scaling.** Compare feature distributions and distance quantiles before and after StandardScaler, with RobustScaler as an alternative. Explain what dominates unscaled distances and justify the scaler.
3. **K-means and K.** Test K = 2–10 and report inertia, silhouette, Calinski–Harabasz, and Davies–Bouldin. Plot the curves and discuss two to four candidates using several metrics.
4. **Stability.** For selected K, run 30 initializations using different recorded seeds. Compare inertia, silhouette, and pairwise adjusted Rand index (ARI). Add a bootstrap stability assessment.
5. **Cluster profiles.** Report sizes, medians, IQRs, and standardized lift. Identify a representative observation nearest each centroid and three boundary cases. Give descriptive labels based on the measured features.
6. **Hierarchical clustering.** Compare Ward, complete, average, and single linkage. Plot a dendrogram, select a cut, and compare that partition with k-means by ARI.
7. **Density-based clustering.** Draw a k-distance curve and sweep `eps` and `min_samples` for DBSCAN. Report clusters, proportion of noise, and silhouette on non-noise points. If available, compare HDBSCAN. Interpret noise in the experimental context.
8. **Gaussian mixtures.** Compare component counts and covariance types with BIC and AIC. Inspect the maximum assignment probability and entropy, and identify ambiguous cases.
9. **PCA.** Fit PCA on scaled data. Plot the scree and cumulative explained variance, count components needed for 80%, 90%, and 95%, and interpret the loadings of the first three components.
10. **External validation.** Reveal the cultivar labels after fixing the clustering. Report ARI, NMI, and a contingency table. Explain differences between the unsupervised structure and known classes.
11. **Nonlinear maps.** Compare 2D PCA with t-SNE at three or more perplexities and two seeds, and with UMAP if available. Color the same cluster labels on each plot and distinguish stable patterns from embedding artifacts.
12. **Recommendation.** Provide a comparison table and a memo of up to two pages with the final pipeline, profiles, metrics, stability, a rule for assigning new records, limitations, monitoring, and one experiment to test practical usefulness.

### Submission and grading

Submit a notebook with common features across models, labeled figures, conclusions after each task, seed 42 for the baseline, explicitly recorded seeds for stability tests, and library versions.

| Component | Points |
| --- | ---: |
| Audit and preprocessing | 1.0 |
| K-means and stability | 2.0 |
| Alternative clustering methods | 2.0 |
| Dimensionality reduction | 2.0 |
| Interpretation | 1.5 |
| Model memo | 1.0 |
| Notebook quality | 0.5 |

Earn up to one bonus point by repeating the main steps on an applied dataset in compliance with its usage terms.

### Review questions

- Why is scaling part of a similarity model? When can internal metrics disagree with practical usefulness?
- Why can cluster identifiers change across runs? How does density-based noise differ from a domain anomaly?
- What can a two-dimensional t-SNE or UMAP plot establish about cluster count? How does explained variance relate to usefulness in a downstream task?
- How should new records be assigned and drift detected?

### Results in the notebook

The selected pipeline used StandardScaler and k-means with K = 3. Its silhouette score was 0.2849 and external ARI against Wine cultivar labels was 0.8975.

Open the [completed notebook](AML_NN_lab6.ipynb) after following the [course setup](../README.md#running-the-notebooks).

---

## Русская версия

**Тема** — Кластеризация, устойчивость и снижение размерности.

**Данные** — Встроенный набор Wine содержит 178 образцов, 13 химических измерений и три известных сорта. Метки сортов используются только для внешней диагностики в задании 10. В выполненном ноутбуке есть бонусный опыт на геометрических измерениях зёрен пшеницы. [Wine в UCI](https://archive.ics.uci.edu/dataset/109/wine) · [Seeds в UCI](https://archive.ics.uci.edu/dataset/236/seeds)

### Задание

1. **Аудит.** Проверить размер, типы, пропуски, описательные статистики и дубликаты. В 5–8 предложениях описать единицу наблюдения, признаки, известный период измерений, применение кластеров и риски.
2. **Масштабирование.** Сопоставить распределения признаков и квантили расстояний до и после StandardScaler. Дополнительно проверить RobustScaler. Объяснить, какие признаки доминируют без стандартизации, и обосновать выбор.
3. **K-means и K.** Для K = 2–10 рассчитать инерцию, силуэтный коэффициент, Calinski–Harabasz и Davies–Bouldin. Построить графики и обсудить 2–4 кандидата по нескольким метрикам.
4. **Устойчивость.** Для выбранных K выполнить 30 запусков с разными фиксируемыми seed. Сравнить инерцию, силуэт и попарный скорректированный индекс Рэнда (ARI). Добавить bootstrap-оценку устойчивости.
5. **Профили.** Рассчитать размеры, медианы, IQR и стандартизованные отклонения от общих средних. Найти для каждого кластера ближайший к центроиду образец и три пограничных объекта. Дать описательные названия по измеренным признакам.
6. **Иерархическая кластеризация.** Сравнить Ward, complete, average и single linkage. Построить дендрограмму, выбрать уровень разреза и сравнить результат с k-means по ARI.
7. **Плотностная кластеризация.** Построить график расстояний до k-го соседа, перебрать `eps` и `min_samples` для DBSCAN. Указать число кластеров, долю шума и силуэт по нешумовым точкам. При доступности сравнить с HDBSCAN и интерпретировать шум.
8. **Гауссовские смеси.** Сопоставить число компонент и типы ковариации по BIC и AIC. Рассмотреть максимальную вероятность принадлежности и энтропию, найти неоднозначные точки.
9. **PCA.** Обучить PCA на масштабированных данных. Построить графики собственной и накопленной доли дисперсии, найти число компонент для 80%, 90% и 95%, разобрать нагрузки первых трёх компонент.
10. **Внешняя диагностика.** После фиксации кластеров открыть метки сортов. Вывести ARI, NMI и таблицу сопряжённости. Объяснить расхождения между найденной структурой и классами.
11. **Нелинейные карты.** Сравнить PCA(2), t-SNE минимум с тремя значениями perplexity и двумя seed и, при доступности, UMAP. Использовать одну разметку кластеров для всех графиков. Отделить устойчивые закономерности от эффектов проекции.
12. **Рекомендация.** Подготовить итоговую таблицу и записку до двух страниц с пайплайном, профилями, метриками, устойчивостью, правилом для новых объектов, ограничениями, мониторингом и одним экспериментом для проверки полезности кластеров.

### Сдача и оценивание

Сдать ноутбук с одинаковым набором признаков для моделей, подписанными графиками, выводом после каждого задания, seed 42 для основного опыта, зафиксированными seed для проверки устойчивости и версиями библиотек.

| Компонент | Баллы |
| --- | ---: |
| Аудит и предобработка | 1,0 |
| K-means и устойчивость | 2,0 |
| Альтернативные методы | 2,0 |
| Снижение размерности | 2,0 |
| Интерпретация | 1,5 |
| Итоговая записка | 1,0 |
| Качество ноутбука | 0,5 |

Бонус до одного балла за воспроизводимое повторение основных шагов на прикладном наборе с соблюдением условий его использования.

### Контрольные вопросы

- Почему масштабирование входит в модель близости? Когда внутренняя метрика расходится с прикладной полезностью?
- Почему номера кластеров меняются между запусками? Чем плотностный шум отличается от предметной аномалии?
- Что говорит двумерная карта t-SNE или UMAP о числе кластеров? Как объяснённая дисперсия связана с полезностью для последующей задачи?
- Как распределять новые объекты по кластерам и обнаруживать дрейф?

### Результаты в ноутбуке

В итоговом пайплайне используются StandardScaler и k-means при K = 3. Силуэтный коэффициент составил 0,2849, внешний ARI по меткам сортов — 0,8975.

Открыть [выполненный ноутбук](AML_NN_lab6.ipynb) после [подготовки окружения](../README.md#запуск-ноутбуков).
