class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(pairs)
        slen = len(s)

        # Fixed subtle bug: slen == 1 instead of s == 1
        if n == 0 or slen == 1:
            return s

        # Map each string index -> the set object it currently belongs to
        index_to_group = {}

        for a, b in pairs:
            group_a = index_to_group.get(a)
            group_b = index_to_group.get(b)

            if group_a is None and group_b is None:
                # Neither index has a group yet: create a new set
                new_group = {a, b}
                index_to_group[a] = new_group
                index_to_group[b] = new_group
            elif group_a is not None and group_b is None:
                # Add b to a's existing set
                group_a.add(b)
                index_to_group[b] = group_a
            elif group_b is not None and group_a is None:
                # Add a to b's existing set
                group_b.add(a)
                index_to_group[a] = group_b
            elif group_a is not group_b:
                # Both belong to different sets: merge smaller into larger (small-to-large trick)
                if len(group_a) < len(group_b):
                    group_a, group_b = group_b, group_a
                group_a.update(group_b)
                for idx in group_b:
                    index_to_group[idx] = group_a

        # Deduplicate the set references (using id() since sets aren't hashable)
        groups = {id(group): group for group in index_to_group.values()}.values()

        result = list(s)

        # Your exact reconstruction loop
        for group in groups:
            subset = [s[i] for i in group]
            subset.sort()
            for j, index in enumerate(sorted(group)):
                result[index] = subset[j]

        return "".join(result)
