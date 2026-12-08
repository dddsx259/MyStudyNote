/* Slide 23 — decoding the status word with the <sys/wait.h> macros.
 * Try:  ./fork-wait-example2-status          -> "exit code 3"
 *       ./fork-wait-example2-status kill     -> "killed by Killed" (the child kills itself) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <signal.h>
#include <unistd.h>
#include <sys/wait.h>

int main(int argc, char *argv[]) {
    int status;
    pid_t pid = fork();
    if (pid == 0) {
        printf("Child.\n");
        if (argc > 1) raise(SIGKILL);              /* die by a signal instead */
        exit(3);                                   /* exit code 3 (only the low 8 bits are kept) */
    }
    wait(&status);                                 /* status is ENCODED: never test status == 0 directly */
    if (WIFEXITED(status))
        printf("exit code %d\n", WEXITSTATUS(status));
    else if (WIFSIGNALED(status))
        printf("killed by signal %d (%s)\n", WTERMSIG(status), strsignal(WTERMSIG(status)));
    return 0;
}
