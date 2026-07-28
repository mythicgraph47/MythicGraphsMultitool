import os
import platform

print("""
   === SYSTEM INFO ===
""")

print(f"OS:            {platform.system()} {platform.release()}")
print(f"Host:          {platform.node()}")
print(f"Python:        {platform.python_version()}")
print(f"Username:      {getpass.getuser()}")
