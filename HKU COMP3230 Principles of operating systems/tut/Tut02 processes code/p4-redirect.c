/* Slide 31 — I/O redirection in the gap between fork() and exec() (OSTEP p4.c).
 * Run ./p4-redirect (prints nothing), then: cat p4.output */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/stat.h>
#include <sys/wait.h>

int main(int argc, char *argv[]) {
    int rc = fork();
    if (rc < 0) { fprintf(stderr, "fork failed\n"); exit(1); }
    if (rc == 0) {                                                   /* child */
        close(STDOUT_FILENO);                                        /* fd 1 is now free */
        open("./p4.output", O_CREAT | O_WRONLY | O_TRUNC, S_IRWXU);  /* open() returns the LOWEST free fd -> 1 */
        char *args[] = {"wc", "p4-redirect.c", NULL};
        execvp(args[0], args);                                       /* wc's stdout is the file; fds survive exec */
        perror("execvp");  _exit(1);
    }
    wait(NULL);
    return 0;
}
