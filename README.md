# T3
# Arctic Network — Árvore Geradora Mínima com Prim

Projeto desenvolvido para a disciplina de **Algoritmos**, com o objetivo de resolver o problema *Arctic Network* utilizando conceitos de Teoria dos Grafos e Árvore Geradora Mínima (MST — Minimum Spanning Tree).

## Sobre o projeto

O problema Arctic Network consiste em conectar um conjunto de postos avançados por meio de uma rede de comunicação, utilizando duas tecnologias:

- **Satélites:** permitem comunicação entre postos equipados com essa tecnologia, independentemente da distância.
- **Rádios:** permitem comunicação entre dois postos quando a distância euclidiana entre eles é menor ou igual ao alcance máximo `D`.

O objetivo é determinar o menor alcance `D` necessário para conectar todos os postos, utilizando estrategicamente os `S` canais de satélite disponíveis.

## Modelagem do problema

O problema é representado por um grafo completo e não direcionado:

- **Vértices:** representam os postos avançados.
- **Arestas:** representam as possíveis conexões via rádio.
- **Pesos:** representam as distâncias euclidianas entre os postos.

A distância entre dois postos é calculada por:

\[
d(u,v)=\sqrt{(x_u-x_v)^2+(y_u-y_v)^2}
\]

Como o objetivo é minimizar o maior alcance necessário para conectar a rede, o problema pode ser resolvido por meio de uma Árvore Geradora Mínima.

Após construir a MST, removemos as `S - 1` arestas de maior peso, substituindo essas conexões pela comunicação via satélite.

O resultado é o peso da aresta de maior valor que permaneceu na árvore.

## Algoritmo utilizado

O projeto utiliza o **algoritmo de Prim**, baseado na implementação de referência `PrimMST` da biblioteca `algs4-py`.

O funcionamento envolve:

1. Inicialização do grafo com os postos recebidos na entrada.
2. Construção do grafo completo, calculando a distância entre todos os pares de postos.
3. Execução do algoritmo de Prim para obter a Árvore Geradora Mínima.
4. Ordenação dos pesos das arestas selecionadas.
5. Remoção lógica das `S - 1` maiores arestas.
6. Seleção do peso correspondente ao alcance mínimo necessário.

O estudo também contempla a versão **Prim Lazy**, utilizada no rastreamento manual do algoritmo e na compreensão da seleção gulosa de arestas.

### Estruturas de dados

O projeto utiliza estruturas da biblioteca `algs4-py`:

| Estrutura | Responsabilidade |
|---|---|
| `Edge` | Representa uma aresta ponderada. |
| `EdgeWeightedGraph` | Representa o grafo não direcionado. |
| `Bag` | Armazena as arestas nas listas de adjacência. |
| `PrimMST` | Constrói a Árvore Geradora Mínima. |
| `IndexMinPQ` | Gerencia as prioridades dos vértices por meio de uma fila mínima indexada. |

## Tecnologias utilizadas

- Python 3
- Biblioteca `algs4-py`
- Estruturas de dados: grafos, filas de prioridade e heaps.
- Algoritmos de grafos: Prim e Árvore Geradora Mínima.

## Organização do projeto

```text
Arctic-Network/
│
├── dados/
│   └── casos-de-teste.txt
│
├── src/
│   ├── main.py
│   │
│   └── algs4/
│       ├── __init__.py
│       ├── prim_mst.py
│       ├── index_min_pq.py
│       ├── edge_weighted_graph.py
│       ├── edge.py
│       ├── bag.py
│       │
│       └── utils/
│           ├── __init__.py
│           └── linklist.py
│
└── README.md
```

## Como executar

### Pré-requisitos

- Python 3 instalado.
- Git (opcional, para clonar o repositório).

Não é necessário instalar a biblioteca `algs4-py` externamente, pois os módulos necessários estão incluídos localmente no projeto.

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd Arctic-Network
```

### 2. Executar o programa

**Windows (PowerShell):**

```powershell
Get-Content -Raw .\dados\casos-de-teste.txt | py .\src\main.py
```

**Linux, macOS ou Git Bash:**

```bash
python3 src/main.py < dados/casos-de-teste.txt
```

## Formato da entrada

A entrada segue o formato definido pelo enunciado:

```text
N
S P
x1 y1
x2 y2
...
xP yP
```

Onde:

- `N`: quantidade de casos de teste.
- `S`: quantidade de canais de satélite.
- `P`: quantidade de postos avançados.
- `xi, yi`: coordenadas de cada posto.

## Exemplo de execução

### Entrada

```text
1
2 4
0 100
0 300
0 600
150 750
```

### Saída esperada

```text
212.13
```

### Explicação do resultado

Para essa instância, a Árvore Geradora Mínima contém as seguintes arestas:

| Aresta | Distância |
|---|---:|
| (0-1) | 200.00 km |
| (1-2) | 300.00 km |
| (2-3) | 212.13 km |

Como existem dois canais de satélite, removemos a maior aresta da árvore, de peso `300.00 km`.

Assim, a rede fica dividida em duas componentes:

- Componente 1: postos `{0, 1}`.
- Componente 2: postos `{2, 3}`.

O maior alcance necessário para conectar os postos restantes por rádio é de **212.13 km**.

## Testes realizados

Foram considerados diferentes cenários para validar o comportamento do algoritmo:

| Cenário | Resultado esperado |
|---|---:|
| Instância oficial (`S = 2`, `P = 4`) | 212.13 |
| Apenas um satélite (`S = 1`) | 300.00 |
| Quantidade de satélites igual à quantidade de postos | 0.00 |
| Mais satélites que postos | 0.00 |
| Dois postos na mesma coordenada | 10.00 |
| Todos os postos na mesma coordenada | 0.00 |
| Coordenadas máximas (`10000, 10000`) | 14142.14 |

Os casos-limite também verificam distâncias iguais a zero, precisão dos cálculos e formatação da saída.

## Análise de complexidade

Considerando `P` postos avançados, o grafo completo possui:

\[
V=P
\]

\[
E=\frac{P(P-1)}{2}=\Theta(P^2)
\]

**Complexidade de tempo:**

\[
O(P^2\log P)
\]

A construção do grafo completo exige `O(P²)` operações. A execução de Prim com fila de prioridade indexada possui custo `O(E log P)`, resultando em `O(P² log P)`.

A ordenação das arestas da MST possui custo `O(P log P)`, sendo dominada pela execução do algoritmo.

**Complexidade de espaço:**

\[
O(P^2)
\]

O grafo completo armazena `O(P²)` arestas. As estruturas auxiliares utilizadas pelo Prim ocupam `O(P)` espaço adicional.

## Objetivos acadêmicos

Este projeto tem como objetivos:

- Compreender a modelagem de problemas reais utilizando grafos.
- Aplicar o conceito de Árvore Geradora Mínima.
- Estudar e implementar o algoritmo de Prim.
- Trabalhar com filas de prioridade e heaps.
- Compreender a estratégia gulosa na seleção de arestas.
- Analisar a complexidade de tempo e espaço.
- Validar algoritmos por meio de casos de teste e rastreamento manual.

## Autores

Projeto acadêmico desenvolvido como atividade da disciplina de Algoritmos.

---

**Problema:** Arctic Network  
**Algoritmo:** Prim — Minimum Spanning Tree  
**Linguagem:** Python 3
