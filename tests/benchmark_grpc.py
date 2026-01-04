import grpc
import time
import statistics
import sys
import os

# Ensure generated protobuf files are importable
sys.path.append(os.path.join(os.path.dirname(__file__), '../../tp18-grpc-service/target/generated-sources/protobuf/grpc-java'))
# Note: In a real Python env, you'd need to generate python stubs using protoc.
# Since we are in a mixed environment, this script assumes 'account_pb2' and 'account_pb2_grpc' are available or mocked.

# Mocking for demonstration if actual stubs aren't present
try:
    import account_pb2
    import account_pb2_grpc
except ImportError:
    print("Warning: Protobuf stubs not found. Please generate them using:")
    print("python -m grpc_tools.protoc -I../../tp18-grpc-service/src/main/proto --python_out=. --grpc_python_out=. account.proto")
    # Simulation mode
    class MockStub:
        def GetAccounts(self, req): return "MockResponse"
    account_pb2_grpc = type('obj', (object,), {'AccountServiceStub': MockStub})
    account_pb2 = type('obj', (object,), {'GetAccountsRequest': lambda: None})

# Configuration
TARGET = "localhost:9090"
ITERATIONS = 100

def benchmark_grpc():
    latencies = []
    print(f"Starting gRPC Benchmark on {TARGET} ({ITERATIONS} iterations)...")

    try:
        channel = grpc.insecure_channel(TARGET)
        stub = account_pb2_grpc.AccountServiceStub(channel)
        request = account_pb2.GetAccountsRequest()

        for i in range(ITERATIONS):
            start_time = time.time()
            try:
                response = stub.GetAccounts(request)
                
                end_time = time.time()
                latency = (end_time - start_time) * 1000  # ms
                latencies.append(latency)
            except grpc.RpcError as e:
                print(f"gRPC Error: {e.code()}")
                break

        if latencies:
            print("\n--- gRPC Results ---")
            print(f"Total Requests: {ITERATIONS}")
            print(f"Avg Latency: {statistics.mean(latencies):.2f} ms")
            print(f"Min Latency: {min(latencies):.2f} ms")
            print(f"Max Latency: {max(latencies):.2f} ms")
            print(f"P95 Latency: {statistics.quantiles(latencies, n=20)[18]:.2f} ms")
            
    except Exception as e:
        print(f"Benchmark failed: {e}")

if __name__ == "__main__":
    benchmark_grpc()
