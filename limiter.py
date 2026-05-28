import time

class TokenBucket:
    def __init__(self, capacity, refill_rate):
        """
        capacity = max tokens
        refill_rate = tokens added per second
        """
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate
        self.last_refill = time.time()

    def refill(self):
        now = time.time()
        elapsed = now - self.last_refill

        new_tokens = elapsed * self.refill_rate

        if new_tokens > 0:
            self.tokens = min(self.capacity, self.tokens + new_tokens)
            self.last_refill = now

    # def consume(self, tokens=1):
    #     self.refill()

    #     if self.tokens >= tokens:
    #         self.tokens -= tokens
    #         return True
    #     return False

    def consume(self, tokens=1):
        self.refill()

        print(f"Available Tokens Before Request: {self.tokens}")

        if self.tokens >= tokens:
            self.tokens -= tokens

            print(f"Request Allowed. Remaining Tokens: {self.tokens}")

            return True

        print("Rate Limit Exceeded")

        return False