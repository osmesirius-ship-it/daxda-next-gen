# File guide: da13_validator

DA13 distributed GPU validator cluster.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## da13_validator

| File | Description |
|---|---|
| [__init__.py](../../da13_validator/__init__.py) | DA13 Distributed GPU Validator Cluster – Multiversal Transit Hub |
| [dax-conformance-examples.json](../../da13_validator/dax-conformance-examples.json) | JSON data with keys: valid_payload, invalid_payloads |
| [dax-full-system.schema.json](../../da13_validator/dax-full-system.schema.json) | JSON data with keys: $schema, $id, title, type, additionalProperties, required… |
| [dax-scoring-spec.md](../../da13_validator/dax-scoring-spec.md) | DAX Stability Scoring Specification |
| [dax-submission-memo.md](../../da13_validator/dax-submission-memo.md) | DAX Technical Submission Memo |
| [dax-validator-contract.md](../../da13_validator/dax-validator-contract.md) | DAX Validator Contract |

## da13_validator/api

| File | Description |
|---|---|
| [__init__.py](../../da13_validator/api/__init__.py) | DA13 API Package |
| [auth_middleware.py](../../da13_validator/api/auth_middleware.py) | DA13 Authentication & Authorization Middleware |
| [enterprise_auth.py](../../da13_validator/api/enterprise_auth.py) | DA13 Enterprise Authentication, Security & Compliance Middleware |
| [rest_server.py](../../da13_validator/api/rest_server.py) | DA13 REST API Server |
| [websocket_server.py](../../da13_validator/api/websocket_server.py) | DA13 WebSocket Streaming Server |

## da13_validator/cluster

| File | Description |
|---|---|
| [__init__.py](../../da13_validator/cluster/__init__.py) | DA13 Cluster Package |
| [autoscaler.py](../../da13_validator/cluster/autoscaler.py) | DA13 Dynamic GPU Autoscaler |
| [config.py](../../da13_validator/cluster/config.py) | DA13 Validator Cluster Configuration Management |
| [health_check.py](../../da13_validator/cluster/health_check.py) | DA13 Health Monitoring & Fault Recovery |
| [manager.py](../../da13_validator/cluster/manager.py) | DA13 Cluster Manager |

## da13_validator/gpu_setup

| File | Description |
|---|---|
| [README.md](../../da13_validator/gpu_setup/README.md) | DAX 17-GPU Setup (NVIDIA) |
| [cluster_config.py](../../da13_validator/gpu_setup/cluster_config.py) | Python code defining RoleConfig |
| [ray_workers.py](../../da13_validator/gpu_setup/ray_workers.py) | Python code defining DAXWorker, run_parallel |
| [requirements.txt](../../da13_validator/gpu_setup/requirements.txt) | ray[default]==2.57.0 |
| [run_dax_17gpu.py](../../da13_validator/gpu_setup/run_dax_17gpu.py) | Python code defining clamp, compute_stability, decide, extract_metrics, build_workers… |
| [validator.py](../../da13_validator/gpu_setup/validator.py) | Python code defining ValidationErrorWithRule, load_schema, schema_validate, recompute_score, expected_decision… |

## da13_validator/monitoring

| File | Description |
|---|---|
| [__init__.py](../../da13_validator/monitoring/__init__.py) | DA13 Monitoring Package |
| [alerter.py](../../da13_validator/monitoring/alerter.py) | DA13 Cluster Alerter |
| [circuit_breaker.py](../../da13_validator/monitoring/circuit_breaker.py) | DA13 Reliability, Circuit Breaker & Idempotency Engine |
| [dashboard.py](../../da13_validator/monitoring/dashboard.py) | DA13 Cluster Visualization Dashboard |
| [dsr_erasure.py](../../da13_validator/monitoring/dsr_erasure.py) | DA13 Data Subject Rights (DSR) & Cryptographic Erasure Engine |
| [metrics_collector.py](../../da13_validator/monitoring/metrics_collector.py) | DA13 Metrics Collector |
| [tracer.py](../../da13_validator/monitoring/tracer.py) | DA13 Distributed Tracer |

## da13_validator/scoring

| File | Description |
|---|---|
| [__init__.py](../../da13_validator/scoring/__init__.py) | DA13 Scoring Package |
| [benchmark_integration.py](../../da13_validator/scoring/benchmark_integration.py) | DA13 SI-500 Benchmark Integration |
| [dax_scoring.py](../../da13_validator/scoring/dax_scoring.py) | DAX Stability Scoring Engine |
| [multi_engine_dispatcher.py](../../da13_validator/scoring/multi_engine_dispatcher.py) | DAX Multi-Engine Enterprise Adapter & Verification Dispatcher |
| [profile_manager.py](../../da13_validator/scoring/profile_manager.py) | DA13 Scoring Profile Manager |
| [schema_validator.py](../../da13_validator/scoring/schema_validator.py) | DA13 JSON Schema & Semantic Validator |

## da13_validator/workers

| File | Description |
|---|---|
| [__init__.py](../../da13_validator/workers/__init__.py) | DA13 Workers Package |
| [cpu_worker.py](../../da13_validator/workers/cpu_worker.py) | DA13 CPU Validation Worker |
| [gpu_worker.py](../../da13_validator/workers/gpu_worker.py) | DA13 GPU Validation Worker |
| [result_aggregator.py](../../da13_validator/workers/result_aggregator.py) | DA13 Distributed Result Aggregator |
| [task_queue.py](../../da13_validator/workers/task_queue.py) | DA13 Distributed Task Queue with Priority Scheduling |
