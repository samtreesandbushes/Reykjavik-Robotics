#include <Wire.h>
#include <Adafruit_MotorShield.h>
Adafruit_MotorShield shield = Adafruit_MotorShield();
char line[64]; byte used=0; bool overflow=false;
unsigned long started=0, duration=0; bool moving=false, ready=false;
void stopAll() {
  if(ready) for(byte m=1;m<=4;m++) shield.getMotor(m)->run(RELEASE);
  moving=false;
}
void handleLine() {
  if(!strcmp(line,"STOP")){stopAll(); Serial.println("STOPPED"); return;}
  if(!ready){Serial.println("ERROR shield not detected"); return;}
  int m,s,t; char d,extra;
  if(sscanf(line,"MOVE %d %c %d %d %c",&m,&d,&s,&t,&extra)!=4 || m<1 || m>4 || (d!='F' && d!='R') || s<1 || s>150 || t<50 || t>1000){
    stopAll(); Serial.println("ERROR invalid command"); return;
  }
  stopAll();
  Adafruit_DCMotor *motor=shield.getMotor(m);
  motor->setSpeed(s); motor->run(d=='F'?FORWARD:BACKWARD);
  started=millis(); duration=t; moving=true; Serial.println("ACK command accepted; physical motion not measured");
}
void setup(){
  Serial.begin(115200); ready=shield.begin();
  if(!ready){Serial.println("ERROR shield not detected");return;}
  stopAll(); Serial.println("READY ToyController v1; DC motors M1-M4; max PWM 150; max 1000ms");
}
void loop(){
  if(moving && millis()-started>=duration){stopAll();Serial.println("DONE timed pulse ended");}
  // Limit serial work per loop so deadlines remain responsive.
  for(byte n=0;n<64 && Serial.available();n++){
    char c=Serial.read();
    if(c=='\n'){
      line[used]=0;
      if(overflow){stopAll();Serial.println("ERROR line too long");}
      else if(used) handleLine();
      used=0; overflow=false;
    } else if(c!='\r'){
      if(used<sizeof(line)-1) line[used++]=c; else overflow=true;
    }
  }
}
