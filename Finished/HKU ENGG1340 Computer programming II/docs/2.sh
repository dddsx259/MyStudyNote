#!/bin/bash
echo "Enter the number for checking: "
read num
sum=0
len=${#num}
for (( i=len-1; i>=0; i-- ))
do
    n=${num:i:1}
    if (( (len-i) % 2 == 0 ))
    then
        sum=$((sum+((n*2)/10)+((n*2)%10)))
    else
        sum=$((sum+n))
    fi
done
if ((sum % 10 == 0))
then
    echo "The number $num is valid"
else
    echo "The number $num is invalid"
fi