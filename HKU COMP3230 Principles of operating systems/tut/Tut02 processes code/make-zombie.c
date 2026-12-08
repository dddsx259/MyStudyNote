/* Slide 19 — make a zombie on purpose, then look at it with ps.
 * Run:  ./make-zombie &   then   ps -o pid,ppid,stat,cmd   -> the child shows STAT Z <defunct>. */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    pid_t pid = fork();
    if (pid == 0) exit(0);                  /* child terminates immediately -> zombie */
    printf("parent %d: child %d exited, but I will not wait for 30 s\n", getpid(), pid);
    sleep(30);                              /* the PCB of the child stays until we reap it */
    wait(NULL);                             /* now the zombie is gone */
    return 0;
}
