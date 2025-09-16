import time
seconds = time.time()
hours = int(seconds // 3600)
minutes = int((seconds % 3600) // 60)
print("Time since epoch:")
print(hours, "hours")
print(minutes, "minutes")