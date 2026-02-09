# 🐾 Animal Identification & Semantic Search Engine

A powerful image processing and semantic search system designed for animal identification, veterinary data extraction, and visual search. This project leverages **Multimodal AI** to bridge the gap between pixel-level visual features and high-level semantic metadata.

## 🚀 Key Features

- **Hybrid Embedding Strategy**: Combines visual embeddings from **OpenCLIP** (80% weight) with AI-generated text descriptions (20% weight) to create highly relevant vector representations.
- **Multimodal AI with Ollama**: Integrates local LLMs/Vision models via **Ollama** to analyze images and extract structured metadata (Species, Breed, Pattern, Color, etc.).
- **Vector Database**: Uses **ChromaDB** for efficient storage and similarity search of hybrid embeddings.
- **Robust Subject Identification**: Distinguishes between humans and animals to maintain data integrity in veterinary/shelter contexts.
- **Hardware Optimized**: Supports Apple Silicon (**MPS**) and CUDA for fast local inference.

## 🛠 Tech Stack

- **[Ollama](https://ollama.com/)**: Local AI inference for visual metadata extraction (e.g., using `llava` or `ministral`).
- **[OpenCLIP](https://github.com/mlfoundations/open_clip)**: State-of-the-art visual feature extraction.
- **[ChromaDB](https://www.trychroma.com/)**: High-performance vector database.
- **Python-based Core**: Built with `PIL`, `numpy`, and `torch`.

## ⚙️ How It Works

1. **Image Pre-processing**: Images are loaded and normalized.
2. **Visual Embedding**: OpenCLIP generates a high-dimensional vector based on the image pixels.
3. **Semantic Extraction**: The image is sent to **Ollama**, where an expert prompt identifies the animal's species, breed, and physical traits.
4. **Hybrid Merge**: The visual vector and the text vector (generated from the AI description) are combined using a weighted average.
5. **Search/Index**: The resulting hybrid vector is stored in ChromaDB for sub-second similarity searching.

## 📂 Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/taylanyildiz/semantic-image-indexer
   cd semantic-image-indexer
   code .
   ```

2. **Install dependencies** (using `uv` is recommended):

   ```bash
   uv sync
   ```

3. **Setup Ollama**:
   Install Ollama from [ollama.com](https://ollama.com/) and pull the required models:

   ```bash
   ollama pull llama3.1:8b
   ```

4. **Environment Variables**:
   Create a `.env` file in the root:

   ```env
   # App Config
   APP_NAME=image-process
   APP_VERSION=1.0

   # Ollama Config
   OLLAMA_HOST=http://localhost:11434
   OLLAMA_MODEL=llama3.1:8b
   OLLAMA_TIMEOUT=60
   OLLAMA_API_KEY=**YOUR API KEY**

   # ChromaDB Config
   CHROMA_HOST=localhost
   CHROMA_PORT=8000
   ```

## 🚀 Usage

Run the main entry point to index and search images:

```bash
uv run src/main.py
```

## 📝 Configuration

Configuration is managed through structured classes in `src/configs/`:

- `AppConfig`: General application settings.
- `OllamaConfig`: Ollama server and model settings.
- `ChromaConfig`: Database connection details.

## 🤝 Contributing

This project is under active development. Feel free to open issues or submit pull requests to improve identification accuracy or search performance.
