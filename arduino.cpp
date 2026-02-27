#include <Servo.h>

// Define the pins connected to the servo signal wires
const int panPin = 9;   // Horizontal movement
const int tiltPin = 10; // Vertical movement

// Create Servo objects
Servo panServo;
Servo tiltServo;

// Variables to store the current angle (0-180 degrees)
int panAngle = 90;
int tiltAngle = 90;

void setup() {
  // Attach the servo objects to the correct pins
  panServo.attach(panPin);
  tiltServo.attach(tiltPin);
  
  // Set initial position (center)
  panServo.write(panAngle);
  tiltServo.write(tiltAngle);

  // Start serial communication to receive commands from Python
  Serial.begin(9600); 
}

void loop() {
  // Check if data is available to read from the serial port
  if (Serial.available() > 0) {
    // Read the incoming data as a string
    String command = Serial.readStringUntil('\n');
    
    // Commands should be in the format: "P<pan_angle>T<tilt_angle>" (e.g., "P100T80")
    
    // Find the position of 'T' to split the pan and tilt values
    int T_index = command.indexOf('T');
    
    if (T_index > 0) {
      // Extract the Pan angle part (after 'P' and before 'T')
      String panStr = command.substring(1, T_index);
      // Extract the Tilt angle part (after 'T')
      String tiltStr = command.substring(T_index + 1);
      
      // Convert the string parts to integers
      int newPan = panStr.toInt();
      int newTilt = tiltStr.toInt();

      // Basic bounds check (0 to 180 degrees for standard servos)
      newPan = constrain(newPan, 0, 180);
      newTilt = constrain(newTilt, 0, 180);

      // Move the servos
      panServo.write(newPan);
      tiltServo.write(newTilt);

      // (Optional) Print to verify in Arduino Serial Monitor
      // Serial.print("Pan: ");
      // Serial.print(newPan);
      // Serial.print(" Tilt: ");
      // Serial.println(newTilt);
    }
  }
}
