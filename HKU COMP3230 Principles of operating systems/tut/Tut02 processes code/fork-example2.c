/* Slide 15 — three fork()s in a row -> 2^3 = 8 processes, 8 lines of output. */
#include <stdio.h>
#include <unistd.h>

int main(void) {
    fork();
    fork();
    fork();
    printf("Hello World! (pid %d)\n", getpid());   /* every process that exists prints once */
    return 0;
}
