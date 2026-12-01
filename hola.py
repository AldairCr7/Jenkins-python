import platform
import socket

print("Hola desde el agente Python de Jenkins")
print(f"Maquina: {socket.gethostname()} | Python {platform.python_version()}")
