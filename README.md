# ai-dropshipping-automation
AI Dropshipping is an e-commerce automation project that uses artificial intelligence to streamline product research, supplier discovery, product description generation, marketing content creation, and store management for dropshipping businesses.

## MVP starter
This repository now includes a lightweight starter for running your business from the terminal:

- generate product ideas for a niche and audience
- create product descriptions
- draft a simple business launch plan

### Run it
```bash
python -m agent.cli --niche fitness --audience "busy professionals" --product "Portable Blender" --trend portable
```

### Save and list products
```bash
python -m agent.cli --product "Portable Blender" --niche fitness --price 12.5 --save-product
python -m agent.cli --list-products
```

### Run tests
```bash
pytest -q
```
