#include <I2S.h>
#include <Adafruit_SSD1306.h>
#include <MPU6050.h>

#define CURRENT_PIN A0
#define RELAY_PIN 7
#define PWM_PIN 5
#define SERVO_PIN 6
#define BUZZER_PIN 12
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);
MPU6050 mpu;

void setup() {
  Serial.begin(9600);
  I2S.begin(44100); // INMP441 sampling rate
  mpu.initialize();
  pinMode(RELAY_PIN, OUTPUT);
  pinMode(PWM_PIN, OUTPUT);
  pinMode(SERVO_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  digitalWrite(RELAY_PIN, HIGH); // Motor off
  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  display.setTextColor(WHITE);
}

void loop() {
  // Read current
  int raw = analogRead(CURRENT_PIN);
  float current = (raw * 5.0 / 1023.0 - 2.5) / 0.066; // ACS712 30A

  // Read audio
  int32_t audio = 0;
  if (I2S.available()) I2S.read(&audio);

  // Read MPU6050
  int16_t ax, ay, az, gx, gy, gz;
  mpu.getMotion6(&ax, &ay, &az, &gx, &gy, &gz);
  float vibration = sqrt(ax*ax + ay*ay + az*az); // Simple magnitude

  // Send to Pi
  Serial.print(current); Serial.print(",");
  Serial.print(audio); Serial.print(",");
  Serial.println(vibration);

  // Display on OLED
  display.clearDisplay();
  display.setCursor(0, 0);
  display.print("Current: "); display.print(current); display.println(" A");
  display.print("Vibration: "); display.print(vibration); display.println(" ");
  display.display();

  // Basic threshold (expand with AI later)
  if (current > 5.0 || vibration > 10000) {
    digitalWrite(BUZZER_PIN, HIGH);
    digitalWrite(RELAY_PIN, LOW); // Stop motor
    delay(100); digitalWrite(BUZZER_PIN, LOW);
  }
  delay(1000);
}