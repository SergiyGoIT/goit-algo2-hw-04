# --- Базова реалізація Trie ---
class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, key: str, value):
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        current = self.root
        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.value = value

class Homework(Trie):
    def count_words_with_suffix(self, pattern: str) -> int:
        if not isinstance(pattern, str):
            raise ValueError("Pattern must be a string")
        
        # Використовуємо обхід в глибину (DFS) для збору всіх слів у дереві
        def _dfs(node, current_word, words_list):
            if node.value is not None:
                words_list.append(current_word)
            for char, child_node in node.children.items():
                _dfs(child_node, current_word + char, words_list)
                
        all_words = []
        _dfs(self.root, "", all_words)
        
        # Рахуємо слова, що закінчуються на pattern
        return sum(1 for word in all_words if word.endswith(pattern))

    def has_prefix(self, prefix: str) -> bool:
        if not isinstance(prefix, str):
            raise ValueError("Prefix must be a string")
        
        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
        
        # Якщо ми пройшли весь префікс і не повернули False,
        # значить у вузлі або його нащадках існують слова.
        return True


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat
    assert trie.count_words_with_suffix("xyz") == 0 # немає таких

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat
    
    # Перевірка обробки помилок
    try:
        trie.has_prefix(123)
        print("Помилка: Виняток не спрацював для has_prefix!")
    except ValueError:
        pass
        
    print("Усі тести пройдено успішно")