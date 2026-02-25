class SegmentTree:
    def __init__(self, arr):
        """
        Автоматически строит дерево в 9 строчке
        """
        self.n = len(arr)
        self.arr = arr
        self.tree = [(0, 0)] * (4 * self.n)
        self._build(1, 0, self.n - 1)
    
    def _build(self, node, left, right):
        """
        Функция которая строит дерево
        """
        if left == right:
            self.tree[node] = (self.arr[left], left)
            return
        
        mid = (left + right) // 2
        self._build(node * 2, left, mid)
        self._build(node * 2 + 1, mid + 1, right)
        
        left_val, left_idx = self.tree[node * 2]
        right_val, right_idx = self.tree[node * 2 + 1]
        
        if left_val >= right_val:
            self.tree[node] = (left_val, left_idx)
        else:
            self.tree[node] = (right_val, right_idx)
    
    def query_max(self, l, r):
        """
        Запрос максимального элемента и его индекса на отрезке [l, r] (0-индексация)
        """
        return self._query(1, 0, self.n - 1, l, r, mx = True)

    def query_min(self, l, r):
        """
        Запрос минимального элемента и его индекса на отрезке [l, r] (0-индексация)
        """
        return self._query(1, 0, self.n - 1, l, r, mn = True)
    
    def _query(self, node, left, right, ql, qr, mx=False, mn=False):
        if ql > right or qr < left:
            if mx:
                return (-float('inf'), -1)
            return (float('inf'), -1)
        
        if ql <= left and right <= qr:
            return self.tree[node]
        
        mid = (left + right) // 2
        left_res = self._query(node * 2, left, mid, ql, qr, mx, mn)
        right_res = self._query(node * 2 + 1, mid + 1, right, ql, qr, mx, mn)
        
        if mn:
            return left_res if left_res[0] <= right_res[0] else right_res
        else:
            return left_res if left_res[0] >= right_res[0] else right_res

        
    def update(self, pos, new_value):
        """
        Изменение значения элемента дерева с индексом pos на значение new_value
        """
        self._update(1, 0, self.n - 1, pos, new_value)
    
    def _update(self, node, left, right, pos, new_value):
        if left == right:
            self.arr[pos] = new_value
            self.tree[node] = (new_value, pos)
            return
        
        mid = (left + right) // 2
        if pos <= mid:
            self._update(node * 2, left, mid, pos, new_value)
        else:
            self._update(node * 2 + 1, mid + 1, right, pos, new_value)
        
        left_val, left_idx = self.tree[node * 2]
        right_val, right_idx = self.tree[node * 2 + 1]
        
        if left_val >= right_val:
            self.tree[node] = (left_val, left_idx)
        else:
            self.tree[node] = (right_val, right_idx)