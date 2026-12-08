/* Slide 37 — reap children asynchronously in a SIGCHLD handler (no zombies, no blocking). */
#include <stdio.h>
#include <stdlib.h>
#include <signal.h>
#include <unistd.h>
#include <sys/wait.h>

static volatile sig_atomic_t reaped = 0;

static void on_chld(int s) {
    int st;
    while (waitpid(-1, &st, WNOHANG) > 0)      /* loop: several children may have exited, signals don't queue */
        reaped++;
}

int main(void) {
    struct sigaction sa = {0};
    sa.sa_handler = on_chld;  sigemptyset(&sa.sa_mask);  sa.sa_flags = SA_RESTART | SA_NOCLDSTOP;
    sigaction(SIGCHLD, &sa, NULL);
    for (int i = 0; i < 3; i++)
        if (fork() == 0) { sleep(1 + i); exit(0); }       /* three children, exiting at different times */
    for (int t = 0; t < 5; t++) {
        printf("parent busy... (%d reaped so far)\n", (int)reaped);
        sleep(1);
    }
    printf("done: %d children reaped, no zombies\n", (int)reaped);
    return 0;
}
