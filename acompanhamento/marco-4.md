## Marco 4 — Adaptação e Integração (`PrimMST` / `algs4-py`)

### 1. Integração e adaptação da referência `algs4-py`

A implementação de referência `PrimMST`, do módulo `prim_mst.py`, foi integrada ao arquivo `src/main.py`. O núcleo do algoritmo de Prim foi mantido; o programa adapta a entrada do problema e processa as arestas da árvore geradora mínima para considerar os canais de satélite.

- **Construção do grafo completo (`EdgeWeightedGraph`):** A entrada fornece as coordenadas cartesianas `(x, y)` dos `P` postos, mas não fornece as arestas. Por isso, `main.py` cria uma aresta não direcionada (`Edge`) entre cada par de postos. O peso de cada aresta é a distância euclidiana, calculada com `math.hypot(dx, dy)`.

- **Ordenação das arestas e uso dos satélites:** As arestas retornadas por `mst.edges()` não estão necessariamente ordenadas por peso. O programa ordena os pesos em ordem crescente e seleciona o elemento no índice `P - S - 1`. Isso equivale a remover as `S - 1` maiores arestas da árvore, substituindo essas conexões pelos canais de satélite. Na implementação usada, o peso da aresta é acessado pelo atributo `e.weight`.

- **Casos degenerados:** Antes de construir o grafo, o programa verifica se `S >= P` ou `P <= 1`. Nesses casos, retorna `0.00`, pois não é necessário alcance de rádio.

- **Arredondamento:** As distâncias são mantidas sem arredondamento durante o cálculo. A formatação com duas casas decimais é aplicada somente ao resultado final.

### 2. Justificativa das alterações

- **Uso da implementação de referência:** O programa usa `PrimMST` da biblioteca `algs4-py`. O arquivo `main.py` faz a adaptação entre as coordenadas da entrada, o grafo ponderado e o cálculo do alcance necessário.

- **Correção da fila de prioridade indexada:** O módulo `index_min_pq.py` foi ajustado para manter corretamente a relação entre cada vértice, sua posição na fila e sua prioridade. Esse controle é necessário para que `PrimMST` consiga atualizar uma distância com `decrease_key` sem inserir cópias do mesmo vértice.

- **Precisão das distâncias:** `math.hypot(dx, dy)` calcula a distância euclidiana sem arredondamento prematuro. O resultado só é formatado com duas casas decimais na saída.

- **Leitura em bloco:** `sys.stdin.read().split()` permite ler toda a entrada de uma vez e separa os valores por espaços ou quebras de linha. Assim, o programa aceita os dados do arquivo de entrada sem depender do formato exato das linhas.

### 3. Dependências mantidas no repositório

Os módulos necessários foram incluídos localmente no pacote `src/algs4/`, sem exigir a instalação externa da biblioteca.

| Arquivo | Responsabilidade |
|---|---|
| `src/main.py` | Lê os dados, constrói o grafo, executa o pós-processamento dos satélites e imprime a resposta. |
| `src/algs4/prim_mst.py` | Implementa o algoritmo de Prim e obtém as arestas da árvore geradora mínima. |
| `src/algs4/index_min_pq.py` | Fornece a fila de prioridade mínima indexada usada pelo Prim. |
| `src/algs4/edge_weighted_graph.py` | Representa o grafo não direcionado com pesos e suas listas de adjacência. |
| `src/algs4/edge.py` | Representa uma aresta ponderada entre dois vértices. |
| `src/algs4/bag.py` | Armazena as arestas nas listas de adjacência do grafo. |
| `src/algs4/utils/linklist.py` | Fornece os nós e o iterador usados pela estrutura `Bag`. |
| `src/algs4/__init__.py` e `src/algs4/utils/__init__.py` | Identificam as pastas como pacotes Python. |

### 4. Registro de execução reproduzível

A instância oficial usada está salva em `dados/casos-de-teste.txt`:

```text
1
2 4
0 100
0 300
0 600
150 750
```

Execute o comando a partir da raiz do projeto.

**PowerShell (Windows):**

```powershell
Get-Content -Raw .\dados\casos-de-teste.txt | py .\src\main.py
```

Se o comando `py` não estiver disponível, substitua-o pelo caminho do interpretador Python instalado.

**Linux, macOS ou Git Bash:**

```bash
python3 src/main.py < dados/casos-de-teste.txt
```

**Saída esperada:**

```text
212.13
```
