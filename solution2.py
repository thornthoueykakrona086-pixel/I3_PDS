total_seconds = 9875
hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

print(f"{total_seconds} seconds = {hours} h {minutes} min {seconds} s")
rebuilt = hours * 3600 + minutes * 60 + seconds
print("Check:", rebuilt == total_seconds)

# Test the other values requested in the exercise.
for test_seconds in (3600, 59, 86399):
    h = test_seconds // 3600
    m = (test_seconds % 3600) // 60
    s = test_seconds % 60
    print(f"{test_seconds} seconds = {h} h {m} min {s} s")

