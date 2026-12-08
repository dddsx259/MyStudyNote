/* Slide 13 — the basic fork(): who am I?  Run it several times and compare ppid. */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    pid_t pid = fork();
    if (pid < 0) {                                  /* (1) error: no child created */
        fprintf(stderr, "fork() Failed");
        exit(-1);
    } else if (pid == 0) {                          /* (2) child: fork() returned 0 */
        printf("Child Process.\n");
        printf("pid  = %d\n", getpid());
        printf("ppid = %d\n", getppid());           /* 1 if the parent already exited! */
    } else {                                        /* (3) parent: fork() returned the child's PID */
        printf("Parent Process.\n");
        printf("pid  = %d\n", getpid());
        printf("ppid = %d\n", getppid());           /* the shell */
    }
    return 0;
}
