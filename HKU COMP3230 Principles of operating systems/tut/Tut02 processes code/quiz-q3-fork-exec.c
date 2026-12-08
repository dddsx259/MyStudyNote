/* Slide 29 — worked example Q3: how many "X" and "Y"?  Answer: 1 X, 1 Y.
 * The child prints X, then is REPLACED by ls, so its Y never runs. */
#include <stdio.h>
#include <unistd.h>
int main(void) {
    pid_t pid = fork();
    if (pid == 0) {
        printf("X\n");
        fflush(stdout);                 /* flush before exec, or the buffered X is lost */
        char *args[] = {"ls", "-l", NULL};
        execvp("ls", args);
    }
    printf("Y\n");
    return 0;
}
