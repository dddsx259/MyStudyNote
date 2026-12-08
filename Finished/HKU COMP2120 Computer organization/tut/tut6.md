# tut6 exercise.   
## Q1      
```
READY:  LD  TCSR, R2        #read device status  
        AND #1, R2, R1      #check bit 0
        BNZ READY           #wait if not ready for thermometer
        AND #4, R2, R1      #check bit 2
        BNZ READY           #wait if not reaty to read
        OR  #2, R2, R2      #set bit 1
        ST  R2, TCSR        #set TCSR
        LD  TBR, R2         #read temperature
        MOV #10, R3         #R3=10
        MOV #1, R4
        SUB R1, R1, R1      #R1=0, count the number in the tens place
LOOP:   SUB R2, R3, R2      #R2=R2-10
        BNZ OUTPUT          #begin display to panel
        ADD R1, #1, R1      #R1++, count the number of subtractions
        CALL    LOOP        
OUTPUT: ST  R1, LEDBR1      #write the data on the LED
        ST  R2, LEDBR2

```    
## Q2  
``` 
Read Register file  (R1 is now in RFOUT1)
MAR <- PC           (move PC to MAR)  
MBR  <- mem[MAR]    (read memory)  
(DISP1 is now in MBR)  
PC  <- PC+4         (inc PC)  
A   <- RFOUT1       (move R1 to A)  
B   <- MBR          (move DISP1 to B)  
C   <- A+B          (address of operand)  
MAR <- C            (move address of operand to MAR)
MBR <- mem[MAR]     (perform memory read)
MAR <- MBR          
TEMP<- MAR
now mem(R1+DISP1) is in TEMP
Read Register file  (R3 is now in RFOUT2)
MAR <- PC           (move PC to MAR)  
MBR  <- mem[MAR]    (read memory)  
(DISP2 is now in MBR)  
PC  <- PC+4         (inc PC) 
A <- MBR            (move DISP2 to A)
B <- RFOUT2         (move R3 to B)
C <- A+B            (address of operand) 
MAR <- TEMP
MBR <- MAR
MAR <- C
now (R3+DISP2) is in MAR, mem(R1+DISP1) is in MBR
mem[MAR] <- MBR
```