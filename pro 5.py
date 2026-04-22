import pandas as pd
import os
class Flight:
    def __init__(self, flight_num, delay_time):
        self.flight_num = flight_num
        self.delay_time = delay_time
    def check_severity(self):
        if 30 <= self.delay_time <= 60:
            print(f" Warning: Flight {self.flight_num} is moderately delayed ({self.delay_time} mins)")
        elif self.delay_time > 60:
            print(f"Severe Warning: Flight {self.flight_num} is severely delayed ({self.delay_time} mins)")
        else:
            print(f"Flight {self.flight_num} is on time")
df = pd.read_csv("arrivals.csv")
df["Minutes_Delayed"] = df["Minutes_Delayed"].fillna(0)
delayed_flights = df[df["Minutes_Delayed"] > 30]
most_delayed = delayed_flights.loc[delayed_flights["Minutes_Delayed"].idxmax()]
flight_obj = Flight(most_delayed["Flight_Number"], most_delayed["Minutes_Delayed"])
flight_obj.check_severity()
log_data = pd.DataFrame({
    "Flight_Number": [most_delayed["Flight_Number"]],
    "Airline": [most_delayed["Airline"]],
    "Minutes_Delayed": [most_delayed["Minutes_Delayed"]]
})
log_file = "severe_delays_log.csv"
if os.path.exists(log_file):
    existing = pd.read_csv(log_file)
    updated = pd.concat([existing, log_data], ignore_index=True)
else:
    updated = log_data
updated.to_csv(log_file, index=False)
print("\n Severe delay logged successfully!")