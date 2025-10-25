import pybreaker
import requests


class Listener(pybreaker.CircuitBreakerListener):

    def before_call(self, cb, func, *args, **kwargs):
        pass

    def state_change(self, cb, old_state: pybreaker.CircuitBreakerState | None, new_state: pybreaker.CircuitBreakerState):
        print(f"Circuit breaker {cb.name} changed state from {old_state} to {new_state}.")

    def failure(self, cb, exc: BaseException):
        print(f"Circuit breaker {cb.name} failed: {exc}")

    def success(self, cb):
        print(f"Circuit breaker {cb.name} passed.")


circuit_breakers = {}

def get_circuit_breaker(tenant: str) -> pybreaker.CircuitBreaker:
    if tenant not in circuit_breakers:
        circuit_breakers[tenant] = pybreaker.CircuitBreaker(listeners=[Listener()], fail_max=3, reset_timeout=2, name=f"tenant_{tenant}-cb")
    return circuit_breakers[tenant]

def fetch_greeting(tenant: str) -> str:
    try:
        with get_circuit_breaker(tenant).calling():
            res = requests.get(f'http://localhost:8080/greeting?tenant={tenant}')
            if res.status_code == 200:
                return res.json()["message"]
            else:
                raise Exception(f"Failed to fetch greeting for tenant {tenant}: {res.status_code}")
    except pybreaker.CircuitBreakerError as e:
        print(f"Circuit breaker error for tenant {tenant}: {e}")
        return "fallback"