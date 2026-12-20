#include <DHT.h>
DHT dht(4, DHT22);
void setup() { Serial.begin(115200); dht.begin(); }
void loop() {
  float t = dht.readTemperature(), h = dht.readHumidity();
  if (!isnan(t) && !isnan(h) && h >= 0 && h <= 100) {
    Serial.printf("{\"temperature_c\":%.2f,\"humidity_pct\":%.2f}\n", t, h);
  } else { Serial.println("{\"error\":\"sensor_read\"}"); }
  delay(2500);
}
