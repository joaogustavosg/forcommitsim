def size():
    s = int(input("Escolha o tamanho geral do seu espaço: "))
    # Essa linha gera um inteiro size, posso converter ele em lista no multi, agora, por enquanto, é so um inteiro.
    # O fato dele poder virar uma lista no futuro é o de que eu posso converter o size em espaços, usando um range e normalizando
    # depois fazer a distribuição normal para cada espaço.
    density = int(input("Escolha o qual resistivo seu espaço é: "))
    # Neste caso, eu vou definir uma densidade para o espaço em si, constante para o plano
    size_new = s / density
    print("Agora, sua particula ira se distribuir de maneira constante ou não?")
    print("1: Sim")
    print("2: Não")
    opt = int(input("Escolha: "))
    if opt == 1:
        particle_unica(size_new)
    elif opt == 2:
        particle_multi(size_new)
    else:
        print("Escolha uma das opções possíveis")

def particle_unica(size_new):
    happy_particle = int(input("O qual intensa é sua particulaw: "))
    distribution = happy_particle / size_new
    print(f"Sua particula percorreu o espaço com {distribution} de intensidade")


def particle_multi(size_new):
    another_particle = int(input("O qual intensa é sua particula: "))
    # Agora, precisamos entender como vou definir o espaço, primeiro
    size_len = list(range(int(size_new)))
    # agora precisamos normalizar o siz_len para apenas valores de size_new
    size_len_n = [size_new for i in size_len]
    # Agora preciso definir uma forma de aplicar o another particle em cada uma das células com densidade diferente
    # primeiro, vou definir uma density_mod, inicial, que por enquanto é LINEAR APENAS
    print("Defina uma densidade inicial para cada célula agora")
    density_ife = int(input("Escolha: "))
    # Posso agora definir o novo espaço com a densidade, com um detalhe, para cada indice, ele dobra o modificador
    index = 1
    size_len_final = [] # Lista genérica vazia
    for i in size_len_n:
        thing = i / density_ife / index
        index = index + 1
        size_len_final.append(thing)
    # Precsio definir agora a particula em cada coisa, e ai a lista final
    final_distribution = [another_particle / i for i in size_len_final]
    final_distribution.reverse()
    print(final_distribution) # Aqui, para cada i em size_len_final, pegamos i e dividimos por another_particle
def main():
   size()

if __name__ == "__main__":
    main()