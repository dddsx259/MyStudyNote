/* Slide 21 — fork-example1.c plus ONE line: wait(NULL) in the parent.
 * Now the child always prints first and its ppid is always the real parent. */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(int argc, char *argv[]) {
    pid_t pid = fork();
    if (pid < 0) {
        fprintf(stderr, "fork() Failed");
        exit(-1);
    } else if (pid == 0) {                          /* child */
        printf("Child Process.\n");
        printf("pid  = %d\n", getpid());
        printf("ppid = %d\n", getppid());
    } else {                                        /* parent */
        wait(NULL);                                 /* <-- the only new line: block until the child ends */
        printf("Parent Process.\n");
        printf("pid  = %d\n", getpid());
        printf("ppid = %d\n", getppid());
    }
    return 0;
}
