import requests
import time
import json
import statistics

# Configuration
URL = "http://localhost:8082/graphql"
ITERATIONS = 100

QUERY = """
query {
  allComptes {
    id
    solde
    type
  }
}
"""

def benchmark_graphql():
    latencies = []
    print(f"Starting GraphQL Benchmark on {URL} ({ITERATIONS} iterations)...")

    for i in range(ITERATIONS):
        start_time = time.time()
        try:
            response = requests.post(URL, json={'query': QUERY})
            _ = response.content
            
            end_time = time.time()
            latency = (end_time - start_time) * 1000  # ms
            latencies.append(latency)
            
            if response.status_code != 200:
                print(f"Error: Status {response.status_code}")
        except Exception as e:
            print(f"Request failed: {e}")

    if latencies:
        print("\n--- GraphQL Results ---")
        print(f"Total Requests: {ITERATIONS}")
        print(f"Avg Latency: {statistics.mean(latencies):.2f} ms")
        print(f"Min Latency: {min(latencies):.2f} ms")
        print(f"Max Latency: {max(latencies):.2f} ms")
        print(f"P95 Latency: {statistics.quantiles(latencies, n=20)[18]:.2f} ms")

if __name__ == "__main__":
    benchmark_graphql()
