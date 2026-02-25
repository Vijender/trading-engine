from massive import RESTClient

client = RESTClient("IMG0xjUwm1CO36IzQjPZugUDgvVgpujW")

details = client.get_ticker_details(
    "AAPL",
)

print(details)
