from zeep import Client
import time
import statistics

# Configuration
WSDL_URL = "http://localhost:8080/ws/BankService?wsdl"  # Check TP13 WSDL
ITERATIONS = 100

def benchmark_soap():
    latencies = []
    print(f"Starting SOAP Benchmark on {WSDL_URL} ({ITERATIONS} iterations)...")

    try:
        client = Client(WSDL_URL)
        
        for i in range(ITERATIONS):
            start_time = time.time()
            try:
                # Assuming 'getCompte' operation exists
                response = client.service.getComptes()
                
                end_time = time.time()
                latency = (end_time - start_time) * 1000  # ms
                latencies.append(latency)
            except Exception as e:
                # print(f"SOAP Error: {e}")
                pass # Suppress connection errors for demo if server off

        if latencies:
            print("\n--- SOAP Results ---")
            print(f"Total Requests: {ITERATIONS}")
            print(f"Avg Latency: {statistics.mean(latencies):.2f} ms")
            print(f"Min Latency: {min(latencies):.2f} ms")
            print(f"Max Latency: {max(latencies):.2f} ms")
            print(f"P95 Latency: {statistics.quantiles(latencies, n=20)[18]:.2f} ms")
        else:
            print("No successful requests (Server likely down).")

    except Exception as e:
        print(f"Failed to initialize SOAP client: {e}")

if __name__ == "__main__":
    benchmark_soap()
