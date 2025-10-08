class Task:
    def __init__(self, task_id, priority, arrival_time, deadline):
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time
        self.deadline = deadline

    def __lt__(self, other):
        # Comparison based on priority (for heap property)
        return self.priority < other.priority

    def __repr__(self):
        return f"Task(ID={self.task_id}, Priority={self.priority}, Arrival={self.arrival_time}, Deadline={self.deadline})"


class PriorityQueue:
    def __init__(self):
        self.heap = []  # list-based binary heap

    # ---------- Utility ----------
    def is_empty(self):
        return len(self.heap) == 0

    # ---------- INSERT ----------
    def insert(self, task):
        """Insert a new task and maintain heap property."""
        self.heap.append(task)
        self._heapify_up(len(self.heap) - 1)

    def _heapify_up(self, index):
        parent = (index - 1) // 2
        while index > 0 and self.heap[index].priority > self.heap[parent].priority:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = (index - 1) // 2

    # ---------- EXTRACT MAX ----------
    def extract_max(self):
        """Remove and return the task with the highest priority."""
        if self.is_empty():
            print("Queue is empty.")
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        max_task = self.heap[0]
        self.heap[0] = self.heap.pop()  # Move last element to root
        self._heapify_down(0)
        return max_task

    def _heapify_down(self, index):
        size = len(self.heap)
        while True:
            largest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self.heap[left].priority > self.heap[largest].priority:
                largest = left
            if right < size and self.heap[right].priority > self.heap[largest].priority:
                largest = right

            if largest == index:
                break

            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            index = largest

    # ---------- INCREASE KEY ----------
    def increase_key(self, task_id, new_priority):
        """Increase the priority of a task and adjust its position."""
        for i, task in enumerate(self.heap):
            if task.task_id == task_id:
                if new_priority > task.priority:
                    task.priority = new_priority
                    self._heapify_up(i)
                else:
                    print("New priority is not higher. Use decrease_key instead.")
                return
        print("Task not found.")

    # ---------- DECREASE KEY ----------
    def decrease_key(self, task_id, new_priority):
        """Decrease the priority of a task and adjust its position."""
        for i, task in enumerate(self.heap):
            if task.task_id == task_id:
                if new_priority < task.priority:
                    task.priority = new_priority
                    self._heapify_down(i)
                else:
                    print("New priority is not lower. Use increase_key instead.")
                return
        print("Task not found.")


# -----------------------------------------
# DEMO / TESTING
# -----------------------------------------
if __name__ == "__main__":
    pq = PriorityQueue()

    # Insert tasks
    pq.insert(Task("T1", 3, arrival_time=1, deadline=10))
    pq.insert(Task("T2", 5, arrival_time=2, deadline=8))
    pq.insert(Task("T3", 1, arrival_time=3, deadline=12))
    pq.insert(Task("T4", 4, arrival_time=4, deadline=9))

    print("Initial Heap:")
    print(pq.heap)

    # Extract max
    print("\nExtracted max (highest priority):")
    print(pq.extract_max())

    print("\nHeap after extraction:")
    print(pq.heap)

    # Increase key
    pq.increase_key("T3", 6)
    print("\nAfter increasing T3's priority:")
    print(pq.heap)

    # Decrease key
    pq.decrease_key("T3", 2)
    print("\nAfter decreasing T3's priority:")
    print(pq.heap)

    # Check empty
    print("\nIs queue empty?", pq.is_empty())