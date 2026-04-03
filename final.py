from collections import defaultdict, deque
from typing import List

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        L = len(beginWord)
        all_combo = defaultdict(list)

        for word in wordList:
            for i in range(L):
                all_combo[word[:i] + "*" + word[i+1:]].append(word)

        begin_set = {beginWord}
        end_set = {endWord}
        visited = set()
        step = 1

        while begin_set and end_set:
            if len(begin_set) > len(end_set):
                begin_set, end_set = end_set, begin_set

            next_set = set()

            for word in begin_set:
                for i in range(L):
                    pattern = word[:i] + "*" + word[i+1:]
                    for nei in all_combo[pattern]:
                        if nei in end_set:
                            return step + 1
                        if nei not in visited:
                            visited.add(nei)
                            next_set.add(nei)

            begin_set = next_set
            step += 1

        return 0
