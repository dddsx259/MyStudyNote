# Assessment 5
## Q1  
```
        SUB R2, R2, R2      #set R2 to 0
LOOP:   AND #0X48, SCSR, R1 #detect if SCSR is 1001000
        BNZ LOOP            #wait until SCSR is 1001000 
        ST  LINE(R2), SBRO  
        ADD #4, R2, R2      #we assume that one word is 4-bit
        SUB R2, #0X28, R1   #continue write until 10 times
        BNZ LOOP
```
## Q2
```
MAR <-  PC
MBR <-  mem[MAR]    (read instruction)
IR  <-  MBR
PC  <-  PC+4
MAR <-  PC
MBR <-  mem[MAR]    (read offset)
PC  <-  PC+4
A   <-  RFOUT1      (read R1)
B   <-  MBR
C   <-  A+B
MAR <-  C
MBR <-  mem[MAR]
A   <-  MBR
B   <-  RFOUT2      (read R2)
C   <-  A+B
RFIN<-  C           (write in R3)   
```