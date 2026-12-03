## Marco 5 — Testes e Análise

### 1. Validação da Instância Pequena Oficial

**Configuração:** `N = 1`, `S = 2` canais de satélite e `P = 4` postos, localizados em `(0, 100)`, `(0, 300)`, `(0, 600)` e `(150, 750)`.

As arestas da MST são:

- `(0-1): 200.00`
- `(1-2): 300.00`
- `(2-3): 212.13`

Ordenando os pesos em ordem crescente, obtemos `[200.00, 212.13, 300.00]`. Como `P - S - 1 = 1`, o peso selecionado é `212.13`.

**Saída observada:** `212.13`

### 2. Casos-Limite e Casos Fora das Restrições

Os resultados abaixo são valores esperados. Registre a saída observada ao executar cada caso.

| Cenário | Entrada resumida | Saída esperada | Comportamento verificado |
|---|---|---:|---|
| Apenas um canal (`S = 1`) | `S = 1`, `P = 4`, pontos do exemplo oficial | `300.00` | Nenhuma aresta da MST é substituída por satélite; o alcance precisa cobrir a maior aresta da árvore. |
| Satélites iguais ao número de postos (`S = P`) | `S = 4`, `P = 4`, quatro pontos distintos | `0.00` | O código retorna zero sem precisar construir o grafo. Fora da restrição usual `S < P`. |
| Mais satélites que postos (`S > P`) | `S = 5`, `P = 3`, três pontos distintos | `0.00` | A condição `S >= P` evita o cálculo do índice da lista. Fora da restrição usual `S < P`. |
| Dois postos coincidentes | `S = 1`, `P = 3`; `(10, 10)`, `(10, 10)`, `(10, 20)` | `10.00` | A aresta de peso zero pode fazer parte da MST; o rádio precisa alcançar o posto a 10 km. |
| Todos os postos no mesmo ponto | `S = 1`, `P = 3`; todos em `(5, 5)` | `0.00` | Todas as arestas têm peso zero. |
| Coordenadas máximas | `S = 1`, `P = 2`; `(0, 0)` e `(10000, 10000)` | `14142.14` | Verifica a distância `√(2 × 10⁸) ≈ 14142.1356` e a formatação final. |
| Nenhum canal de satélite (`S = 0`) | Não aplicável | — | Fora das restrições do problema, que exigem `S >= 1`. O código pressupõe pelo menos um canal. |

### 3. Diagnóstico de Divergências

1. **Não presumir que as arestas de `PrimMST` estejam ordenadas:** `mst.edges()` não garante uma ordem crescente por peso. Na implementação usada, as arestas são devolvidas a partir da estrutura `edgeTo`; por isso, o programa ordena os pesos antes de selecionar o índice.

2. **Evitar erro de índice (*off-by-one*):** A MST contém `P - 1` arestas. Os `S` canais permitem substituir as `S - 1` maiores. Portanto, a maior aresta restante fica no índice `P - S - 1`, considerando índices iniciados em zero. Usar `P - S` selecionaria a aresta seguinte.

3. **Não arredondar distâncias antes da MST:** Arredondar cada distância antes de executar Prim pode alterar as comparações entre arestas. O arredondamento é feito somente ao formatar a resposta final com duas casas decimais.

4. **Manter corretamente a fila indexada:** A fila `IndexMinPQ` precisa acompanhar a posição de cada vértice na heap. O módulo do projeto foi ajustado para manter esse mapeamento nas operações de troca e atualização de prioridade usadas pelo Prim.

### 4. Complexidade de Tempo e Memória

Para cada caso, o grafo completo possui `V = P` vértices e `E = P(P - 1) / 2 = Θ(P²)` arestas.

- **Tempo: `O(P² log P)`**
  - A construção do grafo completo adiciona `Θ(P²)` arestas.
  - Prim percorre as arestas e atualiza prioridades na fila indexada. Com `E = Θ(P²)` e operações de fila `O(log P)`, o custo é `O(E log P) = O(P² log P)`.
  - A ordenação das `P - 1` arestas da MST custa `O(P log P)`, termo dominado pela execução de Prim.

- **Memória: `O(P²)`**
  - O grafo completo armazena `Θ(P²)` arestas nas listas de adjacência.
  - As estruturas internas de Prim — `distTo`, `edgeTo`, `marked` e `pq` — usam `O(P)` memória adicional.

**Medição empírica:** registre o tempo observado, o ambiente e o caso executado após realizar uma medição reproduzível. O tempo depende do equipamento e do número de casos de teste.
