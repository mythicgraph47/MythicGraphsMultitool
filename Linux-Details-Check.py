import os
import platform
print("Fedora System's Option")
print(f"OS:            {platform.system()} {platform.release()}")
print(f"Host:          {platform.node()}")
print(f"Python:        {platform.python_version()}")
print(f"Username:      {os.getlogin()}")
#print("")
