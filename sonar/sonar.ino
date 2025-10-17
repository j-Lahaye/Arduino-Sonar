#include <Servo.h>

int servoPos = 0;
int trigPin = 11;
int echoPin = 10;

float distance = 0;


Servo myServo;


void setup() {
  Serial.begin(9600);
  
  myServo.attach(8);

  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
}

void loop() {
  for (servoPos = 0; servoPos <= 120; servoPos += 2){
    myServo.write(servoPos);
    Serial.print(servoPos);
    Serial.print(',');
    Serial.println(getDistance());
    delay(50);
  }
  for (servoPos = 120; servoPos >= 0; servoPos -= 2){
    myServo.write(servoPos);
    Serial.print(servoPos);
    Serial.print(',');
    Serial.println(getDistance());
    delay(50);
  }
}

float getDistance()
{
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  float duration = pulseIn(echoPin, HIGH);
  float distance = duration * 0.0135 / 2;
  return distance;
}
