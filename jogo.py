import random
import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_regras():
    print("="*50)
    print("🎮 JOGO DA ADIVINHAÇÃO 🎮")
    print("="*50)
    print("Regras:")
    print("1. Escolha um nível de dificuldade")
    print("2. Adivinhe o número sorteado")
    print("3. Você tem um limite de tentativas")
    print("4. A cada rodada, você ganha pontos!")
    print("="*50)
    input("\nPressione ENTER para continuar...")
    limpar_tela()

def escolher_dificuldade():
    print("\n📊 ESCOLHA A DIFICULDADE:")
    print("1 - Fácil (1-20, 10 tentativas)")
    print("2 - Médio (1-50, 7 tentativas)")
    print("3 - Difícil (1-100, 5 tentativas)")
    print("4 - Lendário (1-200, 3 tentativas)")
    
    while True:
        try:
            opcao = int(input("\nSua escolha: "))
            if opcao == 1:
                return 20, 10
            elif opcao == 2:
                return 50, 7
            elif opcao == 3:
                return 100, 5
            elif opcao == 4:
                return 200, 3
            else:
                print("Opção inválida! Escolha 1, 2, 3 ou 4.")
        except ValueError:
            print("Digite um número válido!")

def jogar():
    limpar_tela()
    mostrar_regras()
    
    max_numero, max_tentativas = escolher_dificuldade()
    numero_secreto = random.randint(1, max_numero)
    tentativas = 0
    pontos = 100
    
    print(f"\n🎯 Número sorteado! (Entre 1 e {max_numero})")
    print(f"🔥 Você tem {max_tentativas} tentativas!")
    print(f"⭐ Pontuação inicial: {pontos} pontos\n")
    
    while tentativas < max_tentativas:
        try:
            chute = int(input(f"Tentativa {tentativas + 1}/{max_tentativas} - Seu chute: "))
            
            if chute < 1 or chute > max_numero:
                print(f"⚠️  Chute inválido! Digite um número entre 1 e {max_numero}")
                continue
            
            tentativas += 1
            
            if chute == numero_secreto:
                pontos_finais = pontos + ((max_tentativas - tentativas + 1) * 10)
                print("\n" + "="*50)
                print(f"🎉 PARABÉNS! VOCÊ ACERTOU! 🎉")
                print(f"✅ Número secreto era: {numero_secreto}")
                print(f"📊 Tentativas usadas: {tentativas}/{max_tentativas}")
                print(f"🏆 Pontuação final: {pontos_finais} pontos!")
                print("="*50)
                return pontos_finais
            
            elif chute < numero_secreto:
                print(f"📈 Muito BAIXO! Tente um número maior.")
                pontos -= 5
            else:
                print(f"📉 Muito ALTO! Tente um número menor.")
                pontos -= 5
            
            if tentativas % 2 == 0 and tentativas < max_tentativas:
                if numero_secreto % 2 == 0:
                    print(f"💡 Dica: O número é PAR!")
                else:
                    print(f"💡 Dica: O número é ÍMPAR!")
            
            print(f"⭐ Pontos restantes: {pontos}\n")
            
        except ValueError:
            print("❌ Digite apenas números!\n")
    
    print("\n" + "="*50)
    print(f"😭 GAME OVER! Você não conseguiu adivinhar!")
    print(f"🔢 O número secreto era: {numero_secreto}")
    print(f"📊 Tentativas usadas: {tentativas}/{max_tentativas}")
    print(f"⭐ Pontuação final: {max(pontos, 0)} pontos")
    print("="*50)
    return max(pontos, 0)

def main():
    pontuacao_total = 0
    partidas = 0
    
    while True:
        limpar_tela()
        print("🎮 MENU PRINCIPAL 🎮")
        print("="*30)
        print(f"📊 Total de pontos: {pontuacao_total}")
        print(f"🎯 Partidas jogadas: {partidas}")
        print("="*30)
        print("1 - Jogar")
        print("2 - Ver regras")
        print("3 - Sair")
        
        opcao = input("\n👉 Escolha uma opção: ")
        
        if opcao == "1":
            pontos = jogar()
            pontuacao_total += pontos
            partidas += 1
            
            print(f"\n📊 Placar acumulado: {pontuacao_total} pontos")
            input("\nPressione ENTER para continuar...")
            
        elif opcao == "2":
            limpar_tela()
            mostrar_regras()
            
        elif opcao == "3":
            limpar_tela()
            print("="*40)
            print(f"🏆 FIM DE JOGO! 🏆")
            print(f"📊 Pontuação total: {pontuacao_total}")
            print(f"🎯 Partidas jogadas: {partidas}")
            if partidas > 0:
                print(f"⭐ Média por partida: {pontuacao_total/partidas:.1f}")
            print("="*40)
            print("Obrigado por jogar! 👋")
            break
        else:
            print("❌ Opção inválida! Tente novamente.")
            input("Pressione ENTER...")

if __name__ == "__main__":
    main()