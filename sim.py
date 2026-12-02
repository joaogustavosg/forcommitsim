def particle_pointer(space, particle, resistance):
    pointer = 0
    distribute = particle

    while pointer < len(space) and distribute > 0:
        print(f"Posição {pointer}: {distribute}")

        distribute = distribute / resistance
        pointer += 1


def space_total():
    resistance = float(input("Escolha a densidade do espaço: "))
    size = int(input("Escolha o tamanho do espaço: "))
    particle = float(input("Selecione a intensidade da sua partícula: "))

    escolha = input(
        "Você quer seu espaço constante ou não? "
    ).lower()

    if escolha == "não":
        space = []

        for position in range(1, size + 1):
            space.append(position / resistance)

    else:
        space = [size / resistance] * size

    print(f"\nSeu espaço é definido por: {space}")

    particle_pointer(space, particle, resistance)


space_total()