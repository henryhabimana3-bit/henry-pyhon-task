import arrow

now = arrow.now()
print("Now:", now)

print("Formatted:", now.format("YYYY-MM-DD HH:mm:ss"))