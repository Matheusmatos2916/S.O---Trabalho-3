import random
import matplotlib.pyplot as plt
from modules.simulacao_diretorios import Simulator


def run_multiple_simulations(num_simulations=25):
    """Executa múltiplas simulações com parâmetros aleatórios"""
    results = []
    
    print(f"Iniciando {num_simulations} simulações aleatórias...")
    
    for i in range(num_simulations):
        # Parâmetros aleatórios - valores maiores para simulações mais robustas
        # Escolhe entre faixas pequenas, médias e grandes para melhor distribuição
        size_category = random.choice(["small", "medium", "large", "very_large"])
        
        if size_category == "small":
            num_files = random.randint(5000, 20000)
            num_dirs = random.randint(20, 100)
            num_searches = random.randint(300, 800)
        elif size_category == "medium":
            num_files = random.randint(20000, 50000)
            num_dirs = random.randint(50, 200)
            num_searches = random.randint(500, 1500)
        elif size_category == "large":
            num_files = random.randint(50000, 100000)
            num_dirs = random.randint(100, 300)
            num_searches = random.randint(1000, 2500)
        else:  # very_large
            num_files = random.randint(100000, 200000)
            num_dirs = random.randint(200, 500)
            num_searches = random.randint(1500, 3000)
        
        table_type = random.choice(["list", "hash"])
        
        print(f"\nSimulação {i+1}/{num_simulations} ({size_category}):")
        print(f"  Arquivos: {num_files:,}, Diretórios: {num_dirs}, Tipo: {table_type}, Buscas: {num_searches}")
        print("  Gerando estrutura...", end=" ", flush=True)
        
        # Criar e executar simulação
        sim = Simulator(num_files=num_files, num_dirs=num_dirs, file_table_type=table_type)
        sim.generate()
        print("✓ Estrutura criada. Executando buscas...", end=" ", flush=True)
        res = sim.random_search_tests(num_searches)
        print("✓ Concluído!")
        
        # Adicionar parâmetros aos resultados
        res['num_files'] = num_files
        res['num_dirs'] = num_dirs
        res['table_type'] = table_type
        res['num_searches'] = num_searches
        
        results.append(res)
    
    return results


def plot_results(results):
    """Cria gráficos comparativos dos resultados"""
    # Separar resultados por tipo de tabela
    list_results = [r for r in results if r['table_type'] == 'list']
    hash_results = [r for r in results if r['table_type'] == 'hash']
    
    # Criar figura com múltiplos subplots
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Análise Comparativa: List vs Hash Table', fontsize=16, fontweight='bold')
    
    # Gráfico 1: Média de comparações vs Número de arquivos
    ax1 = axes[0, 0]
    if list_results:
        list_files = [r['num_files'] for r in list_results]
        list_comps = [r['file_table']['avg_comparisons'] for r in list_results]
        ax1.scatter(list_files, list_comps, alpha=0.6, label='List', color='blue', s=50)
    if hash_results:
        hash_files = [r['num_files'] for r in hash_results]
        hash_comps = [r['file_table']['avg_comparisons'] for r in hash_results]
        ax1.scatter(hash_files, hash_comps, alpha=0.6, label='Hash', color='red', s=50)
    ax1.set_xlabel('Número de Arquivos')
    ax1.set_ylabel('Média de Comparações')
    ax1.set_title('Comparações vs Número de Arquivos')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Gráfico 2: Tempo de busca vs Número de arquivos
    ax2 = axes[0, 1]
    if list_results:
        list_files = [r['num_files'] for r in list_results]
        list_times = [r['file_table']['avg_search_time'] * 1e6 for r in list_results]  # Converter para microsegundos
        ax2.scatter(list_files, list_times, alpha=0.6, label='List', color='blue', s=50)
    if hash_results:
        hash_files = [r['num_files'] for r in hash_results]
        hash_times = [r['file_table']['avg_search_time'] * 1e6 for r in hash_results]
        ax2.scatter(hash_files, hash_times, alpha=0.6, label='Hash', color='red', s=50)
    ax2.set_xlabel('Número de Arquivos')
    ax2.set_ylabel('Tempo Médio de Busca (μs)')
    ax2.set_title('Tempo de Busca vs Número de Arquivos')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # Gráfico 3: Uso de memória vs Número de arquivos
    ax3 = axes[1, 0]
    if list_results:
        list_files = [r['num_files'] for r in list_results]
        list_mem = [r['approx_mem_bytes'] / 1024 for r in list_results]  # Converter para KB
        ax3.scatter(list_files, list_mem, alpha=0.6, label='List', color='blue', s=50)
    if hash_results:
        hash_files = [r['num_files'] for r in hash_results]
        hash_mem = [r['approx_mem_bytes'] / 1024 for r in hash_results]
        ax3.scatter(hash_files, hash_mem, alpha=0.6, label='Hash', color='red', s=50)
    ax3.set_xlabel('Número de Arquivos')
    ax3.set_ylabel('Uso de Memória (KB)')
    ax3.set_title('Uso de Memória vs Número de Arquivos')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # Gráfico 4: Tempo médio de operação vs Número de arquivos
    ax4 = axes[1, 1]
    if list_results:
        list_files = [r['num_files'] for r in list_results]
        list_ops = [r['avg_op_time'] * 1e6 for r in list_results]  # Converter para microsegundos
        ax4.scatter(list_files, list_ops, alpha=0.6, label='List', color='blue', s=50)
    if hash_results:
        hash_files = [r['num_files'] for r in hash_results]
        hash_ops = [r['avg_op_time'] * 1e6 for r in hash_results]
        ax4.scatter(hash_files, hash_ops, alpha=0.6, label='Hash', color='red', s=50)
    ax4.set_xlabel('Número de Arquivos')
    ax4.set_ylabel('Tempo Médio de Operação (μs)')
    ax4.set_title('Tempo de Operação vs Número de Arquivos')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    output_path = 'resultados_comparativos.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\nGráfico salvo em: {output_path}")
    plt.show()


def print_statistics(results):
    """Imprime estatísticas resumidas"""
    list_results = [r for r in results if r['table_type'] == 'list']
    hash_results = [r for r in results if r['table_type'] == 'hash']
    
    print("\n" + "="*60)
    print("ESTATÍSTICAS RESUMIDAS")
    print("="*60)
    
    if list_results:
        print("\n--- LIST TABLE ---")
        avg_comps = sum(r['file_table']['avg_comparisons'] for r in list_results) / len(list_results)
        avg_time = sum(r['file_table']['avg_search_time'] * 1e6 for r in list_results) / len(list_results)
        print(f"Média de comparações: {avg_comps:.2f}")
        print(f"Tempo médio de busca: {avg_time:.4f} μs")
    
    if hash_results:
        print("\n--- HASH TABLE ---")
        avg_comps = sum(r['file_table']['avg_comparisons'] for r in hash_results) / len(hash_results)
        avg_time = sum(r['file_table']['avg_search_time'] * 1e6 for r in hash_results) / len(hash_results)
        print(f"Média de comparações: {avg_comps:.2f}")
        print(f"Tempo médio de busca: {avg_time:.4f} μs")
    
    print("="*60)


if __name__ == "__main__":
    # Executar múltiplas simulações
    results = run_multiple_simulations(num_simulations=20)
    
    # Imprimir estatísticas
    print_statistics(results)
    
    # Gerar gráficos
    plot_results(results)