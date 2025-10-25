import requests
from circuitbreaker import CircuitBreaker, CircuitBreakerError

circuit_breakers = {}


def get_circuit_breaker(tenant: str) -> CircuitBreaker:
    if tenant not in circuit_breakers:
        circuit_breakers[tenant] = CircuitBreaker(failure_threshold=3, recovery_timeout=10, name=f"cb-{tenant}")
    return circuit_breakers[tenant]

def fetch_greeting(tenant: str) -> str:
    circuit_breaker = get_circuit_breaker(tenant)
    @circuit_breaker
    def invoke():
        res = requests.get(f"http://localhost:8080/greeting?tenant={tenant}")
        res.raise_for_status()
        return res.json()["message"]
    try:
        return invoke()
    except CircuitBreakerError:
        return "fallback"
    except requests.exceptions.RequestException as e:
        return "Error response"