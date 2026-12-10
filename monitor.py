import os
import psutil
import socket
import subprocess


# import os : Charge le module permettant d'exécuter des commandes système Linux/windows ou os utiliser directement depuis Python.
#
# import socket : Charge le module réseau, utilisé ici pour obtenir le nom de la machine.
# import platform : Charge le module qui extrait les informations sur le système d'exploitation.



#Informations sur le processeur :




def cpu():
    threads=os.cpu_count()
    freq_cpu=psutil.cpu_freq()
    pourcent_use=psutil.cpu_percent()
    print(f'nombre de threads : {threads} \n frequence : {freq_cpu} \n % usage : {pourcent_use}')
    return threads,freq_cpu,pourcent_use
def ram():
    Ram=psutil.virtual_memory()
    ram_usage=Ram.used / (1024**3)
    ram_Total=Ram.total / (1024**3)
    pourcent_ram_use= (ram_utilise / ram_Totale) * 100 
    print(f'ram total dispo : {ram_Total} , utiliser : {ram_usage} , % usage : {pourcent_ram_use} ')
    return ram_Total,ram_usage,pourcent_ram_use
def user():
    name_machine= socket.gethostname()
    numb_users = len(psutil.users())
    print(f'nom de la machine :{name_machine} nombres de users : {numb_users}')
    return name_machine, numb_users

def last_process():
    txt=subprocess.run(['ps aux | tail -n 5'], shell=True, capture_output=True,text=True) 
    print(txt)
    return txt

def adresse_ip():
    ip=subprocess.run("hostname -I").read().split()[0]
    return ip 

def  demarage():
    with open("/proc/uptime") as f:
        secondes = int(float(f.read().split()[0]))
    uptime = timedelta(seconds=secondes)
    demarrage = datetime.now() - uptime
    return demarrage
def uptime():
    with open("/proc/uptime") as f:
            secondes = int(float(f.read().split()[0]))
    return secondes

def get_cpu_usage():
    return subprocess.check_output(["ps", "-eo", "pid,%cpu"],shell=True , text=True)

def get_ram_usage():
    return subprocess.check_output(["ps", "-eo", "pid,%ram"],shell=True, text=True)

def top3():
    t=[get_cpu_usage()]
    r=[get_ram_usage()]
    top3_cpu=[]
    top3_ram=[]
    for i in range (2):
        top3_cpu.append(t[i][0])
    for j in range(2):
        top3_ram.append(t[j][0])
    print(f'{top3_cpu} list of top 3 cpu usage ')
    print(f'{top3_ram} list of top 3 ram usage')
    return top3_cpu,top3_ram
#def analyse_fichier(fichier):
    with open() as file:

# Utilisation
print(get_cpu_usage())



'''
d=[threads,freq_cpu,pourcent_use,ram_usage,ram_Total,pourcent_ram_use,name_machine,numb_users]
return d'''

print(dernier_process())
