# Detecção de Doenças em Plantas com YOLO26n

* **Disciplina:** Aprendizado Profundo
* **Semestre:** 2026.2  
* **Professor:** Silvan Ferreira da Silva Junior
* **Turma:** T02

## Integrantes do Grupo
* Allef Vinicius de Souza Lima (20180069714)
* Bruno Araújo da Mata (20240023188)
* Gabriel Araújo Ribeiro (20240022019)
* Luís Henrique Melo Scalabrin (20220040388)

## Descrição do Projeto
<div align="justify">
 Neste projeto final, iremos treinar modelos de detecção para identificar e classificar doenças em imagens de plantas. As classes (doenças) são "antracnose", "mancha foliar" e "oídio", escolhidas usando como guia aquelas que marcam presença no Rio Grande do Norte. E para o desenvolvimento dos modelos, usaremos o YOLO26n com um conjunto de dados obtidos na plataforma Roboflow que contém imagens e labels prontas das classes escolhidas prontas para o uso.
</div>

## Guia de Instalação e Execução

### 1. Instalação das Dependências
Certifique-se de ter o **Python 3.x** instalado. Clone o repositório e instale as bibliotecas listadas no `requirements.txt`:

```bash
# Clone o repositório
git clone https://github.com/Gabriel-Araujo12/projeto-aprendizado-profundo.git

# Entre na pasta do projeto
cd projeto-aprendizado-profundo

# Instale as dependências
pip install -r requirements.txt
````

### 2. Executando o Notebook

O usuário deve abrir o arquivo `notebooks/projeto.ipynb` e selecionar a opção "Run All".

### 3. Inicializando a Interface
Execute a arquivo principal que contém a interface do projeto desenvolvida usando Gradio:

```bash
# Execute o interface.py
python interface/interface.py
````

Copie o link fornecido no terminal para usar e enviar novas imagens para detecção.

## Estrutura dos Arquivos

  * `data/`: Pasta com as imagens e labels do dataset usado.
  * `interface/`: Pasta com o arquivo que inicializa a interface.
  * `notebooks/`: Pasta com o notebook do projeto.
  * `slides/`: Pasta com os slides da apresentação final.
  * `requirements.txt`: Lista de dependências do projeto.
  * `README.md`: Documentação do projeto.

## Modelo final com resultados
Temos um pequeno comparativo entre os resultados das métricas dos três modelos testados, e a partir dele, é possível concluir que o segundo modelo com apenas o fine tunning obteve os melhores resultados, portanto, seguiremos com ele para a avaliação final e teste em campo com novas imagens:

<div align="center">
 <img width="590" height="129" alt="image" src="https://github.com/user-attachments/assets/5c1045c1-4c27-4f0d-9e05-c64cd5be9911" />
</div>

Além disso, uma visualização de como ficaram as detecções das doenças em algumas imagens do conjunto de teste:

<div align="center">
  <img width="1589" height="788" alt="image" src="https://github.com/user-attachments/assets/79d2c17e-4188-44cc-8b1f-df444a5451d3" />
</div>

## Referências

  * https://universe.roboflow.com/artificial-intelligence-82oex/detecting-diseases
