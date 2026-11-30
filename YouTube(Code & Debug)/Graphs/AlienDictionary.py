from collections import deque
def alienDictionary(words):
    # find unique character

    unique_chars = set()
    for word in words:
        for char in word:
            unique_chars.add(char)

    # Create adjacency list
    adj_list = {char:[] for char in unique_chars}
    for i in range(len(words)-1):
        word1= words[i]
        word2= words[i+1]
        found_difference=False
        for j in range(min(len(word1),len(word2))):
            if word1[j] != word2[j]:
                if word2[j] not in  adj_list[word1[j]]:
                    adj_list[word1[j]].append(word2[j])
                found_difference=True
                break
        # Invalid prefix condition
        if not found_difference and len(word1)>len(word2):
            return ""
    # calculate indegrees
    indegrees ={char:0 for char in unique_chars}
    for node in adj_list:
        for neigbour in adj_list[node]:
            indegrees[neigbour]+=1
    # kahn's algo
    queue = deque()
    for char in indegrees:
        if indegrees[char] ==0:
            queue.append(char)
    result=[]
    while queue:
        curr_node = queue.popleft()
        result.append(curr_node)
        for adj_node in adj_list[curr_node]:
            indegrees[adj_node]-=1
            if indegrees[adj_node]==0:
                queue.append(adj_node)
    # Cycle detected
    if len(result)!= len(unique_chars):
        return ""
    return "".join(result)

            



words = ["baa", "abcd", "abca", "cab", "cad"]

print(alienDictionary(words))