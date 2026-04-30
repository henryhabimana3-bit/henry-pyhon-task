import arrow
import pendulum

# 1. Get current time using Arrow
arrow_now = arrow.now()
print("Arrow Current Time:", arrow_now)
print("Formatted:", arrow_now.format("YYYY-MM-DD HH:mm:ss"))

print("-" * 40)

# 2. Convert timezone using Arrow
kigali_arrow = arrow_now.to("Africa/Kigali")
london_arrow = arrow_now.to("Europe/London")

print("Kigali Time (Arrow):", kigali_arrow.format("YYYY-MM-DD HH:mm:ss"))
print("London Time (Arrow):", london_arrow.format("YYYY-MM-DD HH:mm:ss"))

print("-" * 40)

# 3. Use Pendulum for advanced operations
kigali_pendulum = pendulum.now("Africa/Kigali")

print("Pendulum Kigali Time:", kigali_pendulum)

# Add time
future_time = kigali_pendulum.add(days=2, hours=3)
print("Future Time (+2 days, +3 hours):", future_time)

print("-" * 40)

# 4. Difference between times
diff = future_time - kigali_pendulum
print("Time Difference:", diff)

print("-" * 40)

# 5. Human readable output
print("Human readable:", kigali_pendulum.diff_for_humans())
