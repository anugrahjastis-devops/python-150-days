# ==========================================
# DAY 02 - PYTHON VARIABLES
# Vishay: Variables, Assignment Operator aur Naming Rules
# ==========================================

# Example 1: Ek variable banana
server_name = "Production-Server"
print(server_name)

# Example 2: Alag-alag variables
app_name = "Payment-App"
server_port = 8080
environment = "Production"

print("Application:", app_name)
print("Server Port:", server_port)
print("Environment:", environment)

# Example 3: Variable ki value badalna
server_status = "Starting"
print("Pehla Status:", server_status)

server_status = "Running"
print("Naya Status:", server_status)

# Example 4: Ek line mein kai variables
server1, server2, server3 = "Linux", "Ubuntu", "Windows"

print(server1)
print(server2)
print(server3)

# Example 5: Ek value kai variables ko dena
status1 = status2 = status3 = "Running"

print(status1)
print(status2)
print(status3)

# Example 6: Variable names case-sensitive hote hain
server = "Linux"
Server = "Ubuntu"
SERVER = "Windows"

print(server)
print(Server)
print(SERVER)

# Example 7: DevOps configuration example
app_name = "Payment-App"
server_port = 8080
environment = "Production"
server_status = "Running"

print("----- SERVER CONFIGURATION -----")
print("Application:", app_name)
print("Port:", server_port)
print("Environment:", environment)
print("Status:", server_status)

# Example 8: Underscore ka istemal
server_name = "Web-Server"
backup_server = "Backup-Server"

print(server_name)
print(backup_server)
