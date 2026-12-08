/* Slide 24 — the non-blocking polling idiom with waitpid(WNOHANG). */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    pid_t pid = fork();
    if (pid == 0) { sleep(2); exit(7); }                  /* child works for 2 s */
    int st, ticks = 0;
    while (waitpid(pid, &st, WNOHANG) == 0) {             /* 0 = child has not changed state yet */
        printf("tick %d: child %d still running\n", ++ticks, pid);
        usleep(500000);                                   /* 500 ms — do other work here */
    }
    printf("child exited with code %d after %d ticks\n", WEXITSTATUS(st), ticks);
    return 0;
}
