# char = input("Press any key : ")
# if(char.isalpha()):
#     print("The user has entered a character")
# if(char.isdigit()):
#     print("The user has entered a digit")
# if(char.isspace()):
#     print("the user entered a white space chracter")
import os

# Create a child process using fork
pid = os.fork()

if pid > 0:
    # Parent process
    print(f"Parent process, PID: {os.getpid()}, Child PID: {pid}")
else:
    # Child process
    print(f"Child process, PID: {os.getpid()}, Parent PID: {os.getppid()}")

    