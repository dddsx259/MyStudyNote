/* Slide 15 — worked example Q2: how many "X" and "Y"?  Answer: 1 X, 2 Y.
 * Only the child sees pid == 0; both fall through and print Y. */
#include <stdio.h>
#include <unistd.h>
int main(void) {
    pid_t pid = fork();
    if (pid == 0) printf("X\n");
    printf("Y\n");
    return 0;
}
