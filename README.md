# Inventory Delta Sync Engine

A high-throughput inventory update engine that converts noisy SKU updates into efficient delta batches ready for marketplace ingestion.

![alt text](docs/image.png)

## Features
- Change detection using hashing
- Event deduplication / idempotency
- Hot SKU debounce (storm compression)
- Priority queue (hot vs cold SKUs)
- Smart batch building
- Retry & failure simulation
- Traffic simulator (load generator)

## Run demo

```bash
pip install -r requirements.txt
python -m examples.demo_run