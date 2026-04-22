import time
import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def tocar_som():
    print("\a", end="", flush=True)

def timer(minutos, mensagem):
    segundos_total = minutos * 60
    while segundos_total:
        limpar_tela()
        mins, segs = divmod(segundos_total, 60)
        print(f"\n🍅 POMODORO TIMER")
        print("=" * 40)
        print(f"\n{mensagem}")
        print(f"\n⏰ {mins:02d}:{segs:02d}")
        print("\n" + "=" * 40)
        time.sleep(1)
        segundos_total -= 1
    tocar_som()

def menu():
    pomodoros = 0
    print("\n🍅 Bem vindo ao Pomodoro Timer!")
    print("=" * 40)
    
    while True:
        print(f"\n🍅 POMODORO TIMER")
        print(f"✅ Pomodoros completos: {pomodoros}")
        print("=" * 40)
        print("1. Iniciar foco (25 min)")
        print("2. Pausa curta (5 min)")
        print("3. Pausa longa (15 min)")
        print("4. Sair")
        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            timer(25, "🎯 Foco total! Sem distrações.")
            pomodoros += 1
            print(f"\n✅ Pomodoro {pomodoros} completo!")
            if pomodoros % 4 == 0:
                print("🎉 4 pomodoros completos! Hora da pausa longa!")
            input("\nPressione Enter para continuar...")
        elif opcao == "2":
            timer(5, "☕ Pausa curta. Descanse um pouco!")
            print("\n✅ Pausa curta finalizada!")
            input("\nPressione Enter para continuar...")
        elif opcao == "3":
            timer(15, "🛋️ Pausa longa. Você merece!")
            print("\n✅ Pausa longa finalizada!")
            input("\nPressione Enter para continuar...")
        elif opcao == "4":
            print(f"\n👋 Até logo! Você completou {pomodoros} pomodoro(s) hoje!")
            break
        else:
            print("❌ Opção inválida!")

menu()