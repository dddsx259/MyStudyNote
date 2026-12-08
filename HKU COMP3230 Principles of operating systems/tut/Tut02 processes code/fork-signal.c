/* Slide 36 — the parent remote-controls the child with kill(); the child catches with signal(). */
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void sighup(int s)  { printf("CHILD: got SIGHUP\n");  signal(SIGHUP, SIG_DFL); }  /* reset to default */
void sigint(int s)  { printf("CHILD: got SIGINT\n");  signal(SIGINT, SIG_DFL); }
void sigquit(int s) { printf("My DADDY killed me!\n"); exit(0); }               /* a NORMAL exit */

int main(void) {
    pid_t pid = fork();
    if (pid < 0) exit(1);
    if (pid == 0) {                                   /* child: register 3 handlers, then sleep */
        signal(SIGHUP,  sighup);
        signal(SIGINT,  sigint);
        signal(SIGQUIT, sigquit);
        while (1) pause();
    } else {                                          /* parent: send 3 signals, pausing in between */
        sleep(1);   /* give the child time to install its handlers (otherwise SIGHUP's default = terminate!) */
        printf("PARENT: sending SIGHUP\n");  kill(pid, SIGHUP);  sleep(3);
        printf("PARENT: sending SIGINT\n");  kill(pid, SIGINT);  sleep(3);
        printf("PARENT: sending SIGQUIT\n"); kill(pid, SIGQUIT); sleep(3);
    }
    printf("This is the END of program.\n");
    return 0;
}
