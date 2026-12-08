/* Slide 38 — a pipe between parent (writer) and child (reader). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    int fd[2];
    char buf[100];
    if (pipe(fd) == -1) { perror("pipe"); exit(1); }      /* fd[0] = read end, fd[1] = write end */
    pid_t pid = fork();                                   /* the child inherits BOTH ends */
    if (pid < 0) { perror("fork"); exit(1); }
    if (pid == 0) {                                       /* child: reader */
        close(fd[1]);                                     /* close the unused write end */
        int n = read(fd[0], buf, sizeof buf - 1);         /* blocks until data (or EOF) */
        if (n < 0) { perror("read"); exit(1); }
        buf[n] = '\0';
        printf("Child got: %s\n", buf);
        close(fd[0]);
    } else {                                              /* parent: writer */
        close(fd[0]);                                     /* close the unused read end */
        const char *msg = "Hello from parent";
        write(fd[1], msg, strlen(msg));
        close(fd[1]);                                     /* -> EOF for the reader */
        wait(NULL);
    }
    return 0;
}
