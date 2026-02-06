# ImgBoost

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Biblioteca Python para melhoria de qualidade de imagens usando IA e processamento avançado.

## 🚀 Instalação

```bash
pip install imgboost
```

## 📖 Uso Rápido

### CLI
```bash
# Melhorar texto/documentos
imgboost process documento.png --mode text --upscale

# Interface escura (WhatsApp, etc)
imgboost process screenshot.png --mode dark

# Super-resolução com IA
imgboost process foto.jpg --mode superres
```

### Python
```python
from imgboost import Engine

engine = Engine()
engine.process('imagem.jpg', mode='text', upscale=True)
```

## 📦 Funcionalidades

- 🎯 Múltiplos modos: general, text, dark, superres
- 🔍 Super-resolução com IA (2x)
- 📄 Otimizado para documentos e OCR
- 🌙 Modo específico para interfaces escuras
- 🎨 Redução de ruído e realce de contraste
- 📁 Processamento em lote

## 📝 Licença

MIT License - veja [LICENSE](LICENSE)

## 👤 Autor

João Pedro Silva (@JPEDROPS092)
