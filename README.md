# Busca A* — Arad até Bucharest

Projeto da disciplina IIA-008 — Inteligência Artificial I.

Este projeto implementa o algoritmo de busca A* para encontrar o caminho de menor custo entre Arad e Bucharest, usando o mapa rodoviário da Romênia.

## Fórmula utilizada

A busca A* utiliza:

```text
f(n) = g(n) + h(n)
```

- `g(n)`: custo real percorrido desde a cidade inicial até a cidade atual;
- `h(n)`: estimativa da distância restante até Bucharest;
- `f(n)`: custo estimado total do caminho.

A cada etapa, o algoritmo escolhe, na fronteira, o nó com menor valor de `f(n)`.

## Resultado principal

O caminho encontrado entre Arad e Bucharest é:

```text
Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
```

Resultado:

```text
Custo total: 418 km
Quantidade de estradas: 4
```

## Arquivos do projeto

- `mapa.py`: contém o mapa rodoviário e a heurística;
- `fase1_explorar.py`: explora os dados do mapa;
- `fase2_caminhos.py`: calcula custos e os valores `g`, `h` e `f`;
- `fase3_fronteira.py`: demonstra a criação e a ordenação da fronteira;
- `fase4_expandir.py`: cria a função para expandir nós;
- `fase5_busca.py`: implementa o laço da busca A*;
- `a_estrela.py`: contém o programa completo;
- `.gitignore`: impede o envio de arquivos temporários para o repositório.

## Como executar

Com o Python instalado, execute no terminal:

```bash
python a_estrela.py
```

Também é possível executar cada fase separadamente:

```bash
python fase1_explorar.py
python fase2_caminhos.py
python fase3_fronteira.py
python fase4_expandir.py
python fase5_busca.py
```

## Estrutura da busca

A busca A* utiliza:

- uma fronteira com os caminhos que ainda podem ser analisados;
- um conjunto de cidades exploradas;
- o custo real `g(n)`;
- a heurística `h(n)`;
- o valor `f(n) = g(n) + h(n)`.

O objetivo é testado quando o nó é retirado da fronteira. Assim, o algoritmo não para no primeiro caminho encontrado, e sim no caminho de menor custo. 

## Referência

RUSSELL, Stuart; NORVIG, Peter.  
*Inteligência Artificial*. 3. ed. Rio de Janeiro: Elsevier, 2013. Capítulo 3.

