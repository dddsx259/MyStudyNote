(define (ascending? s)
    (if (null? s)
    #t
    (if (null? (cdr s))
        #t
        (if (> (car s) (car (cdr s)))
            #f
            (ascending? (cdr s))))))

(define (my-filter pred s)
    (if (null? s)
        s
        (if (pred (car s))
            (cons (car s) (my-filter pred (cdr s)))
            (my-filter pred (cdr s)))))

(define (interleave lst1 lst2)
    (cond
        ((and (null? lst1) (null? lst2)) 
            lst1)
        ((null? lst1)
            (cons (car lst2) (interleave lst1 (cdr lst2))))
        ((null? lst2)
            (cons (car lst1) (interleave (cdr lst1) lst2)))
        (#t
            (cons (car lst1) (cons (car lst2) (interleave (cdr lst1) (cdr lst2)))))))

         
(define (no-repeats s)
    (define (inlist? x lst)
        (if (null? lst)
            #f
            (if (= x (car lst))
                #t
                (inlist? x (cdr lst)))))
    (if (null? s)
        s
        (if (inlist? (car s) (no-repeats (cdr s)))
            (no-repeats (cdr s))
            (cons (car s) (no-repeats (cdr s))))))