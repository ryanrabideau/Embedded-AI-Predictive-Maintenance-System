#include <Wire.h>
#include <Adafruit_SSD1306.h>
#include <MPU6050.h>

#define CURRENT_PIN 34
#define RELAY_PIN 7
#define PWM_PIN 5
#define SERVO_PIN 6
#define BUZZER_PIN 12

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);
MPU6050 mpu;

void setup() {
  Serial.begin(115200);

  Wire.begin();
  mpu.initialize();

  pinMode(RELAY_PIN, OUTPUT);
  pinMode(PWM_PIN, OUTPUT);
  pinMode(SERVO_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);

  digitalWrite(RELAY_PIN, HIGH); // Motor off

  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(WHITE);
  display.setCursor(0, 0);
  display.display();
}

void loop() {
  // Read current
  int raw = analogRead(CURRENT_PIN);
  float voltage = raw * (3.3 / 4095.0);
  float current = (voltage - 1.65) / 0.066; // ACS712 30A

  // Audio not used
  int32_t audio = 0;

  // Read MPU6050
  int16_t ax, ay, az, gx, gy, gz;
  mpu.getMotion6(&ax, &ay, &az, &gx, &gy, &gz);

  float accelMag = sqrt((float)ax * ax + (float)ay * ay + (float)az * az);
  float vibration = abs(accelMag - 16384.0); // Remove gravity

  // Send to Pi
  Serial.print(current);
  Serial.print(",");
  Serial.print(audio);
  Serial.print(",");
  Serial.println(vibration);

  // Display on OLED
  display.clearDisplay();
  display.setCursor(0, 0);
  display.print("Current: ");
  display.print(current, 2);
  display.println(" A");

  display.print("Vibration: ");
  display.println(vibration, 0);
  display.display();

  // Basic threshold
  if (current > 5.0 || vibration > 3000) {
    digitalWrite(BUZZER_PIN, HIGH);
    digitalWrite(RELAY_PIN, LOW); // Stop motor
    delay(100);
    digitalWrite(BUZZER_PIN, LOW);
  }

  delay(500);
}
