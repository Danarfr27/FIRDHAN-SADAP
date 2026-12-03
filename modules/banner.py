from colorama import Fore,Back,Style
import platform,os

OsName = platform.uname()[0]

def banner():
    if OsName == "Windows":
      os.system("cls")
    else:
      os.system("clear")
    print(Fore.LIGHTGREEN_EX + "    ______________  ____  __  _____    _   __     _____ ___    ____  ___    ____ ")
    print(Fore.LIGHTGREEN_EX + "   / ____/  _/ __ \/ __ \/ / / /   |  / | / /    / ___//   |  / __ \/   |  / __ \\")
    print(Fore.LIGHTGREEN_EX + "  / /_   / // /_/ / / / / /_/ / /| | /  |/ /_____\__ \/ /| | / / / / /| | / /_/ /")
    print(Fore.LIGHTGREEN_EX + " / __/ _/ // _, _/ /_/ / __  / ___ |/ /|  /_____/__/ / ___ |/ /_/ / ___ |/ ____/ ")
    print(Fore.LIGHTGREEN_EX + "/_/   /___/_/ |_/_____/_/ /_/_/  |_/_/ |_/     /____/_/  |_/_____/_/  |_/_/      ")
    print(Fore.GREEN + "================================================================================")
    print(Fore.YELLOW + "           [!] EXPLOIT ENTITY v3.0 // FIRDHAN-SADAP // PORT: 2525 [!]")
    print(Fore.GREEN + "================================================================================" + Style.RESET_ALL)

banner()
