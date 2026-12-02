# Fase 6 — Programa completo da busca A*.
#
# O programa usa a fórmula f(n) = g(n) + h(n):
# - g(n): custo real percorrido até a cidade atual;
# - h(n): estimativa restante até Bucharest;
# - f(n): custo estimado total do caminho.
#
# Esta versão reúne as etapas anteriores em um programa reutilizável.

from mapa import mapa_romenia, heuristica_bucareste


def resumo_fronteira(fronteira):
    """Retorna um resumo da fronteira com cidade, f e g de cada nó."""
    partes = []

    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f}, g={g})')

    if partes:
        return ', '.join(partes)
    return 'vazia'


def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    """Encontra o caminho de menor custo usando a busca A*."""
    # Cada nó tem o formato (f, g, cidade, caminho).
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    if mostrar:
        print(f'--- Busca A* de {inicio} para {objetivo} ---')

    while fronteira:
        iteracao += 1

        # O nó com menor f é escolhido para ser retirado da fronteira.
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)
        h_atual = heuristica[cidade_atual]

        if mostrar:
            print(f'\nIteração {iteracao}: expandindo {cidade_atual}')
            print(f'  g(n)={g_atual}, h(n)={h_atual}, f(n)={f_atual}')
            print(f'  Caminho atual: {" -> ".join(caminho)}')

        # O objetivo é testado quando o nó sai da fronteira.
        # Isso evita aceitar um caminho mais caro encontrado primeiro.
        if cidade_atual == objetivo:
            if mostrar:
                print('  Objetivo encontrado.')
            return caminho, g_atual

        # Nós repetidos são descartados.
        if cidade_atual in explorados:
            if mostrar:
                print('  Cidade já explorada; nó descartado.')
            continue

        explorados.add(cidade_atual)

        # Expande os vizinhos da cidade atual.
        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho in explorados:
                continue

            novo_g = g_atual + custo_estrada
            novo_f = novo_g + heuristica[vizinho]
            novo_caminho = caminho + [vizinho]
            fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

            if mostrar:
                print(
                    f'  Adicionado: {vizinho} | '
                    f'g={novo_g}, h={heuristica[vizinho]}, f={novo_f}'
                )

        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            print('  Explorados:', sorted(explorados))
            print('  Fronteira:', resumo_fronteira(fronteira))

    # Se a fronteira ficar vazia, não existe caminho para o objetivo.
    return None, float('inf')


def main():
    """Executa a busca principal e apresenta os resultados."""
    caminho, custo = busca_a_estrela(
        'Arad',
        'Bucharest',
        mapa_romenia,
        heuristica_bucareste,
        mostrar=True,
    )

    print('\n--- Resultado principal ---')

    if caminho is not None:
        print('Caminho encontrado:', ' -> '.join(caminho))
        print(f'Custo real total: {custo} km')
        print(f'Quantidade de estradas: {len(caminho) - 1}')
    else:
        print('Não foi possível encontrar um caminho.')
        return

    # Conferência automática do resultado esperado no livro.
    caminho_esperado = [
        'Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest'
    ]

    if caminho == caminho_esperado and custo == 418:
        print('Conferência: resultado correto, 418 km em 4 passos.')
    else:
        print('Atenção: o resultado não coincide com o esperado.')

    # Testa outras cidades de origem sem imprimir o rastreamento completo.
    print('\n--- Testes com outras origens ---')
    for origem in ['Timisoara', 'Oradea', 'Craiova', 'Iasi']:
        outro_caminho, outro_custo = busca_a_estrela(
            origem,
            'Bucharest',
            mapa_romenia,
            heuristica_bucareste,
            mostrar=False,
        )
        print(
            f'{origem:<10} {outro_custo:>4} km | '
            f'{" -> ".join(outro_caminho)}'
        )


# Chama main() somente quando este arquivo é executado diretamente.
if __name__ == '__main__':
    main()
