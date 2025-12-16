from classes import Mage, Paladin

created_characters = []

def create_character():
    print("\n# Criador de Personagens RPG #\n")
    print("Escolha a opção:")
    print("1 - Ver classes Exemplo")
    print("2 - Criar classe Mago (Mage)")
    print("3 - Criar classe Paladino (Paladin)")
    print("4 - Ver personagens criados")
    print("5 - Sair")
    
    choice = input("\nDigite o número da opção: ")
    
    if choice == "1":
        print("\nClasses exemplo")
        mage = Mage("Gandalf", "Um mago do balacobaco!", 100, 50, 200, 80)
        paladin = Paladin("Arthur", "Um guerreiro mágico?", 150, 40, 100, 60, 50, 30)
        print(f"\n{mage}")
        print(f"\n{paladin}")
        return True
    
    elif choice == "4":
        if not created_characters:
            print("\nNenhum personagem criado ainda!")
        else:
            print("\nPersonagens Criados")
            for i, char in enumerate(created_characters, 1):
                print(f"\n- Personagem {i} -")
                print(char)
        return True
    
    elif choice == "5":
        print("\nSaindo...")
        return False
    
    name = input("\nNome do personagem: ")
    description = input("Descrição: ")
    health_points = int(input("Pontos de vida (HP): "))
    speed = int(input("Velocidade: "))
    
    if choice == "2":
        mana_points = int(input("Pontos de mana: "))
        magic_damage = int(input("Dano mágico: "))
        character = Mage(name, description, health_points, speed, mana_points, magic_damage)
        created_characters.append(character)
        print(f"\nPersonagem criado com sucesso!")
        print(f"\n{character}")
    
    elif choice == "3":
        mana_points = int(input("Pontos de mana: "))
        attack_damage = int(input("Dano físico: "))
        magic_damage = int(input("Dano mágico: "))
        armor = int(input("Armadura (%): "))
        character = Paladin(name, description, health_points, speed, mana_points, attack_damage, magic_damage, armor)
        created_characters.append(character)
        print(f"\nPersonagem criado com sucesso!")
        print(f"\n{character}")
    
    else:
        print("\nOpção inválida!")
    
    return True

if __name__ == "__main__":
    while create_character():
        pass