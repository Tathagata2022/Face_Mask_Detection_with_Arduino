#include <Servo.h>

Servo doorServo;

// --- Ultrasonic Sensor Pins ---
const int trigPin = 10;
const int echoPin = 11;

// --- Timer Variable for Non-Blocking Distance Reading ---
unsigned long previousMillis = 0; 
const long interval = 500; // Send distance to Python every 500 milliseconds

void setup() {
  // Start USB communication at 9600 baud (must match the Python script)
  Serial.begin(9600);
  
  // Setup Servo
  doorServo.attach(9);
  doorServo.write(0); // Start with the door closed (0 degrees)
  
  // Setup Ultrasonic Pins
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
}

void loop() {
  // --- 1. Python Command Listener (The Muscle) ---
  // Listen for 'O' (Open) or 'C' (Close) coming from the Python AI
  if (Serial.available() > 0) {
    char command = Serial.read();
    
    if (command == 'O') {
      doorServo.write(90); // Rotate motor to Open position (90 degrees)
    } 
    else if (command == 'C') {
      doorServo.write(0);  // Rotate motor back to Closed position (0 degrees)
    }
  }

  // --- 2. Ultrasonic Sensor (The Distance Sender) ---
  // Measure time to avoid using delay(), which would freeze the door servo
  unsigned long currentMillis = millis();
  
  // Only check and send distance every 500ms
  if (currentMillis - previousMillis >= interval) {
    previousMillis = currentMillis;
    
    // Trigger the ultrasonic sensor
    digitalWrite(trigPin, LOW);
    delayMicroseconds(2);
    digitalWrite(trigPin, HIGH);
    delayMicroseconds(10);
    digitalWrite(trigPin, LOW);
    
    // Read the echo ping
    long duration = pulseIn(echoPin, HIGH);
    
    // Calculate distance in centimeters
    int distance = duration * 0.034 / 2;
    
    // Send exactly what Python is looking for: "Distance: X cm"
    Serial.print("Distance: ");
    Serial.print(distance);
    Serial.println(" cm");
  }
}
