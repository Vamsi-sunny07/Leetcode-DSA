from collections import Counter


class Solution:

  def frequencySort(self, s: str) -> str:
    counts = Counter(s)
    max_freq = max(counts.values())

    # buckets[f] stores characters with frequency f
    buckets: list[list[str]] = [[] for _ in range(max_freq + 1)]
    for ch, freq in counts.items():
      buckets[freq].append(ch)

    result: list[str] = []
    for freq in range(max_freq, 0, -1):
      for ch in buckets[freq]:
        result.append(ch * freq)

    return "".join(result)
        