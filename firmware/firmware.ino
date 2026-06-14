#include <HardwareSerial.h>

// Pin Configuration Allocations
#define GPS_RX_PIN 16
#define GPS_TX_PIN 17
#define RELAY_IGNITION_PIN 25
#define BUZZER_PIN 26
#define DIAG_LED_PIN 27

// Architectural Parameter Declarations
const double SAFE_ANCHOR_LAT = 12.9716; 
const double SAFE_ANCHOR_LON = 77.5946;
const double GEOFENCE_RADIUS_METERS = 500.0;
const double EARTH_RADIUS_METERS = 6371000.0;

// Hardware Serial Allocations
HardwareSerial gpsSerial(2);

// System State Flags
bool isEngineLocked = false;
bool geofenceBreached = false;

// Convert degrees to radians
double convertDegreesToRadians(double degree) {
    return degree * M_PI / 180.0;
}

// Haversine Distance Evaluation
double calculateHaversineDistance(double lat1, double lon1, double lat2, double lon2) {
    double dLat = convertDegreesToRadians(lat2 - lat1);
    double dLon = convertDegreesToRadians(lon2 - lon1);
    
    double a = sin(dLat / 2.0) * sin(dLat / 2.0) +
               cos(convertDegreesToRadians(lat1)) * cos(convertDegreesToRadians(lat2)) * sin(dLon / 2.0) * sin(dLon / 2.0);
               
    double c = 2.0 * atan2(sqrt(a), sqrt(1.0 - a));
    return EARTH_RADIUS_METERS * c;
}

void setup() {
    Serial.begin(115200);
    gpsSerial.begin(9600, SERIAL_8N1, GPS_RX_PIN, GPS_TX_PIN);
    
    pinMode(RELAY_IGNITION_PIN, OUTPUT);
    pinMode(BUZZER_PIN, OUTPUT);
    pinMode(DIAG_LED_PIN, OUTPUT);
    
    // Default Safe Boot State
    digitalWrite(RELAY_IGNITION_PIN, LOW); 
    digitalWrite(BUZZER_PIN, LOW);
    digitalWrite(DIAG_LED_PIN, LOW);
    
    Serial.println(F("[SYSTEM INITIALIZED] ESP32 Secured Core Online."));
}

void loop() {
    while (gpsSerial.available() > 0) {
        String gpsSentence = gpsSerial.readStringUntil('\n');
        if (gpsSentence.startsWith("$GPRMC")) {
            Serial.print(F("[RAW GPS]: "));
            Serial.println(gpsSentence);
            
            // In a real-world scenario, you would parse the latitude and longitude values here.
            // For testing purposes, we'll use example coordinates.
            double currentVehicleLat = 12.9750; 
            double currentVehicleLon = 77.5990; 
            
            double calculatedDistance = calculateHaversineDistance(SAFE_ANCHOR_LAT, SAFE_ANCHOR_LON, currentVehicleLat, currentVehicleLon);
            
            if (calculatedDistance > GEOFENCE_RADIUS_METERS) {
                geofenceBreached = true;
                digitalWrite(BUZZER_PIN, HIGH);
                digitalWrite(DIAG_LED_PIN, HIGH);
                Serial.println(F("[SECURITY WARNING] Geofence Boundary Breach Detected!"));
            } else {
                geofenceBreached = false;
                if (!isEngineLocked) {
                    digitalWrite(BUZZER_PIN, LOW);
                    digitalWrite(DIAG_LED_PIN, LOW);
                }
            }
        }
    }
    delay(1000);
}