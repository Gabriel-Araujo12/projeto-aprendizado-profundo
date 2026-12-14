import os
from pathlib import Path

import gradio as gr
import pandas as pd
from ultralytics import YOLO

### Configuração

MODEL_PATH = "../notebooks/runs/modelo_2_finetuning/weights/best.pt"

DEFAULT_CONF = 0.25

model = YOLO(str(MODEL_PATH))

print(f"Modelo carregado de: {MODEL_PATH}")
print(f"Classes: {model.names}")

### Função de predição

def detectar(imagem, confianca):
    if imagem is None:
        return None, pd.DataFrame(columns=["Doença", "Confiança"]), "Envie uma imagem para começar a detecção."

    resultado = model.predict(
        imagem,
        conf=confianca,
        verbose=False,
    )[0]

    imagem_anotada = resultado.plot()[:, :, ::-1]

    linhas = []
    for box in resultado.boxes:
        linhas.append({
            "Doença": model.names[int(box.cls)],
            "Confiança": round(float(box.conf), 3),
        })

    if not linhas:
        tabela = pd.DataFrame(columns=["Doença", "Confiança"])
        resumo = (
            "Nenhuma doença detectada com a confiança mínima configurada."
        )
        return imagem_anotada, tabela, resumo

    tabela = pd.DataFrame(linhas).sort_values("Confiança", ascending=False)

    contagem = tabela["Doença"].value_counts()
    partes = [f"{nome}: {qtd}" for nome, qtd in contagem.items()]
    resumo = f"{len(tabela)} detecção(ões) → " + " | ".join(partes)

    return imagem_anotada, tabela, resumo

### Interface

demo = gr.Interface(
    fn=detectar,
    inputs=[
        gr.Image(type="pil", label="Imagem da planta"),
        gr.Slider(
            minimum=0.05,
            maximum=0.95,
            value=DEFAULT_CONF,
            step=0.05,
            label="Confiança mínima",
        ),
    ],
    outputs=[
        gr.Image(label="Resultado"),
        gr.Dataframe(headers=["Doença", "Confiança"], label="Detecções"),
        gr.Textbox(label="Resumo"),
    ],
    title="Detecção de doenças em plantas",
    description=(
        "Envie uma foto e o modelo usado capaz de identificar Antracnose, Mancha foliar e Oídio."
    ),
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch(share=True)