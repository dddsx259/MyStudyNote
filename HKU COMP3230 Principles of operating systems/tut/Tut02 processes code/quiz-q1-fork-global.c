/* Slide 15 — worked example Q1: how many "X"?  Answer: 2.
 * The global c lives in the data segment, which fork() copies: both see 100. */
#include <stdio.h>
#include <unistd.h>
int c = 100;
int main(void) {
    pid_t pid = fork();
    if (c == 100) printf("X\n");
    (void)pid;
    return 0;
}
