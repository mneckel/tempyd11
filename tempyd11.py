import time
import board
import adafruit_dht
import logging

# 1. Setup Logging configuration
logging.basicConfig(
    filename='sensor_data.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Initializing the DHT22 on Pin GPIO4
dht_device = adafruit_dht.DHT22(board.D4)

def log_sensor_data():
    x=0
    print("Logging started (Fahrenheit). Press Ctrl+C to stop.")
    logging.info("Sensor session started (Fahrenheit).")
    
    while x<1:
        try:
            # Read values from sensor
            temp_c = dht_device.temperature
            humidity = dht_device.humidity

            if humidity is not None and temp_c is not None:
                # Convert Celsius to Fahrenheit
                # Formula: (Celsius * 9/5) + 32
                temp_f = temp_c * (9 / 5) + 32
                
                # Format the data string
                log_entry = f"Temp: {temp_f:.1f}°F | Humidity: {humidity:.1f}%"
                
                # Write to the file and console
                logging.info(log_entry)
                print(f"Logged: {log_entry}")
            
        except RuntimeError as error:
            # DHT sensors often fail to read; we skip these errors
            time.sleep(2.0)
            continue
        except Exception as error:
            logging.error(f"Unexpected error: {error}")
            dht_device.exit()
            raise error
        x+=1
        time.sleep(2.0)

if __name__ == "__main__":
    try:
        log_sensor_data()
    except KeyboardInterrupt:
        print("\nLogging stopped by user.")
        logging.info("Sensor session stopped.")

