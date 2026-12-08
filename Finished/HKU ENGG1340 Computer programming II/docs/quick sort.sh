#!/bin/bash

array=(1 1 4 5 1 4)

qsort(){
    local -n numsr=$1
    nums=("${numsr[@]}")
    len=${#nums[@]}
    local left=()
    local right=()
    #echo "\$1= $1"
    #echo "nums= ${nums[@]}"
    #echo "Len= $len"
    if ((len == 0))
    then
        #echo 00000000000000000000
        return
    fi
    if ((len == 1))
    then
        echo -n "${nums[@]} "
        return
    fi
    local start=0
    local end=$((len-1))
    local standard=${nums[start]}
    for ((i=start+1;i<=end;i++))
    do
        if ((${nums[i]} <= $standard))
        then
            #echo "${nums[i]} <= $standard"
            left+=(${nums[i]})
        else
            #echo "${nums[i]} > $standard"
            right+=(${nums[i]})
        fi
    done
    #echo "Left: ${left[@]}  Right: ${right[@]}"
    #return

    qsort left
    echo -n "$standard "
    qsort right
}

test(){
    local -n a=$1
    n=$2
    echo "a= ${a[@]}, n= $n"
    n=$((n-1))
    if((n==0))
    then
        return
    fi
    b=(1 2 3)
    test b $n
}


bsort(){
    local -n nums=$1
    len=$2
    if ((len <= 1))
    then
        return
    fi

    for ((i=0; i<len-1; i++))
    do
        if ((${nums[i] > nums[i+1]}))
        then
            t=${nums[i]}
            nums[i]=${nums[i+1]}
            nums[i]=$t
        fi
    done
    qsort $nums $((len-1))
}

qsort array 6