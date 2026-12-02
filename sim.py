def particle_pointer(size_modified, size):
    particle_given = float(input("Selecione a intensidade da sua particula"))
    if isinstance(size_modified, int):
        distribute = particle_given / size_modified
        print(distribute)

    elif isinstance(size_modified, float):
        distribute = particle_given / size_modified
        print(distribute)

    elif isinstance(size_modified, list):
        pointer = 0
        while pointer < len(size_modified):
         distribute = [x / particle_given for x in size_modified]
         print(distribute)
         pointer += 1
         continue
        


def space_total():
    resistence = float(input("Escolha a densidade do espaço"))
    size = int(input("Escolha o tamanho"))
    print("Vocẽ quer seu espaço constante ou não")
    escolha = escolha = input("Escolha: ").lower()
    if escolha == "não":
        for size_1 in range(size + 1):
            size = list(range(size_1))
            size_modified = [x / resistence for x in size]
            print (f"Seu espaço agora é definido por {size_modified}")
            particle_pointer(size_modified,size_modified)
    else:
        size_modified = size / resistence
        print (f"Seu espaço agora é definido por {size_modified}")
        particle_pointer(size_modified, size_modified)

space_total()