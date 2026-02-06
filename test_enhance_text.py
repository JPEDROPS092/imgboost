"""Script para melhorar legibilidade de texto em imagens"""
from imgboost import Engine

# Inicializa o engine
engine = Engine()

# Modo 1: Document com super-resolução (RECOMENDADO para texto)
print("🔍 Processando com modo document + super-resolução...")
engine.process(
    '1.png',
    mode='document',
    output_path='output/1_text_enhanced.png',
    super_res=True,
    verbose=True
)

# Modo 2: Apenas super-resolução (aumenta resolução)
print("\n🔍 Processando apenas com super-resolução...")
engine.process(
    '1.png',
    mode='general',
    output_path='output/1_superres.png',
    super_res=True,
    verbose=True
)

print("\n✅ Todas as imagens processadas!")
print("📁 Verifique a pasta 'output/' para ver os resultados")
