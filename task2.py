import random
from typing import Dict
import time
from collections import deque

class SlidingWindowLimiter:

    def _cleanup_window(self, user_id: str, current_time: float) -> None:
        if user_id not in self.user_history:
            return
        
        history = self.user_history[user_id]
        
        while history and current_time - history[0] > self.window_size:
            history.popleft()

        # remove queue for user    
        if not history:
            del self.user_history[user_id]

    def can_send_message(self, user_id: str) -> bool:
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        
        if user_id not in self.user_history:
            return True
            
        return len(self.user_history[user_id]) < self.max_requests

    def record_message(self, user_id: str) -> bool:
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        
        # init queue for user
        if user_id not in self.user_history:
            self.user_history[user_id] = deque()
            
        if len(self.user_history[user_id]) < self.max_requests:
            self.user_history[user_id].append(current_time)
            return True
            
        return False

    def get_request_waittime(self, user_id: str) -> float:
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        
        if user_id not in self.user_history or len(self.user_history[user_id]) < self.max_requests:
            return 0.0
            
        oldestTequestTime = self.user_history[user_id][0]
        wait_time = self.window_size - (current_time - oldestTequestTime)
        
        return max(0.0, wait_time)

    def __init__(self, window_size, max_requests):
        self.window_size = window_size
        self.max_requests = max_requests

        self.user_history: Dict[str, deque] = {}

def test_rate_limiter():
    limiter = SlidingWindowLimiter(window_size=10, max_requests=1)

    print("\n=== Msg stream ===")
    for message_id in range(1, 11):



        user_id = message_id % 5 + 1

        result = limiter.record_message(str(user_id))        
        wait_time = limiter.get_request_waittime(str(user_id))

        print(f"Msg {message_id} | User {user_id} | "
              f"{'OK' if result else f'X (wait {wait_time}s)'}")

        time.sleep(random.uniform(0.1, 1.0))

    print("\nWaiting 4 seconds...")
    time.sleep(4)

    print("=== New messages ===")
    for message_id in range(11, 21):
        user_id = message_id % 5 + 1


        result = limiter.record_message(str(user_id))
        wait_time = limiter.get_request_waittime(str(user_id))
        
        print(f"Msg {message_id} | User {user_id} | "
              f"{'OK' if result else f'X (wait {wait_time}s)'}")
        
        time.sleep(random.uniform(0.1, 1.0))

if __name__ == "__main__":
    test_rate_limiter()