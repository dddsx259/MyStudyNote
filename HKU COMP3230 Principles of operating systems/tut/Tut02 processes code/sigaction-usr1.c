/* Slide 35 — install a handler with sigaction(); SA_SIGINFO tells us who sent the signal.
 * Run ./sigaction-usr1, then from another terminal:  kill -USR1 <pid> */
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void h(int sig, siginfo_t *info, void *uc) {
    /* demo only: printf is not async-signal-safe; real handlers set a flag or use write() */
    printf("got signal %d from pid %d\n", sig, info->si_pid);
}

int main(void) {
    struct sigaction act = {0};
    act.sa_sigaction = h;
    sigemptyset(&act.sa_mask);
    act.sa_flags = SA_SIGINFO;            /* use sa_sigaction (3 arguments) instead of sa_handler */
    sigaction(SIGUSR1, &act, NULL);
    for (;;) {
        printf("I'm process %d, waiting for SIGUSR1 ...\n", getpid());
        pause();                          /* sleep until any signal arrives */
    }
    return 0;
}
