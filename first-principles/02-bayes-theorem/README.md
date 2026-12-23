# Bayes with a fictional scam filter

A filter flags 90% of scams and 5% of normal messages in two fictional
1,000-message inboxes. When there are 20 scams, 18 of 67 flagged messages
are scams. With 200 scams, 180 of 220 flagged messages are scams. Back
in the rare inbox, among the 19 flagged messages with a link, 12 are
scams. These are illustrative counts for a fictional filter.

Python 3.10 or newer, standard library only.

```sh
python bayes.py
python -m unittest -v
```

The code tracks message IDs across alternative scenes and uses exact
fractions for all conditional probabilities. The filter rates describe
what the filter flags within each known message type. The posterior
describes scam share within the selected evidence group.

[MIT 18.05 conditional probability](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_probability.pdf#page=25) · [Penn State STAT 414 Bayes’ theorem](https://online.stat.psu.edu/stat414/Lesson06)
